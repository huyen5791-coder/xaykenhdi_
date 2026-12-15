# Video 53 — listvid + rowstyles ('lens'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('lens', {'text': (20, 52, 44), 'badge': [(36, 92, 74), (20, 52, 44)], 'badge_fg': (250, 250, 240), 'accent': (36, 92, 74)})
run(dict(num=53, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=45.5, page_durs=[4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (250, 250, 240), 'hookA_fg': (20, 52, 44), 'hookA_tape': (255, 224, 100), 'hookB': (36, 92, 74), 'hookB_fg': (250, 250, 240), 'hookB_hl': (20, 52, 44), 'sub': (255, 224, 100), 'sub_fg': (20, 52, 44), 'label_bg': (20, 52, 44), 'label_fg': (255, 224, 100), 'label_sh': (36, 92, 74), 'title_fg': (20, 52, 44), 'tape': [(255, 224, 100), (36, 92, 74)], 'out': (250, 250, 240), 'out_fg': (20, 52, 44), 'out_hl': (255, 224, 100), 'doodle': (36, 92, 74), 'dots': (20, 52, 44)}, styles=[((250, 250, 240), 'plain'), ((220, 236, 222), 'plain')],
         hook=('100 Ý TƯỞNG CONTENT\nGIA SƯ, LỚP HỌC', 'đăng cả năm không cạn ý', 'cả năm', 'Gia sư, lớp nhỏ, trung tâm đều dùng được'),
         outro=('100 ý, mỗi tuần 2 bài,', 'đủ đăng cả năm', 'cả năm'), emojis=('books', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
