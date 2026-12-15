# Video 45 — listvid + rowstyles ('swatch'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('swatch', {'text': (24, 40, 80), 'badge': [(60, 100, 200), (24, 40, 80)], 'badge_fg': (244, 248, 255), 'accent': (60, 100, 200)})
run(dict(num=45, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (244, 248, 255), 'hookA_fg': (24, 40, 80), 'hookA_tape': (255, 222, 90), 'hookB': (60, 100, 200), 'hookB_fg': (244, 248, 255), 'hookB_hl': (24, 40, 80), 'sub': (255, 222, 90), 'sub_fg': (24, 40, 80), 'label_bg': (24, 40, 80), 'label_fg': (255, 222, 90), 'label_sh': (60, 100, 200), 'title_fg': (24, 40, 80), 'tape': [(255, 222, 90), (60, 100, 200)], 'out': (244, 248, 255), 'out_fg': (24, 40, 80), 'out_hl': (255, 222, 90), 'doodle': (60, 100, 200), 'dots': (24, 40, 80)}, styles=[((244, 248, 255), 'plain'), ((204, 222, 250), 'plain')],
         hook=('HƯỚNG NỘI\nSỢ NGƯỜI QUEN THẤY?', '15 cách xây kênh mà không ngại', 'không ngại', 'Riêng tư trước, tự tin sau'),
         outro=('Người quen lướt qua,', 'người lạ mới cần bạn', 'người lạ'), emojis=('bust-in-silhouette', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
