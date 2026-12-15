# Video 44 — listvid + rowstyles ('calendar'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('calendar', {'text': (30, 56, 36), 'badge': [(60, 120, 70), (30, 56, 36)], 'badge_fg': (248, 246, 232), 'accent': (60, 120, 70)})
run(dict(num=44, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=13.5, page_durs=[4.0, 4.0], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (248, 246, 232), 'hookA_fg': (30, 56, 36), 'hookA_tape': (250, 200, 80), 'hookB': (60, 120, 70), 'hookB_fg': (248, 246, 232), 'hookB_hl': (30, 56, 36), 'sub': (250, 200, 80), 'sub_fg': (30, 56, 36), 'label_bg': (30, 56, 36), 'label_fg': (250, 200, 80), 'label_sh': (60, 120, 70), 'title_fg': (30, 56, 36), 'tape': [(250, 200, 80), (60, 120, 70)], 'out': (248, 246, 232), 'out_fg': (30, 56, 36), 'out_hl': (250, 200, 80), 'doodle': (60, 120, 70), 'dots': (30, 56, 36)}, styles=[((248, 246, 232), 'plain'), ((214, 232, 196), 'plain')],
         hook=('20 CHUYỆN NHỎ\nHẰNG NGÀY', 'biến thành video kể chuyện', 'kể chuyện', 'Không cần biến cố lớn mới có chuyện để kể'),
         outro=('Chuyện nhỏ kể thật,', 'người xem nhớ lâu', 'kể thật'), emojis=('thought-balloon', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
