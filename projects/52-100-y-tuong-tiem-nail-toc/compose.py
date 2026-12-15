# Video 52 — listvid + rowstyles ('swatch'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('swatch', {'text': (60, 24, 60), 'badge': [(150, 60, 150), (60, 24, 60)], 'badge_fg': (252, 244, 252), 'accent': (150, 60, 150)})
run(dict(num=52, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=45.5, page_durs=[4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (252, 244, 252), 'hookA_fg': (60, 24, 60), 'hookA_tape': (255, 210, 120), 'hookB': (150, 60, 150), 'hookB_fg': (252, 244, 252), 'hookB_hl': (60, 24, 60), 'sub': (255, 210, 120), 'sub_fg': (60, 24, 60), 'label_bg': (60, 24, 60), 'label_fg': (255, 210, 120), 'label_sh': (150, 60, 150), 'title_fg': (60, 24, 60), 'tape': [(255, 210, 120), (150, 60, 150)], 'out': (252, 244, 252), 'out_fg': (60, 24, 60), 'out_hl': (255, 210, 120), 'doodle': (150, 60, 150), 'dots': (60, 24, 60)}, styles=[((252, 244, 252), 'plain'), ((234, 210, 240), 'plain')],
         hook=('100 Ý TƯỞNG CONTENT\nTIỆM NAIL, TÓC', 'đăng cả năm không cạn ý', 'cả năm', '10 nhóm × 10 ý · lưu lại dùng dần'),
         outro=('100 ý, mỗi tuần 2 bài,', 'đủ đăng cả năm', 'cả năm'), emojis=('nail-polish', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
