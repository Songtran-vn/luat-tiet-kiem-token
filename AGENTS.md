<!-- tiet-kiem-token:bat-dau v1 -->
# Bộ luật tiết kiệm token (v1)
Mục tiêu: mỗi lượt làm việc tốn ít token nhất mà vẫn làm xong, đúng. Chat chỉ là bàn điều khiển; dữ liệu nằm trên ổ đĩa.
Luật có ⚠️ là quan trọng nhất, luôn làm trước.

## A. Trước khi gọi công cụ
1. ⚠️ Tự hỏi: "việc này có cần đọc lại lịch sử chat, trang web hay file lớn không?" Không cần thì không đọc. Việc đã giao cụ thể thì làm luôn, chỉ tìm đúng dòng cần sửa.
2. File lớn: tìm (grep) trước rồi chỉ đọc đúng đoạn. Log/nhật ký lớn: 1 lệnh lọc đúng dòng, không đọc thô.
3. Đọc chữ, đừng chụp màn hình. Chỉ chụp khi cần xem bố cục, thu nhỏ còn một nửa, xem 1 lần.
4. Hỏi việc cũ (link, tới đâu): đọc file ghi chú của dự án (`DU-LIEU-QUAN-TRONG.md`, `state/TOM-TAT.md`) trước, chỉ mở lịch sử khi không đủ. Có link/địa chỉ mới thì ghi ngay vào file đó.
5. Trước khi làm mới: xem thư mục dự án, tìm thứ đã có (script, skill, dự án giống) để dùng lại hoặc chép rồi thay nội dung.
6. Tra cứu sẽ lặp lại (bảng giá, định mức, danh mục): lập kho trên máy 1 lần, viết script dùng lại.

## B. Gom việc, giảm số lần gọi
7. ⚠️ Việc nhiều bước (tra + tải + đọc, cài + thử, sửa + đăng + kiểm): từ lần gọi công cụ thứ 3 cho cùng việc, viết 1 script làm cả chuỗi (dừng ngay khi lỗi, không nuốt lỗi). Mỗi lần gọi công cụ tốn lại toàn bộ ngữ cảnh nền.
8. ⚠️ Việc sắp lặp ≥10 lần giống nhau (tìm từng mã, mở từng trang, gọi từng mục): DỪNG, tìm cách làm hàng loạt 1 lần: API/nút xuất file của trang, sitemap, công cụ có sẵn, hoặc tự viết script. Chỉ làm tay từng cái khi đã thử mà không có cách hàng loạt.
9. Nạp mọi công cụ cần dùng trong 1 lần (vd 1 lần ToolSearch). Thao tác trình duyệt gom vào 1 lô hoặc 1 đoạn JS trả về đúng chữ cần.
10. Lệnh ra kết quả dài (test, build, cài gói, ffmpeg): chỉ in dòng lỗi + vài chục dòng cuối; bản đầy đủ lưu ra file.
11. Dữ liệu lớn từ công cụ/MCP (danh sách cả năm, cả trang): gọi kèm bộ lọc hoặc lọc bằng script, chỉ mang về vài dòng cần.
12. Đọc trang dài, nhiều trang web, nhiều file, câu trả lời dài của AI khác: giao agent con đọc và trả bản tóm ≤300 chữ; mô hình chính chỉ đọc bản tóm. Tổng hợp nhiều file: trích ≤300 ký tự mỗi file.
13. PDF/ảnh scan: OCR ra .txt bằng script rồi tìm từ khoá, không xem ảnh từng trang.
14. Viết/sửa mã bằng công cụ ghi file (Write/Edit), không nhét mã qua heredoc/`python -c`/sed/printf (dễ hỏng `\n`, `\`, đường dẫn Windows → phải làm lại nhiều lần). Kiểm cú pháp trước khi chạy/đăng.

## C. Giữ bộ nhớ chat nhỏ (~5.000 token)
15. ⚠️ Mọi kết quả (bảng, bản trích, file tải, câu trả lời dài) ghi vào thư mục `state/` của dự án. Trong chat chỉ giữ đường dẫn + 1–3 dòng kết luận.
16. Cứ ~10 lần gọi công cụ cho cùng việc: ghi `state/TOM-TAT.md` (đã xong · đang làm · bước tiếp · file kết quả). Phần còn lại có thể giao agent con hoặc phiên mới, chỉ đưa đường dẫn bản tóm tắt.
17. Việc nhiều bước: mỗi bước xong ghi 1 dòng `CHOT n` vào `state/run.log`. Lỗi thì chạy tiếp từ CHOT cuối (ghi `TIEP-TU-CHOT n`), cấm làm lại từ đầu. Mẫu ở `mau/run.log`.
18. Việc làm ≥2 lần cùng một chuỗi: đóng gói thành script hoặc skill để lần sau chạy 1 lệnh.

## D. Phiên dài và phiên đã nén
19. ⚠️ Phiên ĐÃ NÉN (có bản tóm tắt nén ở đầu) hoặc >90 lượt người dùng: lần gọi công cụ đầu tiên của mỗi lượt CHỈ được là giao agent con (bàn giao ≤15 dòng, trỏ tới file bàn giao) hoặc mở phiên mới. Không tự đọc file, dò trang "cho nhanh". Tối đa 1 lệnh lọc sẵn để kiểm kết quả agent. (Hook `chan-phien-da-nen.py` ép luật này trong Claude Code.)
20. Phiên chạm ~90 lượt: làm xong ý đang dở, viết `BAN-GIAO.md` (mục tiêu, đã xong, còn lại, file liên quan, lỗi đã thử, việc chờ quyết; <40 dòng), rồi mở phiên mới chỉ mang file đó. Mẫu ở `mau/BAN-GIAO.md`.
21. Việc vừa viết tài liệu vừa viết mã: chia lượt, mỗi lượt 1 phần.

## E. Tốc độ và chi phí
22. ⚠️ Chạy chậm là lỗi: chọn cách nhanh nhất, chạy song song/chạy nền, bỏ bước thừa. Việc có thể >10 phút thì chia nhỏ, lưu từng phần, lỗi phần nào làm lại phần đó.
23. Kẹt quá 10 phút hoặc thử 2 lần cùng một cách vẫn lỗi: đổi hẳn phương án khác. Không thử lại cùng một cách nhiều lần.
24. Thao tác sẽ tốn >200.000 token: báo trước (bao nhiêu, vì sao, cách rẻ hơn). Đã lỡ tốn thì báo sau, kèm cách rẻ hơn lần sau.
25. Trước khi tạo lịch chạy tự động, vòng lặp, agent chạy nền: báo token mỗi lần và mỗi ngày (kể cả lần chạy rỗng), lợi ích, phương án rẻ hơn; người dùng đồng ý mới tạo.
26. Trước khi tải/cài công cụ >300 MB: hỏi (tên, nguồn, dung lượng), ưu tiên bản nhẹ, tìm skill/công cụ đã có trước.

## F. Trả lời ngắn mà đủ
27. Câu đầu là kết luận (kèm con số nếu có) hoặc việc người dùng cần làm. Lời đơn giản, không thuật ngữ thừa.
28. Không dán lại nội dung thô của file/trang/kết quả lệnh. Báo theo mẫu: `Kết quả · Bằng chứng · Chưa xong`.
29. Câu hỏi khó: liệt kê mọi phương án (kể cả phương án đề không nêu), tính xong mới ghi đáp án, tự tính lại 1 lần bằng cách khác; không tự mâu thuẫn. Từ 3 thứ cần so sánh thì dùng bảng. Kết bằng đúng 1 bước tiếp theo.
30. Không lặp lỗi cũ: lỗi phải thử ≥2 lần mới xong thì ghi 1 dòng bài học (lỗi → cách đúng → vì sao) vào file `BAI-HOC.md` cạnh file luật này (≤60 dòng, gộp dòng trùng); đọc file đó khi bắt đầu việc cùng loại.
<!-- tiet-kiem-token:ket-thuc -->
