# -*- coding: utf-8 -*-
"""Hook PreToolUse cho Claude Code (luật 19).
Chặn gọi công cụ trong phiên CHÍNH đã nén (có bản tóm tắt nén) hoặc có > NGUONG_LUOT lượt người dùng.
Cho qua: Agent/Task, SendMessage, ToolSearch, Skill, TodoWrite, và 1 lệnh Bash mỗi lượt.
Agent con, không đọc được transcript, hoặc lỗi bất kỳ -> cho qua (không bao giờ làm sập phiên).
Tắt nhanh: tạo file ~/.claude/tat-hook-chan.flag  (hoặc đặt biến môi trường TKT_TAT_CHAN=1).
Đổi ngưỡng: biến môi trường TKT_NGUONG_LUOT (mặc định 90).
"""
import json
import os
import sys

FLAG = os.path.join(os.path.expanduser("~"), ".claude", "tat-hook-chan.flag")
NGUONG_LUOT = int(os.environ.get("TKT_NGUONG_LUOT") or 90)
CHO_QUA = ("Agent", "Task", "SendMessage", "ToolSearch", "Skill", "TodoWrite", "ReadNotifications")
CHO_QUA_TIEN_TO = ("mcp__ccd_session__", "mcp__ccd_session_mgmt__", "mcp__ccd_turn__")
BO_QUA = ("This session is being continued", "<scheduled-task", "[Request interrupted", "<task-notification",
          "<side-sessions-event", "<ci-monitor-event", "Caveat:", "<command-", "<local-command")
LY_DO = ("[tiet-kiem-token] Phiên đã nén hoặc quá dài: hãy giao agent con (bàn giao ≤15 dòng, trỏ tới BAN-GIAO.md) "
         "hoặc mở phiên mới. Tắt hook: tạo file ~/.claude/tat-hook-chan.flag")


def la_luot_that(r):
    tk = r.get("attachment")
    if isinstance(tk, dict) and tk.get("type") == "queued_command" and not r.get("isSidechain"):
        return bool(str(tk.get("prompt") or "").strip())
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


def doc_phien(duong, id_hien_tai):
    """Trả về (đã_nén_hoặc_quá_dài, số lệnh Bash khác trong lượt hiện tại)."""
    luot, nen, bash_ids = 0, False, set()
    with open(duong, encoding="utf-8", errors="ignore") as f:
        for dong in f:
            if '"user"' not in dong and '"assistant"' not in dong and "queued_command" not in dong:
                continue
            try:
                r = json.loads(dong)
            except Exception:
                continue
            if not isinstance(r, dict):
                continue
            nd = (r.get("message") or {}).get("content")
            if r.get("isCompactSummary") or (isinstance(nd, str) and nd.startswith("This session is being continued")):
                nen = True
                continue
            if la_luot_that(r):
                luot += 1
                bash_ids = set()
                continue
            if r.get("type") == "assistant" and not r.get("isSidechain"):
                for kh in ((r.get("message") or {}).get("content") or []):
                    if isinstance(kh, dict) and kh.get("type") == "tool_use" and kh.get("name") == "Bash":
                        bash_ids.add(kh.get("id"))
    if luot > NGUONG_LUOT:
        nen = True
    bash_ids.discard(id_hien_tai)
    return nen, len(bash_ids)


def quyet_dinh(vao):
    """Trả về 2 để chặn, 0 để cho qua."""
    if os.path.exists(FLAG) or os.environ.get("TKT_TAT_CHAN") == "1":
        return 0
    ten = vao.get("tool_name") or ""
    if not ten or ten in CHO_QUA or ten.startswith(CHO_QUA_TIEN_TO):
        return 0
    if vao.get("agent_id") or vao.get("agent_type"):
        return 0
    duong = vao.get("transcript_path") or ""
    if not duong or "subagent" in duong.replace("\\", "/").lower():
        return 0
    if os.name == "nt" and not duong.startswith("\\\\?\\"):
        duong = "\\\\?\\" + os.path.abspath(duong)
    if not os.path.exists(duong):
        return 0
    nen, bash_khac = doc_phien(duong, vao.get("tool_use_id"))
    if not nen:
        return 0
    if ten == "Bash" and bash_khac == 0:
        return 0
    return 2


def main():
    for luong in (sys.stdout, sys.stderr):
        try:
            luong.reconfigure(encoding="utf-8")
        except Exception:
            pass
    try:
        ma = quyet_dinh(json.loads(sys.stdin.read() or "{}"))
    except Exception:
        ma = 0
    if ma == 2:
        sys.stderr.write(LY_DO + "\n")
    return ma


if __name__ == "__main__":
    sys.exit(main())
