# Style carousel @xaykenhdi_

Bản "carousel starter" đã viết lại cho kênh: thay style mẫu bằng gu của 12 carousel đã làm (`xaykenhdi-carousel.zip`) và số liệu Fanpage "Xây Kênh Đi" (04/09 – 02/12/2026).
Công cụ dựng: bộ `xaykenhdi-carousel` (engine `render.py`, `post.json`). Luật chi tiết: `brand/brand.md` trong bộ đó.

## Việc của Claude
Thiết kế carousel đúng style dưới đây, viết bằng giọng chủ kênh, xuất ảnh PNG hoàn chỉnh. Chủ kênh góp ý về gu chung thì cập nhật luôn file này.

## Dữ liệu nói gì (04/09 – 02/12/2026, 37 bài ảnh, 50 video)
- **Video vẫn là kênh kéo view chính:** trung vị video ~1.756 lượt xem, bài ảnh/carousel ~207. Carousel là để giữ chân, cho lưu, cho tài liệu, không phải để kéo người mới.
- **Style carousel mới (từ 12/11) tốt hơn bài ảnh cũ:** trung vị 300 lượt xem so với 175 trước đó (mẫu nhỏ, 10 bài, chỉ là tín hiệu).
- **Chủ đề "kênh cho [nhóm người]" thắng:** người bận rộn (805), người hướng nội / giấu mặt (495), 50 góc quay giấu mặt (436), người lớn tuổi (289). Bài theo mùa (11.11 đến Tết: 127, chốt lịch Tết: 221) và SEO (236) yếu hơn.
- **Caption mở bằng một cảnh quen** ("9 giờ tối, tiệm vừa đóng cửa…", "cầm điện thoại lên định quay, lỡ bật camera trước…") đứng đầu. Caption mở bằng "Cách…", "7 dạng…" nằm nhóm dưới.
- **Comment trên carousel gần như 0** (15 comment / 37 bài), video có 876. CTA "COMMENT TỪ KHÓA" ở carousel chưa ra kết quả; cần thử cách khác (xem mục "Đang thử").
- Chủ đề video top (giấu mặt, giờ đăng, bắt đầu từ 0, đăng bừa) nên được **làm lại thành carousel** để người xem video có chỗ lưu chi tiết.

## Style guide (chốt 04/12/2026, 2 style bìa)
Mẫu chốt: `work/carousel-anh-that/A-chan-dung-huong-noi.png`, `B-o-chu-content.png` (không commit). Code mẫu: `gen6.py` + `prep.py`.

### Chung cho cả 2 style
- **Kích thước:** 1080 × 1350 PNG (4:5). 7 slide (được 6 đến 8). Nội dung chính nằm vùng giữa vì lưới Instagram cắt bìa còn khoảng 3:4.
- **Lưới:** 6 cột, lề 72px, mọi khoảng cách là bội số của 8. Hàng đầu: handle `xaykenhdi_` trái, số trang `01 / 07` phải. Chấm trang ở đáy.
- **Font, chỉ 2 họ:** TeX Gyre Termes (từ khoá lớn đậm nghiêng + mọi chữ nhỏ: handle, số trang, thẻ comment, nội dung slide trong) · Playfair Display nghiêng 600/700 (câu dẫn, note). **Ngoại lệ duy nhất:** Playpen Sans 800 cho chữ hiệu ứng ô chữ của style B.
- **Màu:** hồng `#ffb3d9`, kem, bơ `#fff1a8` / `#fff4c9`, trắng. **Không cam, không xanh lá, không xanh dương.**
- **Từ to nhất = lợi ích / từ khoá** (giấu mặt, hướng nội, content, quy trình, tổng hợp…), không phải ngành ("tiệm nail").
- **Ảnh nền:** ảnh thật **nét, không blur thêm** (blur nhìn giả). Phủ grain nhẹ + 1 lớp ấm soft-light để người và nền cùng tông.
- **Người (bắt buộc có chủ kênh):** sticker cắt nền, ăn mòn viền trắng, xoá mảng sáng dính nền ngoài và mảng sáng kẹt dưới 30% chiều cao (dây túi, khe tay–váy), giữ 30% trên (răng, mắt). Chỉnh màu về tông nền, bóng mềm, cắt ngang gối.

### A "chân dung" (người + chữ + thẻ comment)
- Câu dẫn Playfair nghiêng 60px màu bơ → 2 dòng Termes đậm nghiêng 136–150px (dòng từ khoá màu hồng).
- 2 thẻ comment trắng rộng 500, Termes 34px, 1 chữ khoanh vòng tay. Con trỏ pixel, vài lấp lánh, 1 pill hứa giá trị.
- Hợp: chủ đề **nỗi sợ / nhóm người** (ngại quay, hướng nội, ẩn danh, mới bắt đầu).

### B "ô chữ" (ô chữ vẽ tay nhiều màu)
- Câu dẫn Playfair 92px màu bơ → 1 từ khoá xếp thành ô vuông pastel, mỗi chữ 1 màu, viền đậm, highlight trắng, gạch chéo + filter run tay → dòng Termes trắng 120px.
- Note giấy vàng Playfair 38px + băng dính hồng.
- Hợp: chủ đề **công cụ / quy trình / tổng hợp** (content, lịch đăng, AI, checklist). Từ khoá ô chữ ≤ 8 ký tự, không dấu càng tốt.

### Slide trong
- **Phải nhiều kiến thức, chi tiết:** mỗi slide nội dung 2–3 ý, mỗi ý có *làm gì + vì sao + làm thế nào* (con số, thời lượng, câu mẫu…), không chỉ nêu tên ý.
- **Khung "Ví dụ theo ngành"** ở mỗi slide nội dung, đủ 5 ngành: nhà hàng / quán ăn · nails · tiệm tóc · mỹ phẩm · vlog. Mỗi ví dụ 1 dòng cụ thể (cảnh quay, câu chữ, món, dịch vụ), không chung chung.
- 1 nhãn mẹo / slide (LỜI KHUYÊN, QUY TẮC VÀNG, LỖI HAY GẶP, BÀI TẬP).
- Giữ cùng font, màu, lưới với bìa; nền kem/ảnh thật làm dịu, 2–3 mục/slide, Termes 30–34px (tối thiểu 28px).
- **Luật chữ:** xưng "tui", gọi "các bạn" (caption có thể gọi "sốp"). Ví dụ theo ngành. Không gạch ngang dài, không "follow". Số tiền ghi "ví dụ / giả định". Số liệu phải có nguồn.
- Xen kẽ A / B giữa các bài liền nhau.

## Quy trình 1 bài
1. Chủ kênh nói (ghi âm / ghi chú) chủ đề, cho ai, vì sao quan tâm.
2. Claude chọn dạng nội dung (A đến G trong `content-formats.md`), viết chữ 7 slide vào `outline.md`. **Ưu tiên dạng A "kênh cho [nhóm người]" và chủ đề video đã chạy tốt.**
3. Chủ kênh duyệt chữ.
4. Claude dựng `post.json`, render `slide-1` đến `slide-7.png` + `cover.mp4`, tự xem lại từng slide theo checklist.
5. Chủ kênh góp ý, Claude sửa đúng chỗ được nói.
6. Caption (chủ kênh chốt 12/2026): mở bằng một cảnh quen hoặc nỗi lo của người xem, 4–6 gạch đầu dòng tóm nội dung slide, 1 dòng "Mỗi slide có ví dụ cho nhà hàng, nails, tiệm tóc, mỹ phẩm, vlog" nếu bài có. **Không hashtag.** Kết bằng đúng CTA: "Comment PLAN để nhận bộ hướng dẫn xây kênh cực chi tiết." Slide cuối dùng cùng CTA này. Mẫu: `carousel/caption-dang.md`, `carousel/caption-7-moi.md`.

## Đang thử (chờ chủ kênh duyệt)
- CTA carousel: đổi "COMMENT KÊNH" sang câu hỏi dễ trả lời ở slide cuối (ví dụ "Tiệm bạn ngành gì? Comment để tui gợi ý dạng kênh hợp") **(đề xuất, chờ duyệt)**.
- Ghép cặp: mỗi video top ra một carousel cùng chủ đề trong 2 đến 3 ngày sau, caption video dẫn sang "chi tiết trong bài ảnh" **(đề xuất, chờ duyệt)**.
