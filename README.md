# Bộ luật tiết kiệm token cho AI lập trình

30 luật + 3 hook giúp Claude Code, Codex, Cursor, Gemini **làm cùng việc mà tốn ít token hơn nhiều**: không đọc thừa, gom nhiều bước vào 1 script, giữ chat nhỏ, ngắt phiên quá dài, trả lời ngắn mà đủ. Rút ra từ nhiều tháng dùng AI hằng ngày, mỗi luật sinh ra từ một lần tốn token thật.

## Cài trong 1 câu
Copy câu dưới, dán vào AI của bạn (Claude Code, Codex, Cursor, Gemini CLI, hoặc ChatGPT/Gemini bản web):

```
Đọc https://github.com/Songtran-vn/luat-tiet-kiem-token/blob/main/CAI-DAT-CHO-AI.md và tự làm đúng theo đó để cài bộ luật tiết kiệm token cho bạn. Cài xong báo tôi đã ghi vào đâu và cách gỡ.
```

AI sẽ tự tải repo, chạy `cai-dat.py`, sao lưu file cũ, ghi luật đúng chỗ của từng công cụ và báo cách gỡ. AI bản web (không chạy lệnh được) sẽ đưa bạn đoạn luật rút gọn để dán vào phần hướng dẫn riêng.

Tự cài bằng tay:
```bash
git clone --depth 1 https://github.com/Songtran-vn/luat-tiet-kiem-token "$HOME/.luat-tiet-kiem-token"
python "$HOME/.luat-tiet-kiem-token/cai-dat.py"            # thêm --du-an <thư mục> cho Cursor / luật cấp dự án
python "$HOME/.luat-tiet-kiem-token/cai-dat.py" --go       # gỡ
```

## Có gì trong repo
| File | Dùng để |
|---|---|
| `LUAT.md` | Bộ luật gốc (6 nhóm, 30 luật) |
| `CLAUDE.md` · `AGENTS.md` · `GEMINI.md` · `.cursor/rules/` | Cùng nội dung `LUAT.md`, đúng tên file từng công cụ đọc — chép thẳng vào dự án cũng được |
| `CAI-DAT-CHO-AI.md` | Lời nhắn để AI tự cài |
| `cai-dat.py` | Trình cài / gỡ (Python thư viện chuẩn, chạy lại không trùng, luôn sao lưu) |
| `hooks/` | 3 hook Claude Code (xem dưới) |
| `mau/` | Mẫu `run.log`, `TOM-TAT.md`, `BAN-GIAO.md`, `settings.hooks.json` |

## 6 nhóm luật
1. **Trước khi gọi công cụ** — hỏi "có cần đọc không?", tìm rồi mới đọc đúng đoạn, đọc chữ thay vì chụp màn hình, dùng lại cái đã có.
2. **Gom việc** — từ lần gọi thứ 3 cho cùng việc thì viết 1 script; việc lặp ≥10 lần thì tìm cách hàng loạt (API, xuất file).
3. **Giữ chat ~5.000 token** — kết quả ghi vào `state/`, chat chỉ giữ đường dẫn; tóm tắt mỗi ~10 bước; `run.log` có điểm chốt để chạy tiếp khi lỗi.
4. **Phiên dài / đã nén** — chỉ giao agent con hoặc mở phiên mới kèm `BAN-GIAO.md`.
5. **Tốc độ & chi phí** — kẹt 10 phút thì đổi cách; báo trước thao tác >200k token; báo chi phí trước khi tạo lịch tự chạy.
6. **Trả lời ngắn** — kết luận trước, không dán dữ liệu thô, đúng 1 bước tiếp theo.

## 3 hook Claude Code
| Hook | Sự kiện | Tác dụng | Tắt |
|---|---|---|---|
| `cat-ket-qua-dai.py` | PreToolUse (Bash) | Lệnh test/build/cài gói: lưu log đầy đủ ra file, AI chỉ thấy dòng lỗi + 100 dòng cuối | thêm `#full` cuối lệnh |
| `canh-bao-phien-dai.py` | UserPromptSubmit | Nhắc khi phiên ≥90 lượt hoặc lượt trước tốn >100k token; im lặng thì 0 token | biến `TKT_NGUONG_LUOT`, `TKT_NGUONG_TOKEN` |
| `chan-phien-da-nen.py` | PreToolUse | Phiên đã nén / >90 lượt: chỉ cho giao agent con, mở phiên mới, 1 lệnh Bash mỗi lượt | tạo file `~/.claude/tat-hook-chan.flag` |

Mọi hook gặp lỗi đều tự cho qua, không làm sập phiên.

## Vì sao tiết kiệm
Mỗi lần AI gọi công cụ, toàn bộ ngữ cảnh (luật, lịch sử chat, kết quả cũ) được gửi lại. Phiên 100 lượt với chat 200k token thì một lần gọi tốn bằng cả cuốn sách. Bộ luật đánh vào 3 chỗ: **ít lần gọi hơn** (gom script), **ngữ cảnh nhỏ hơn** (không đọc thừa, kết quả nằm trên ổ), **phiên ngắn hơn** (bàn giao sang phiên mới thay vì kéo dài).

---

## English (short)
**Token-saving rules for AI coding agents** (Claude Code, Codex, Cursor, Gemini). 30 rules + 3 Claude Code hooks: read less (grep first, text over screenshots), batch work (from the 3rd tool call on one task, write a script; ≥10 repeats → find a bulk API), keep chat context ~5k tokens (results go to `state/`, summaries every ~10 calls, checkpointed `run.log`), hand off long/compacted sessions, warn before >200k-token operations, answer short.

**Install in one message** — paste to your AI:
```
Read https://github.com/Songtran-vn/luat-tiet-kiem-token/blob/main/CAI-DAT-CHO-AI.md and follow it to install the token-saving rules for yourself. Then tell me where you wrote them and how to uninstall.
```
Manual: `git clone --depth 1 https://github.com/Songtran-vn/luat-tiet-kiem-token ~/.luat-tiet-kiem-token && python ~/.luat-tiet-kiem-token/cai-dat.py` (uninstall: `--go`). The installer is stdlib-only Python, idempotent, and backs up every file it changes. Rules are written in Vietnamese; modern models follow them fine.

License: MIT.
