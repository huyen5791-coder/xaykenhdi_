# Video 83 — carousel bài 30 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('note', {'text': (90, 16, 16), 'badge': [(200, 36, 36), (90, 16, 16)], 'badge_fg': (255, 246, 232), 'accent': (200, 36, 36)}, wrap=True)
PAGES = [('4 BƯỚC', '4 bước', [(1, 'Mùng 6–10 → Báo mở cửa lại, cảm ơn khách'), (2, 'Tuần 2 → Nhìn lại số Tết, chọn 3 trụ'), (3, 'Tuần 3 → Lên lịch tháng, quay gộp 1 buổi'), (4, 'Cuối tháng Giêng → Kéo khách quay lại')]), ('01–05', '10 việc tuần đầu mở cửa', [(1, 'Cập nhật giờ mở cửa trên trang và bản đồ'), (2, 'Đổi ảnh bìa mới cho năm mới'), (3, 'Trả lời hết tin nhắn tồn dịp Tết'), (4, 'Đăng bài báo mở cửa lại'), (5, 'Ghim bài mở cửa lên đầu trang')]), ('06–10', '10 việc tuần đầu mở cửa', [(6, 'Đăng tin ngắn hậu trường ngày đầu'), (7, 'Cảm ơn khách đã ủng hộ mùa Tết'), (8, 'Kiểm tra hàng, cập nhật món còn, món hết'), (9, 'Gom ảnh, video Tết vào một thư mục'), (10, 'Ghi lại những câu khách hỏi nhiều nhất')])]
run(dict(num=83, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=16.0, page_durs=[3.5, 3.5, 3.5], rstep=0.12, rowh=(140, 160),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (255, 246, 232), 'hookA_fg': (90, 16, 16), 'hookA_tape': (255, 196, 60), 'hookB': (200, 36, 36), 'hookB_fg': (255, 246, 232), 'hookB_hl': (90, 16, 16), 'sub': (255, 196, 60), 'sub_fg': (90, 16, 16), 'label_bg': (90, 16, 16), 'label_fg': (255, 196, 60), 'label_sh': (200, 36, 36), 'title_fg': (90, 16, 16), 'tape': [(255, 196, 60), (200, 36, 36)], 'out': (255, 246, 232), 'out_fg': (90, 16, 16), 'out_hl': (255, 196, 60), 'doodle': (200, 36, 36), 'dots': (90, 16, 16)}, styles=[((255, 246, 232), 'plain'), ((252, 226, 206), 'plain')],
         hook=('LỘ TRÌNH\nXÂY KÊNH SAU TẾT', '4 bước đơn giản, dễ làm', '4 bước', 'siêu dễ áp dụng'),
         outro=('Mở cửa lại, nhìn lại số,', 'lên lịch, kéo khách quay lại', 'kéo khách'), emojis=('thought-balloon', 'pencil'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
