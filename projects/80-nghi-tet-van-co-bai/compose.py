# Video 80 — carousel bài 27 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('swatch', {'text': (20, 48, 74), 'badge': [(38, 110, 170), (20, 48, 74)], 'badge_fg': (246, 242, 230), 'accent': (38, 110, 170)})
PAGES = [('3 BƯỚC', '3 bước soạn trước', [(1, 'Chọn số bài và loại bài cho kỳ nghỉ'), (2, 'Quay gộp 1 đến 2 buổi trước Tết'), (3, 'Viết sẵn caption, hẹn giờ đăng')]), ('LỊCH MẪU', 'Lịch mẫu kỳ nghỉ', [(4, 'Trước Tết 2 ngày → Lịch nghỉ, ngày giao cuối'), (5, 'Trước Tết 1 ngày → Hậu trường dọn tiệm'), (6, 'Mùng 1 → Lời chúc Tết từ tiệm'), (7, 'Mùng 2 → Cảm ơn khách cả năm'), (8, 'Mùng 3 → Mẹo dùng sản phẩm dịp Tết'), (9, 'Mùng 4 → Khoảnh khắc đẹp của tiệm'), (10, 'Mùng 5 → Nhắc lịch mở cửa lại'), (11, 'Ngày mở lại → Chào năm mới, mời khách ghé')])]
run(dict(num=80, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=13.0, page_durs=[3, 4.5], rstep=0.12, rowh=(106, 126),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (246, 242, 230), 'hookA_fg': (20, 48, 74), 'hookA_tape': (255, 190, 90), 'hookB': (38, 110, 170), 'hookB_fg': (246, 242, 230), 'hookB_hl': (20, 48, 74), 'sub': (255, 190, 90), 'sub_fg': (20, 48, 74), 'label_bg': (20, 48, 74), 'label_fg': (255, 190, 90), 'label_sh': (38, 110, 170), 'title_fg': (20, 48, 74), 'tape': [(255, 190, 90), (38, 110, 170)], 'out': (246, 242, 230), 'out_fg': (20, 48, 74), 'out_hl': (255, 190, 90), 'doodle': (38, 110, 170), 'dots': (20, 48, 74)}, styles=[((246, 242, 230), 'plain'), ((214, 232, 242), 'plain')],
         hook=('NGHỈ TẾT\nVẪN CÓ BÀI', 'quay trước, đăng sau', 'đăng sau', 'Lịch đăng soạn sẵn để nghỉ Tết thật'),
         outro=('Quay trước, viết trước,', 'hẹn giờ trước', 'hẹn giờ'), emojis=('magnifying-glass-tilted-left', 'light-bulb'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
