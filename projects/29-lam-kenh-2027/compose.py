# Video 29 — listvid + rowstyles ('circle'). Cấu hình ở projects/themes_dot12.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('circle', dict(text=(30,28,26),badge=[(30,28,26)],badge_fg=(236,232,222),accent=(170,50,62)))
run(dict(num=29, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3, 3, 3], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=160,
         theme=dict(hookA=(236,232,222),hookA_fg=(30,28,26),hookA_tape=(170,50,62),hookB=(30,28,26),hookB_fg=(236,232,222),hookB_hl=(170,50,62),sub=(255,228,92),sub_fg=(30,28,26),label_bg=(30,28,26),label_fg=(255,228,92),label_sh=(170,50,62),title_fg=(30,28,26),tape=[(240,236,226)],header_rule=(30,28,26),out=(236,232,222),out_fg=(30,28,26),out_hl=(255,228,92),doodle=(170,50,62),dots=(30,28,26)), styles=[((236,232,222),'plain'),((226,221,208),'plain')],
         hook=('LÀM KÊNH 2027', '15 điều nên làm khác năm nay', '15 điều', 'Bắt đầu sớm, đi trước cả năm'),
         outro=('Năm mới không cần làm nhiều hơn,', 'chỉ cần làm đúng hơn', 'làm đúng hơn'), emojis=('spiral-calendar', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
