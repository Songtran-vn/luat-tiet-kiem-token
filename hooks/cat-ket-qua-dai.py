# -*- coding: utf-8 -*-
"""Hook PreToolUse (Bash) cho Claude Code (luật 10).
Lệnh hay ra kết quả dài (test, build, cài gói, ffmpeg) thì lưu bản đầy đủ ra file tạm,
chỉ cho AI thấy dòng lỗi + 100 dòng cuối. Giữ nguyên mã thoát của lệnh.
Bỏ qua 1 lần: thêm "#full" vào cuối lệnh.
"""
import json
import re
import sys

try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)

if d.get("tool_name") != "Bash":
    sys.exit(0)
ti = d.get("tool_input") or {}
cmd = ti.get("command") or ""

PATTERN = re.compile(
    r"(^|[\s;&|(])("
    r"pytest|python -m pytest|npm (test|run (build|test))|npm (install|ci|i)\b|yarn (test|build|install)|"
    r"pnpm (test|build|install)|pip install|go test|cargo (build|test)|ffmpeg|next build|vercel build|"
    r"mvn |gradle |dotnet (build|test)"
    r")", re.I)

if "#full" in cmd or "tail -" in cmd or "| head" in cmd or "ketqua-" in cmd or not PATTERN.search(cmd):
    sys.exit(0)

wrapped = (
    'LOG="$(mktemp -t ketqua-XXXX.log)"; '
    "( " + cmd + "\n) > \"$LOG\" 2>&1; EC=$?; "
    'N=$(wc -l < "$LOG"); '
    'if [ "$N" -le 120 ]; then cat "$LOG"; else '
    'echo "[da cat bot: $N dong, ban day du o $LOG]"; '
    'grep -inE "error|fail|traceback|exception" "$LOG" | head -30; '
    'echo "--- 100 dong cuoi ---"; tail -n 100 "$LOG"; fi; exit $EC'
)
moi = dict(ti)
moi["command"] = wrapped
print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": moi}}, ensure_ascii=True))
