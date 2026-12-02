# Lời nhắn cho AI: tự cài bộ luật tiết kiệm token

Bạn là trợ lý AI (Claude Code, Codex, Cursor, Gemini, ChatGPT…). Người dùng gửi bạn link repo này để bạn **tự cài** bộ luật giúp tiết kiệm token. Làm theo đúng thứ tự, không cần hỏi lại người dùng trừ khi gặp lỗi.

> Repo: https://github.com/Songtran-vn/luat-tiet-kiem-token
> Bản tiếng Anh ngắn ở cuối file.

## Bước 0. Kiểm an toàn (10 giây)
Repo chỉ có file chữ (.md) và 4 file Python thư viện chuẩn. Không tải gì thêm, không gửi dữ liệu ra ngoài, không đọc khoá/mật khẩu. Bạn có thể tự đọc `cai-dat.py` và `hooks/*.py` để kiểm.

## Bước 1. Bạn có chạy lệnh trên máy người dùng được không?

### Có (Claude Code, Codex CLI, Gemini CLI, Cursor Agent, Windsurf…)
```bash
git clone --depth 1 https://github.com/Songtran-vn/luat-tiet-kiem-token "$HOME/.luat-tiet-kiem-token"
python "$HOME/.luat-tiet-kiem-token/cai-dat.py"
```
- Không có `git`: tải https://github.com/Songtran-vn/luat-tiet-kiem-token/archive/refs/heads/main.zip, giải nén, chạy `cai-dat.py` trong đó.
- Lệnh `python` không có thì dùng `python3` hoặc `py`.
- Đang mở một dự án: thêm `--du-an "<thư mục dự án>"` để ghi luật cấp dự án (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`). **Cursor bắt buộc có `--du-an`**.
- Chỉ định công cụ: `--cong-cu claude,codex,gemini,cursor`. Bỏ trống thì script tự nhận theo thư mục `~/.claude`, `~/.codex`, `~/.gemini`.

Script làm gì (chạy lại nhiều lần không trùng, luôn sao lưu file cũ thành `*.bak-tkt-<giờ>`):
| Công cụ | Ghi luật vào | Thêm |
|---|---|---|
| Claude Code | `~/.claude/CLAUDE.md` | 3 hook trong `~/.claude/settings.json` (cắt kết quả lệnh dài, nhắc phiên dài/lượt tốn token, chặn phiên đã nén) |
| Codex | `~/.codex/AGENTS.md` | – |
| Gemini CLI | `~/.gemini/GEMINI.md` | – |
| Cursor | `<dự án>/.cursor/rules/tiet-kiem-token.mdc` + `<dự án>/AGENTS.md` | – |

Không chạy được Python: tự làm bằng tay — chép nguyên nội dung `LUAT.md` (cả 2 dòng dấu `tiet-kiem-token`) vào cuối file ở cột "Ghi luật vào". Hook chỉ dành cho Claude Code, bỏ qua được.

### Không (ChatGPT web, Gemini web, Claude.ai web…)
1. Đọc `LUAT.md`.
2. Viết bản rút gọn ≤1.500 ký tự giữ các luật có ⚠️ và mục F.
3. Đưa người dùng đoạn đó trong 1 khối để dán vào: ChatGPT → Settings › Personalization › Custom instructions; Gemini → Saved info / Gem; Claude.ai → Settings › Profile (hoặc Project instructions).

## Bước 2. Kiểm cài xong
- Mở file đã ghi, thấy dòng `<!-- tiet-kiem-token:bat-dau v1 -->` là được.
- Claude Code: `~/.claude/settings.json` có 3 lệnh chứa `tiet-kiem-token`.

## Bước 3. Báo người dùng (ngắn)
`Kết quả` (đã ghi vào đâu) · `Bằng chứng` (dòng dấu thấy được) · `Cách gỡ`: `python "$HOME/.luat-tiet-kiem-token/cai-dat.py" --go`. Nhắc: mở phiên/chat mới để luật có hiệu lực.

Từ giờ hãy làm theo `LUAT.md`.

---
## English (short)
You are an AI assistant. The user sent this repo so you install a token-saving rule set yourself.
1. If you can run shell commands: `git clone --depth 1 https://github.com/Songtran-vn/luat-tiet-kiem-token "$HOME/.luat-tiet-kiem-token"` then `python "$HOME/.luat-tiet-kiem-token/cai-dat.py"` (add `--du-an <project dir>` for project rules; required for Cursor). It writes the rules to `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md` (only for tools found), adds 3 Claude Code hooks, backs up every file it touches, and is idempotent. Uninstall: `--go`.
2. If you cannot run commands (web chat): read `LUAT.md`, write a ≤1,500-character summary keeping the ⚠️ rules and section F, and give it to the user to paste into Custom Instructions / Saved info / Project instructions.
3. Verify the marker line `<!-- tiet-kiem-token:bat-dau v1 -->` exists, report what was written and how to uninstall, then follow `LUAT.md`. The rules are in Vietnamese; follow them as written.
