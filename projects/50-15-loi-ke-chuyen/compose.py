# Video 50 — listvid + rowstyles ('note'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('note', {'text': (30, 30, 36), 'badge': [(205, 45, 45), (30, 30, 36)], 'badge_fg': (246, 244, 240), 'accent': (205, 45, 45)})
run(dict(num=50, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (246, 244, 240), 'hookA_fg': (30, 30, 36), 'hookA_tape': (255, 215, 0), 'hookB': (205, 45, 45), 'hookB_fg': (246, 244, 240), 'hookB_hl': (30, 30, 36), 'sub': (255, 215, 0), 'sub_fg': (30, 30, 36), 'label_bg': (30, 30, 36), 'label_fg': (255, 215, 0), 'label_sh': (205, 45, 45), 'title_fg': (30, 30, 36), 'tape': [(255, 215, 0), (205, 45, 45)], 'out': (246, 244, 240), 'out_fg': (30, 30, 36), 'out_hl': (255, 215, 0), 'doodle': (205, 45, 45), 'dots': (30, 30, 36)}, styles=[((246, 244, 240), 'plain'), ((220, 218, 214), 'plain')],
         hook=('15 LỖI KỂ CHUYỆN', 'người xem lướt qua\nngay giây thứ 3', 'giây thứ 3', 'Kiểm lại video của bạn trước khi đăng'),
         outro=('Kể ít mà đúng,', 'người xem ở lại tới cuối', 'tới cuối'), emojis=('warning', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
