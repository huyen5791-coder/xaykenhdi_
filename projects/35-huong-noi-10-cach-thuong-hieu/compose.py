# Video 35 — listvid + rowstyles ('lens'). Cấu hình ở projects/themes_dot12.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('lens', dict(text=(252,244,230),badge=[(255,214,90)],accent=(255,214,90)))
run(dict(num=35, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=11.5, page_durs=[3, 3], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme=dict(hookA=(47,74,58),hookA_fg=(252,244,230),hookA_tape=(201,123,107),hookB=(201,123,107),hookB_fg=(252,244,230),hookB_hl=(47,74,58),sub=(255,214,90),sub_fg=(47,74,58),label_bg=(255,214,90),label_fg=(47,74,58),label_sh=(30,45,36),title_fg=(252,244,230),tape=[(255,214,90),(252,244,230)],out=(252,244,230),out_fg=(47,74,58),out_hl=(255,214,90),doodle=(255,214,90),dots=(252,244,230)), styles=[((201,123,107),'plain'),((47,74,58),'plain')],
         hook=('NGƯỜI HƯỚNG NỘI\nXÂY KÊNH', '10 cách xây thương hiệu\ncá nhân không ồn ào', 'không ồn ào', 'Không cần nói nhiều, chỉ cần đều'),
         outro=('Thương hiệu không cần to tiếng,', 'cần nhất quán', 'nhất quán'), emojis=('light-bulb', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
