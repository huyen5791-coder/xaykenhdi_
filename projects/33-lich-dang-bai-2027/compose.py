# Video 33 — listvid + rowstyles ('box'). Cấu hình ở projects/themes_dot12.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('box', dict(text=(28,48,92),badge=[(28,48,92)],badge_fg=(255,214,64),accent=(190,45,55)), wrap=True)
run(dict(num=33, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=16.0, page_durs=[3.5, 4, 3], rstep=0.12, rowh=(140, 160),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=150,
         theme=dict(hookA=(250,250,244),hookA_fg=(28,48,92),hookA_tape=(80,120,190),hookB=(28,48,92),hookB_fg=(250,250,244),hookB_hl=(190,45,55),sub=(255,214,64),sub_fg=(28,48,92),label_bg=(28,48,92),label_fg=(255,214,64),label_sh=(80,120,190),title_fg=(28,48,92),tape=[(255,214,64),(80,120,190)],out=(250,250,244),out_fg=(28,48,92),out_hl=(255,214,64),doodle=(190,45,55),dots=(80,120,190),keep_kind=True), styles=[((250,250,244),'grid'),((250,250,244),'grid')],
         hook=('LỊCH ĐĂNG BÀI 2027', '3 nền tảng trong 1 tuần', '3 nền tảng', 'TikTok · Facebook · Instagram — copy là dùng'),
         outro=('Lịch tốt là', 'lịch mình giữ được', 'giữ được'), emojis=('spiral-calendar', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
