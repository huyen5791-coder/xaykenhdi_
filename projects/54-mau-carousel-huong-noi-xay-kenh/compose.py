# Video 54 — listvid + rowstyles ('circle'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('circle', {'text': (40, 54, 30), 'badge': [(92, 120, 62), (40, 54, 30)], 'badge_fg': (250, 247, 236), 'accent': (92, 120, 62)})
run(dict(num=54, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=17.5, page_durs=[3.0, 3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1600, 1930, 2150], big_size=140,
         theme={'hookA': (250, 247, 236), 'hookA_fg': (40, 54, 30), 'hookA_tape': (255, 200, 120), 'hookB': (92, 120, 62), 'hookB_fg': (250, 247, 236), 'hookB_hl': (40, 54, 30), 'sub': (255, 200, 120), 'sub_fg': (40, 54, 30), 'label_bg': (40, 54, 30), 'label_fg': (255, 200, 120), 'label_sh': (92, 120, 62), 'title_fg': (40, 54, 30), 'tape': [(255, 200, 120), (92, 120, 62)], 'out': (250, 247, 236), 'out_fg': (40, 54, 30), 'out_hl': (255, 200, 120), 'doodle': (92, 120, 62), 'dots': (40, 54, 30)}, styles=[((250, 247, 236), 'plain'), ((222, 232, 206), 'plain')],
         hook=('NGƯỜI HƯỚNG NỘI\nXÂY KÊNH', '20 cách làm theo\nkiểu của mình', 'kiểu của mình', 'Không cần diễn, không cần nói nhiều'),
         outro=('Lưu lại,', 'làm dần', 'làm dần'), emojis=('bust-in-silhouette', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
