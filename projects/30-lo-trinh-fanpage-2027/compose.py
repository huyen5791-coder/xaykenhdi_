# Video 30 — listvid + rowstyles ('calendar'). Cấu hình ở projects/themes_dot12.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('calendar', dict(text=(90,55,40),badge=[(58,110,165)],accent=(58,110,165)))
run(dict(num=30, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3, 3, 3], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=150,
         theme=dict(hookA=(255,252,247),hookA_fg=(90,55,40),hookA_tape=(58,110,165),hookB=(58,110,165),hookB_fg=(255,252,247),hookB_hl=(240,150,110),sub=(255,211,182),sub_fg=(90,55,40),label_bg=(58,110,165),label_fg=(255,252,247),label_sh=(90,55,40),title_fg=(90,55,40),tape=[(58,110,165),(255,211,182)],out=(255,252,247),out_fg=(90,55,40),out_hl=(255,211,182),doodle=(58,110,165),dots=(90,55,40)), styles=[((255,211,182),'plain'),((255,252,247),'plain')],
         hook=('LỘ TRÌNH\nFANPAGE 2027', '12 tuần đăng đúng giai đoạn', '12 tuần', 'Xây nền → tạo đà → ra đơn'),
         outro=('Đúng bài mà sai giai đoạn', 'thì vẫn không ai mua', 'sai giai đoạn'), emojis=('spiral-calendar', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
