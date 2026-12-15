# Video 42 — listvid + rowstyles ('box'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('box', {'text': (40, 48, 60), 'badge': [(84, 104, 140), (40, 48, 60)], 'badge_fg': (245, 245, 240), 'accent': (84, 104, 140)})
run(dict(num=42, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=17.5, page_durs=[4.0, 4.0, 4.0], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (245, 245, 240), 'hookA_fg': (40, 48, 60), 'hookA_tape': (255, 170, 90), 'hookB': (84, 104, 140), 'hookB_fg': (245, 245, 240), 'hookB_hl': (40, 48, 60), 'sub': (255, 170, 90), 'sub_fg': (40, 48, 60), 'label_bg': (40, 48, 60), 'label_fg': (255, 170, 90), 'label_sh': (84, 104, 140), 'title_fg': (40, 48, 60), 'tape': [(255, 170, 90), (84, 104, 140)], 'out': (245, 245, 240), 'out_fg': (40, 48, 60), 'out_hl': (255, 170, 90), 'doodle': (84, 104, 140), 'dots': (40, 48, 60)}, styles=[((245, 245, 240), 'plain'), ((214, 222, 230), 'plain')],
         hook=('NGƯỜI HƯỚNG NỘI', '30 ý tưởng video\nkhông cần nói một câu', 'không cần nói', 'Chỉ cần tay, chữ và cảnh quay'),
         outro=('Không cần nói nhiều,', 'chỉ cần đăng đều', 'đăng đều'), emojis=('shushing-face', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
