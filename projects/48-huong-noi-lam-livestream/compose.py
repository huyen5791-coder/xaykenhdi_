# Video 48 — listvid + rowstyles ('circle'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('circle', {'text': (80, 30, 20), 'badge': [(230, 100, 50), (80, 30, 20)], 'badge_fg': (255, 246, 234), 'accent': (230, 100, 50)})
run(dict(num=48, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (255, 246, 234), 'hookA_fg': (80, 30, 20), 'hookA_tape': (255, 230, 120), 'hookB': (230, 100, 50), 'hookB_fg': (255, 246, 234), 'hookB_hl': (80, 30, 20), 'sub': (255, 230, 120), 'sub_fg': (80, 30, 20), 'label_bg': (80, 30, 20), 'label_fg': (255, 230, 120), 'label_sh': (230, 100, 50), 'title_fg': (80, 30, 20), 'tape': [(255, 230, 120), (230, 100, 50)], 'out': (255, 246, 234), 'out_fg': (80, 30, 20), 'out_hl': (255, 230, 120), 'doodle': (230, 100, 50), 'dots': (80, 30, 20)}, styles=[((255, 246, 234), 'plain'), ((255, 214, 180), 'plain')],
         hook=('HƯỚNG NỘI\nLÀM LIVESTREAM', '15 cách live không run,\nkhông cần nói nhiều', 'không run', 'Chia 3 chặng: trước, trong, sau buổi live'),
         outro=('Live đều mỗi tuần,', 'run sẽ giảm dần', 'giảm dần'), emojis=('microphone', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
