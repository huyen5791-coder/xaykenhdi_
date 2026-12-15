# Video 41 — listvid + rowstyles ('circle'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('circle', {'text': (16, 60, 64), 'badge': [(20, 130, 130), (16, 60, 64)], 'badge_fg': (240, 250, 246), 'accent': (20, 130, 130)})
run(dict(num=41, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=17.5, page_durs=[4.0, 4.0, 4.0], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (240, 250, 246), 'hookA_fg': (16, 60, 64), 'hookA_tape': (255, 214, 102), 'hookB': (20, 130, 130), 'hookB_fg': (240, 250, 246), 'hookB_hl': (16, 60, 64), 'sub': (255, 214, 102), 'sub_fg': (16, 60, 64), 'label_bg': (16, 60, 64), 'label_fg': (255, 214, 102), 'label_sh': (20, 130, 130), 'title_fg': (16, 60, 64), 'tape': [(255, 214, 102), (20, 130, 130)], 'out': (240, 250, 246), 'out_fg': (16, 60, 64), 'out_hl': (255, 214, 102), 'doodle': (20, 130, 130), 'dots': (16, 60, 64)}, styles=[((240, 250, 246), 'plain'), ((190, 230, 222), 'plain')],
         hook=('KỂ CHUYỆN BÁN HÀNG', '30 câu chuyển từ chuyện\nsang chốt đơn không lộ liễu', 'chốt đơn', 'Điền chuyện của bạn vào chỗ ___'),
         outro=('Kể chuyện trước,', 'chốt đơn nhẹ sau', 'chốt đơn'), emojis=('speech-balloon', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
