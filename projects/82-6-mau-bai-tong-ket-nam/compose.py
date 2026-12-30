# Video 82 — carousel bài 29 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('circle', {'text': (52, 30, 78), 'badge': [(128, 82, 190), (52, 30, 78)], 'badge_fg': (248, 244, 252), 'accent': (128, 82, 190)}, wrap=True)
PAGES = [('01–03', '6 mẫu bài tổng kết năm', [(1, 'Một năm nhìn lại: 3 điều tiệm làm được'), (2, 'Điều mình học được từ khách'), (3, 'Lần làm sai và cách tiệm đã sửa')]), ('04–06', '6 mẫu bài tổng kết năm', [(4, 'Cảm ơn những người phía sau tiệm'), (5, 'Món được yêu thích nhất năm'), (6, 'Điều tiệm muốn làm tốt hơn năm tới')])]
run(dict(num=82, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=11.5, page_durs=[3, 3], rstep=0.12, rowh=(140, 160),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (248, 244, 252), 'hookA_fg': (52, 30, 78), 'hookA_tape': (255, 206, 110), 'hookB': (128, 82, 190), 'hookB_fg': (248, 244, 252), 'hookB_hl': (52, 30, 78), 'sub': (255, 206, 110), 'sub_fg': (52, 30, 78), 'label_bg': (52, 30, 78), 'label_fg': (255, 206, 110), 'label_sh': (128, 82, 190), 'title_fg': (52, 30, 78), 'tape': [(255, 206, 110), (128, 82, 190)], 'out': (248, 244, 252), 'out_fg': (52, 30, 78), 'out_hl': (255, 206, 110), 'doodle': (128, 82, 190), 'dots': (52, 30, 78)}, styles=[((248, 244, 252), 'plain'), ((228, 218, 246), 'plain')],
         hook=('6 MẪU BÀI\nTỔNG KẾT NĂM', 'cách siêu tốt\nđể khách nhớ sốp', 'khách nhớ', None),
         outro=('Chọn 1 mẫu', 'và viết ngay', 'viết ngay'), emojis=('movie-camera', 'check-mark-button'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
