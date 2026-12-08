# Video 34 — listvid + rowstyles ('stamp'). Cấu hình ở projects/themes_dot12.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('stamp', dict(text=(62,40,28),badge=[(246,237,221)],badge_fg=(62,40,28),accent=(217,119,59)))
run(dict(num=34, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=17.5, page_durs=[3, 3, 3, 3], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=150,
         theme=dict(hookA=(204,168,128),hookA_fg=(62,40,28),hookA_tape=(246,237,221),hookB=(246,237,221),hookB_fg=(62,40,28),hookB_hl=(217,119,59),sub=(217,119,59),sub_fg=(246,237,221),label_bg=(62,40,28),label_fg=(246,237,221),label_sh=(217,119,59),title_fg=(62,40,28),tape=[(246,237,221),(217,119,59)],out=(246,237,221),out_fg=(62,40,28),out_hl=(240,190,140),doodle=(217,119,59),dots=(62,40,28)), styles=[((246,237,221),'plain'),((204,168,128),'plain')],
         hook=('KÊNH GIẤU MẶT 2027', '20 dạng video không cần lộ mặt', 'không cần lộ mặt', 'Vẫn có người theo dõi'),
         outro=('Không lộ mặt vẫn được nhớ,', 'nếu có dấu ấn riêng', 'dấu ấn riêng'), emojis=('writing-hand', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
