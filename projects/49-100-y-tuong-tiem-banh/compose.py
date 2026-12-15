# Video 49 — listvid + rowstyles ('stamp'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('stamp', {'text': (90, 60, 20), 'badge': [(200, 130, 40), (90, 60, 20)], 'badge_fg': (255, 251, 236), 'accent': (200, 130, 40)})
run(dict(num=49, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=45.5, page_durs=[4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (255, 251, 236), 'hookA_fg': (90, 60, 20), 'hookA_tape': (250, 180, 190), 'hookB': (200, 130, 40), 'hookB_fg': (255, 251, 236), 'hookB_hl': (90, 60, 20), 'sub': (250, 180, 190), 'sub_fg': (90, 60, 20), 'label_bg': (90, 60, 20), 'label_fg': (250, 180, 190), 'label_sh': (200, 130, 40), 'title_fg': (90, 60, 20), 'tape': [(250, 180, 190), (200, 130, 40)], 'out': (255, 251, 236), 'out_fg': (90, 60, 20), 'out_hl': (250, 180, 190), 'doodle': (200, 130, 40), 'dots': (90, 60, 20)}, styles=[((255, 251, 236), 'plain'), ((255, 232, 170), 'plain')],
         hook=('100 Ý TƯỞNG CONTENT\nTIỆM BÁNH, ĐỒ ĂN', 'đăng cả năm không cạn ý', 'cả năm', 'Bán online từ bếp nhà cũng dùng được'),
         outro=('100 ý, mỗi tuần 2 bài,', 'đủ đăng cả năm', 'cả năm'), emojis=('shortcake', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
