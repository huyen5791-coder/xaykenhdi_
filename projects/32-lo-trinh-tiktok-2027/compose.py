# Video 32 — listvid + rowstyles ('circle'). Cấu hình ở projects/themes_dot12.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('circle', dict(text=(250,244,228),badge=[(255,200,70)],badge_fg=(31,42,68),accent=(255,200,70)))
run(dict(num=32, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3, 3, 3], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=150,
         theme=dict(hookA=(31,42,68),hookA_fg=(250,244,228),hookA_tape=(255,200,70),hookB=(255,200,70),hookB_fg=(31,42,68),hookB_hl=(255,255,255),sub=(255,255,255),sub_fg=(31,42,68),label_bg=(255,200,70),label_fg=(31,42,68),label_sh=(10,16,30),title_fg=(250,244,228),tape=[(255,200,70),(255,255,255)],out=(31,42,68),out_fg=(250,244,228),out_hl=(120,100,30),doodle=(255,200,70),dots=(250,244,228)), styles=[((31,42,68),'plain'),((44,58,92),'plain')],
         hook=('LỘ TRÌNH\nTIKTOK 2027', '12 tuần xây kênh từ 0', '12 tuần', 'Mỗi tuần 1 việc, làm theo là xong'),
         outro=('TikTok không khó,', 'chỉ cần làm đúng thứ tự', 'đúng thứ tự'), emojis=('megaphone', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
