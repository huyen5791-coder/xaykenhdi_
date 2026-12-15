# Video 40 — listvid + rowstyles ('note'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('note', {'text': (74, 20, 30), 'badge': [(200, 40, 60), (74, 20, 30)], 'badge_fg': (255, 246, 236), 'accent': (200, 40, 60)})
run(dict(num=40, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=45.5, page_durs=[4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (255, 246, 236), 'hookA_fg': (74, 20, 30), 'hookA_tape': (255, 205, 90), 'hookB': (200, 40, 60), 'hookB_fg': (255, 246, 236), 'hookB_hl': (74, 20, 30), 'sub': (255, 205, 90), 'sub_fg': (74, 20, 30), 'label_bg': (74, 20, 30), 'label_fg': (255, 205, 90), 'label_sh': (200, 40, 60), 'title_fg': (74, 20, 30), 'tape': [(255, 205, 90), (200, 40, 60)], 'out': (255, 246, 236), 'out_fg': (74, 20, 30), 'out_hl': (255, 205, 90), 'doodle': (200, 40, 60), 'dots': (74, 20, 30)}, styles=[((255, 246, 236), 'plain'), ((250, 215, 215), 'plain')],
         hook=('100 Ý TƯỞNG CONTENT\nSHOP QUẦN ÁO', 'đăng cả năm không cạn ý', 'cả năm', '10 nhóm × 10 ý · lưu lại dùng dần'),
         outro=('100 ý, mỗi tuần 2 bài,', 'đủ đăng cả năm', 'cả năm'), emojis=('shopping-bags', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
