# Video 78 — carousel bài 25 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('stamp', {'text': (80, 40, 30), 'badge': [(240, 120, 90), (80, 40, 30)], 'badge_fg': (255, 246, 240), 'accent': (240, 120, 90)})
PAGES = [('Ý TƯỞNG', '10 ý tưởng video', [(1, 'Một ngày ở tiệm'), (2, 'Trước và sau'), (3, 'Trả lời câu khách hay hỏi'), (4, 'Món bán chạy nhất và vì sao'), (5, 'Hậu trường chuẩn bị đơn'), (6, 'Mẹo dùng hoặc bảo quản'), (7, 'So sánh 2 lựa chọn'), (8, 'Câu chuyện khách quen'), (9, 'Sai lầm khách hay gặp'), (10, 'Theo mùa và dịp lễ')]), ('52 TUẦN', 'Biến 10 ý thành 52 tuần', [(11, 'Xoay vòng'), (12, 'Đổi sản phẩm'), (13, 'Đổi mùa'), (14, 'Đổi khách'), (15, 'Ghi lại ý được hỏi nhiều')])]
run(dict(num=78, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=12.5, page_durs=[4, 3], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (255, 246, 240), 'hookA_fg': (80, 40, 30), 'hookA_tape': (100, 160, 170), 'hookB': (240, 120, 90), 'hookB_fg': (255, 246, 240), 'hookB_hl': (80, 40, 30), 'sub': (100, 160, 170), 'sub_fg': (80, 40, 30), 'label_bg': (80, 40, 30), 'label_fg': (100, 160, 170), 'label_sh': (240, 120, 90), 'title_fg': (80, 40, 30), 'tape': [(100, 160, 170), (240, 120, 90)], 'out': (255, 246, 240), 'out_fg': (80, 40, 30), 'out_hl': (100, 160, 170), 'doodle': (240, 120, 90), 'dots': (80, 40, 30)}, styles=[((255, 246, 240), 'plain'), ((255, 226, 210), 'plain')],
         hook=('ĐĂNG CẢ NĂM\nKHÔNG BÍ BÀI', '10 ý tưởng video cho shop', '10 ý tưởng', 'Dễ áp dụng cho mọi ngách'),
         outro=('Không cạn ý,', 'chỉ cần đổi cách kể', 'đổi cách kể'), emojis=('spiral-calendar', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
