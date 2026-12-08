# Video 28 — listvid + rowstyles ('note'). Cấu hình ở projects/themes_dot12.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('note', dict(text=(59,44,94),badge=[(228,243,90)],badge_fg=(59,44,94),accent=(59,44,94)))
run(dict(num=28, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=17.5, page_durs=[3, 3, 3, 3], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme=dict(hookA=(255,255,255),hookA_fg=(59,44,94),hookA_tape=(228,243,90),hookB=(59,44,94),hookB_fg=(255,255,255),hookB_hl=(150,120,215),sub=(228,243,90),sub_fg=(59,44,94),label_bg=(59,44,94),label_fg=(228,243,90),label_sh=(150,130,200),title_fg=(59,44,94),tape=[(228,243,90),(255,255,255)],out=(236,229,250),out_fg=(59,44,94),out_hl=(228,243,90),doodle=(59,44,94),dots=(59,44,94)), styles=[((217,204,242),'plain'),((255,255,255),'plain')],
         hook=('NGƯỜI HƯỚNG NỘI\nLÀM KÊNH', '20 điều KHÔNG nên đăng', 'KHÔNG nên đăng', 'Giữ an toàn cho mình và gia đình'),
         outro=('Chia sẻ để kết nối,', 'không phải để lộ hết', 'không phải để lộ hết'), emojis=('bust-in-silhouette', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
