# Video 31 — listvid + rowstyles ('swatch'). Cấu hình ở projects/themes_dot12.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('swatch', dict(text=(47,74,58),badge=[(255,127,110),(47,74,58)],badge_fg=(255,255,255),accent=(255,127,110)))
run(dict(num=31, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3, 3, 3], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=150,
         theme=dict(hookA=(255,255,255),hookA_fg=(47,74,58),hookA_tape=(255,127,110),hookB=(191,232,214),hookB_fg=(47,74,58),hookB_hl=(255,127,110),sub=(255,127,110),sub_fg=(255,255,255),label_bg=(255,127,110),label_fg=(255,255,255),label_sh=(47,74,58),title_fg=(47,74,58),tape=[(255,127,110),(191,232,214)],out=(255,255,255),out_fg=(47,74,58),out_hl=(191,232,214),doodle=(255,127,110),dots=(47,74,58)), styles=[((222,244,234),'plain'),((255,255,255),'plain')],
         hook=('LỘ TRÌNH\nINSTAGRAM 2027', '12 tuần xây trang từ 0', '12 tuần', 'Lưới đẹp, bài được lưu, có người theo dõi'),
         outro=('Trên Instagram,', 'bài được lưu mới là bài có giá trị', 'được lưu'), emojis=('bookmark', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
