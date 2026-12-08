# Video 36 — listvid + rowstyles ('circle'). Cấu hình ở projects/themes_dot12.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('circle', dict(text=(79,60,53),badge=[(241,160,214),(205,253,132)],badge_fg=(79,60,53),accent=(79,60,53)))
run(dict(num=36, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=17.5, page_durs=[3, 3, 3, 3], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=150,
         theme=dict(), styles=[((251,248,237),'plain'),((241,160,214),'plain'),((205,253,132),'plain'),((255,253,96),'plain')],
         hook=('NGƯỜI ĐI LÀM\nXÂY KÊNH', '20 việc trong 15 phút mỗi tối', '15 phút', 'Không cần nghỉ việc, không cần cả ngày'),
         outro=('Mỗi tối 15 phút,', 'cả năm là một kênh', '15 phút'), emojis=('writing-hand', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
