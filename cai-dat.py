# -*- coding: utf-8 -*-
"""Cài bộ luật tiết kiệm token cho Claude Code, Codex, Gemini CLI, Cursor. Chỉ dùng thư viện chuẩn Python 3.8+.

Dùng:
  python cai-dat.py                       # tự nhận công cụ có trên máy (~/.claude, ~/.codex, ~/.gemini)
  python cai-dat.py --cong-cu claude,codex,gemini --du-an "đường/dẫn/dự/án"   # thêm luật cấp dự án (AGENTS.md, Cursor)
  python cai-dat.py --khong-hook          # chỉ cài luật, không cài hook Claude Code
  python cai-dat.py --go                  # gỡ sạch (luật + hook), giữ bản sao lưu
  python cai-dat.py --home THU_MUC_TAM    # cài thử vào thư mục tạm thay cho thư mục người dùng
Chạy lại nhiều lần không bị trùng (luật nằm giữa 2 dấu tiet-kiem-token:bat-dau / ket-thuc).
"""
import argparse
import datetime
import json
import os
import re
import shutil
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

GOC = os.path.dirname(os.path.abspath(__file__))
DAU = "<!-- tiet-kiem-token:bat-dau"
CUOI = "<!-- tiet-kiem-token:ket-thuc -->"
HOOKS = {  # tên file -> (sự kiện, matcher)
    "canh-bao-phien-dai.py": ("UserPromptSubmit", None),
    "chan-phien-da-nen.py": ("PreToolUse", None),
    "cat-ket-qua-dai.py": ("PreToolUse", "Bash"),
}
GIO = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
bao = []


def doc(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def ghi(p, nd):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(nd)


def sao_luu(p):
    if os.path.exists(p):
        shutil.copy2(p, p + ".bak-tkt-" + GIO)


def bo_khoi(nd):
    return re.sub(re.escape(DAU) + r".*?" + re.escape(CUOI) + r"\n?", "", nd, flags=re.S).rstrip() + "\n"


def dat_khoi(p, khoi, go=False):
    cu = doc(p) if os.path.exists(p) else ""
    if go:
        if DAU in cu:
            sao_luu(p)
            moi = bo_khoi(cu)
            ghi(p, moi) if moi.strip() else os.remove(p)
            bao.append("đã gỡ luật khỏi " + p)
        return
    sao_luu(p)
    moi = (bo_khoi(cu).rstrip() + "\n\n" if cu.strip() else "") + khoi.strip() + "\n"
    ghi(p, moi)
    bao.append("đã ghi luật vào " + p)


def lenh_hook(p):
    py = sys.executable.replace("\\", "/")
    return '"%s" -I "%s"' % (py, p.replace("\\", "/"))


def cai_hook_claude(home, go=False):
    thu_muc = os.path.join(home, ".claude", "hooks", "tiet-kiem-token")
    st = os.path.join(home, ".claude", "settings.json")
    cfg = {}
    if os.path.exists(st):
        try:
            cfg = json.loads(doc(st) or "{}")
        except ValueError:
            bao.append("BỎ QUA hook: settings.json không đọc được (sai JSON), không dám sửa: " + st)
            return
    hooks = cfg.setdefault("hooks", {})
    # gỡ mục cũ của bộ này (chạy lại không trùng)
    for sk in list(hooks):
        ds = []
        for nhom in hooks[sk]:
            hs = [h for h in nhom.get("hooks", []) if "tiet-kiem-token" not in str(h.get("command", ""))]
            if hs:
                nhom["hooks"] = hs
                ds.append(nhom)
        if ds:
            hooks[sk] = ds
        else:
            del hooks[sk]
    if go:
        if os.path.isdir(thu_muc):
            shutil.rmtree(thu_muc)
        bao.append("đã gỡ hook khỏi " + st)
    else:
        os.makedirs(thu_muc, exist_ok=True)
        for ten, (sk, mt) in HOOKS.items():
            dich = os.path.join(thu_muc, ten)
            shutil.copy2(os.path.join(GOC, "hooks", ten), dich)
            nhom = {"hooks": [{"type": "command", "command": lenh_hook(dich), "timeout": 15}]}
            if mt:
                nhom["matcher"] = mt
            hooks.setdefault(sk, []).append(nhom)
        bao.append("đã cài 3 hook vào " + st + " (bản sao lưu: settings.json.bak-tkt-" + GIO + ")")
    if not hooks:
        cfg.pop("hooks", None)
    sao_luu(st)
    ghi(st, json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cong-cu", default="", help="claude,codex,gemini,cursor (bỏ trống = tự nhận)")
    ap.add_argument("--du-an", default="", help="thư mục dự án để ghi AGENTS.md / CLAUDE.md / GEMINI.md / .cursor/rules")
    ap.add_argument("--home", default=os.path.expanduser("~"))
    ap.add_argument("--khong-hook", action="store_true")
    ap.add_argument("--go", action="store_true", help="gỡ cài đặt")
    a = ap.parse_args()

    home = os.path.abspath(a.home)
    khoi = doc(os.path.join(GOC, "LUAT.md"))
    ds = [x.strip().lower() for x in a.cong_cu.split(",") if x.strip()]
    if not ds:
        ds = [c for c in ("claude", "codex", "gemini") if os.path.isdir(os.path.join(home, "." + c))] or ["claude"]
        if a.du_an:
            ds.append("cursor")

    dich_toan_may = {"claude": (".claude", "CLAUDE.md"), "codex": (".codex", "AGENTS.md"), "gemini": (".gemini", "GEMINI.md")}
    for c in ds:
        if c in dich_toan_may:
            d, f = dich_toan_may[c]
            dat_khoi(os.path.join(home, d, f), khoi, a.go)
    if "claude" in ds and not a.khong_hook:
        cai_hook_claude(home, a.go)

    if a.du_an:
        du_an = os.path.abspath(a.du_an)
        ten_file = {"claude": "CLAUDE.md", "codex": "AGENTS.md", "gemini": "GEMINI.md", "cursor": "AGENTS.md"}
        for f in sorted({ten_file[c] for c in ds if c in ten_file}):
            dat_khoi(os.path.join(du_an, f), khoi, a.go)
        if "cursor" in ds:
            mdc = os.path.join(du_an, ".cursor", "rules", "tiet-kiem-token.mdc")
            if a.go:
                if os.path.exists(mdc):
                    os.remove(mdc)
                    bao.append("đã gỡ " + mdc)
            else:
                ghi(mdc, "---\ndescription: Bộ luật tiết kiệm token\nalwaysApply: true\n---\n" + khoi)
                bao.append("đã ghi luật Cursor vào " + mdc)
    elif "cursor" in ds:
        bao.append("Cursor: cần --du-an <thư mục dự án> (Cursor đọc luật theo dự án), hoặc dán LUAT.md vào Settings > Rules > User Rules.")

    print(("GỠ XONG" if a.go else "CÀI XONG") + " — tiet-kiem-token v1")
    for b in bao:
        print(" - " + b)
    if not a.go:
        print("Gỡ: python cai-dat.py --go" + (' --du-an "%s"' % a.du_an if a.du_an else "") +
              "   | Tắt riêng hook chặn phiên đã nén: tạo file ~/.claude/tat-hook-chan.flag")
        print("Mở phiên mới để luật có hiệu lực.")


if __name__ == "__main__":
    main()
