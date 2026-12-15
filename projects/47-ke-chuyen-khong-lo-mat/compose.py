# Video 47 — listvid + rowstyles ('box'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('box', {'text': (25, 25, 25), 'badge': [(60, 60, 60), (25, 25, 25)], 'badge_fg': (250, 250, 245), 'accent': (60, 60, 60)})
run(dict(num=47, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=13.5, page_durs=[4.0, 4.0], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (250, 250, 245), 'hookA_fg': (25, 25, 25), 'hookA_tape': (255, 222, 40), 'hookB': (60, 60, 60), 'hookB_fg': (250, 250, 245), 'hookB_hl': (25, 25, 25), 'sub': (255, 222, 40), 'sub_fg': (25, 25, 25), 'label_bg': (25, 25, 25), 'label_fg': (255, 222, 40), 'label_sh': (60, 60, 60), 'title_fg': (25, 25, 25), 'tape': [(255, 222, 40), (60, 60, 60)], 'out': (250, 250, 245), 'out_fg': (25, 25, 25), 'out_hl': (255, 222, 40), 'doodle': (60, 60, 60), 'dots': (25, 25, 25)}, styles=[((250, 250, 245), 'plain'), ((232, 232, 226), 'plain')],
         hook=('KỂ CHUYỆN\nKHÔNG LỘ MẶT', '20 cách kể bằng tay,\nđồ vật, chữ trên màn hình', 'bằng tay', 'Kênh giấu mặt vẫn kể chuyện được'),
         outro=('Không lộ mặt,', 'chuyện vẫn chạm người xem', 'chạm'), emojis=('movie-camera', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
