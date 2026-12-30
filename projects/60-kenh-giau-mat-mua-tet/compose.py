# Video 60 — carousel bài 7 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('lens', {'text': (18, 64, 56), 'badge': [(34, 150, 124), (18, 64, 56)], 'badge_fg': (242, 252, 248), 'accent': (34, 150, 124)})
PAGES = [('01–03', 'Ý tưởng số 1 đến 3', [(1, 'Cận tay làm sản phẩm'), (2, 'Trước và sau'), (3, 'Góc tiệm đón Tết')]), ('04–06', 'Ý tưởng số 4 đến 6', [(4, 'Bảng màu Tết'), (5, 'Góc nhìn của khách'), (6, 'Kể chuyện bằng giọng đọc')]), ('07–10', 'Ý tưởng số 7 đến 10', [(7, 'Hỏi đáp bằng chữ'), (8, 'Lịch nhận đơn Tết'), (9, 'Dọn tiệm cuối năm'), (10, 'Gợi ý đồ đi chúc Tết')])]
run(dict(num=60, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (242, 252, 248), 'hookA_fg': (18, 64, 56), 'hookA_tape': (255, 160, 140), 'hookB': (34, 150, 124), 'hookB_fg': (242, 252, 248), 'hookB_hl': (18, 64, 56), 'sub': (255, 160, 140), 'sub_fg': (18, 64, 56), 'label_bg': (18, 64, 56), 'label_fg': (255, 160, 140), 'label_sh': (34, 150, 124), 'title_fg': (18, 64, 56), 'tape': [(255, 160, 140), (34, 150, 124)], 'out': (242, 252, 248), 'out_fg': (18, 64, 56), 'out_hl': (255, 160, 140), 'doodle': (34, 150, 124), 'dots': (18, 64, 56)}, styles=[((242, 252, 248), 'plain'), ((208, 240, 230), 'plain')],
         hook=('KÊNH GIẤU MẶT\nMÙA TẾT', '10 ý tưởng video Tết\nkhông cần lộ mặt', 'không cần lộ mặt', 'tiệm nào cũng dùng được'),
         outro=('Giấu mặt', 'vẫn có hồn', 'có hồn'), emojis=('magnifying-glass-tilted-left', 'light-bulb'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
