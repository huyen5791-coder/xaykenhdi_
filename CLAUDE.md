# Xưởng nội dung video @xaykenhdi_

Đội agent làm video ngắn dọc cho kênh **@xaykenhdi_**: xây kênh TikTok / Reels từ 0, kênh giấu mặt, bán hàng online.
Nói chuyện với chủ kênh bằng **tiếng Việt**, ngắn gọn.

## Quy trình
```
y-tuong ─> [chủ kênh chọn ý] ─> noi-dung-video ─> [chủ kênh sửa, quay clip dọc]
        ─> dung-video ─> [chủ kênh góp ý / tự đăng]
```
| Agent (skill) | Việc | Đầu ra |
|---|---|---|
| `y-tuong` | Đề xuất chủ đề, không trùng video cũ | Bảng ý tưởng trong `BOARD.md` |
| `noi-dung-video` | Nội dung chữ theo mốc giây + caption + gợi ý quay | `projects/NN-<slug>/noi-dung.md` |
| `dung-video` | Clip + nội dung → video giấy xé scrapbook | `work/NN-<slug>.mp4` |

## Tài liệu
- `style/content-style.md` — giọng văn, khuôn chủ đề, format mốc giây, CTA.
- `style/edit-style.md` — brand, chất liệu, chuyển động, quy tắc dựng bắt buộc.
- `style/carousel-style.md` — style carousel Instagram 1080×1350 + điều số liệu Fanpage cho thấy.
- `BAN-GIAO.md` — ghi chú bàn giao gốc (15 video đầu). Trang bàn giao: https://claude.ai/artifact/C3Q8SveEL6rh6WJNpBxVWd
- `BOARD.md` — danh sách video đã làm / đang làm / ý tưởng chờ duyệt.

## Quy tắc chung
- Không bịa số liệu hay trải nghiệm của chủ kênh; câu chưa chắc ghi **[xác nhận]**.
- Không tự thêm CTA; đề xuất thì ghi "(đề xuất, chờ duyệt)".
- Không logo nền tảng thật, không nhân vật có bản quyền.
- Không đưa tên model AI vào file, commit hay video.
- Chủ kênh bảo xuất gì thì chỉ xuất đúng thứ đó (ví dụ chỉ caption), không đóng gói lại ảnh, video hay file khác.
- Chỉ commit / push khi chủ kênh yêu cầu.
- Media (clip, mp4, wav, frames, `r3d/out`, `icons/png`, `mont/`, `node_modules/`) không commit.
