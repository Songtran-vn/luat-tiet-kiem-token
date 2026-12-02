# -*- coding: utf-8 -*-
"""Hook UserPromptSubmit cho Claude Code (luật 20, 24). Im lặng = 0 token.
Nhắc AI khi:
 - phiên chạm NGUONG_LUOT lượt người dùng: viết BAN-GIAO.md rồi mở phiên mới (nhắc lại mỗi 10 lượt);
 - lượt trả lời trước tốn > NGUONG_TOKEN token mới (không tính phần đọc lại cache).
Đổi ngưỡng: biến môi trường TKT_NGUONG_LUOT (mặc định 90), TKT_NGUONG_TOKEN (mặc định 100000).
"""
import json
import os
import sys

NGUONG_LUOT = int(os.environ.get("TKT_NGUONG_LUOT") or 90)
NGUONG_TOKEN = int(os.environ.get("TKT_NGUONG_TOKEN") or 100000)
BO_QUA = ("This session is being continued", "<scheduled-task", "[Request interrupted", "<task-notification",
          "<side-sessions-event", "<ci-monitor-event", "Caveat:", "<command-", "<local-command")


def la_luot_that(r):
    if r.get("type") != "user" or r.get("isMeta") or r.get("isSidechain"):
        return False
    c = (r.get("message") or {}).get("content")
    if isinstance(c, list):
        if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
            return False
        c = " ".join(x.get("text", "") for x in c if isinstance(x, dict))
    if not isinstance(c, str) or not c.strip():
        return False
    return not c.lstrip().startswith(BO_QUA)


def main():
    for luong in (sys.stdout, sys.stderr):
        try:
            luong.reconfigure(encoding="utf-8")
        except Exception:
            pass
    try:
        vao = json.loads(sys.stdin.read() or "{}")
    except Exception:
        return
    duong = vao.get("transcript_path") or ""
    if os.name == "nt" and duong and not duong.startswith("\\\\?\\"):
        duong = "\\\\?\\" + os.path.abspath(duong)
    if not duong or not os.path.exists(duong):
        return
    luot, token_luot, da_dem = 0, 0, set()
    with open(duong, encoding="utf-8", errors="ignore") as f:
        for dong in f:
            try:
                r = json.loads(dong)
            except Exception:
                continue
            if not isinstance(r, dict):
                continue
            if la_luot_that(r):
                luot += 1
                token_luot, da_dem = 0, set()
            elif r.get("type") == "assistant" and not r.get("isSidechain"):
                m = r.get("message") or {}
                mid = m.get("id")
                u = m.get("usage") or {}
                if mid in da_dem or not u:
                    continue
                da_dem.add(mid)
                token_luot += (u.get("input_tokens") or 0) + (u.get("output_tokens") or 0) + \
                              (u.get("cache_creation_input_tokens") or 0)
    nhac = []
    luot += 1  # tính cả lượt đang gửi
    if luot >= NGUONG_LUOT and (luot - NGUONG_LUOT) % 10 == 0:
        nhac.append(f"[tiet-kiem-token] Phiên đã {luot} lượt (ngưỡng {NGUONG_LUOT}). Làm xong ý đang dở, viết BAN-GIAO.md "
                    "(mục tiêu, đã xong, còn lại, file liên quan, lỗi đã thử, việc chờ quyết; <40 dòng) rồi đề nghị mở phiên mới "
                    "chỉ mang file đó.")
    if token_luot > NGUONG_TOKEN:
        nhac.append(f"[tiet-kiem-token] Lượt trước tốn ~{token_luot:,} token mới (> {NGUONG_TOKEN:,}). Nói 1 câu vì sao, "
                    "và lượt này gom việc vào 1 script / giao agent con / lọc kết quả trước khi đọc.")
    if nhac:
        print("\n".join(nhac))


if __name__ == "__main__":
    main()
