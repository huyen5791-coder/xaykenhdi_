# Video 51 — listvid + rowstyles ('calendar'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('calendar', {'text': (20, 70, 60), 'badge': [(40, 160, 130), (20, 70, 60)], 'badge_fg': (246, 255, 250), 'accent': (40, 160, 130)})
run(dict(num=51, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=17.5, page_durs=[3.0, 3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (246, 255, 250), 'hookA_fg': (20, 70, 60), 'hookA_tape': (255, 190, 200), 'hookB': (40, 160, 130), 'hookB_fg': (246, 255, 250), 'hookB_hl': (20, 70, 60), 'sub': (255, 190, 200), 'sub_fg': (20, 70, 60), 'label_bg': (20, 70, 60), 'label_fg': (255, 190, 200), 'label_sh': (40, 160, 130), 'title_fg': (20, 70, 60), 'tape': [(255, 190, 200), (40, 160, 130)], 'out': (246, 255, 250), 'out_fg': (20, 70, 60), 'out_hl': (255, 190, 200), 'doodle': (40, 160, 130), 'dots': (20, 70, 60)}, styles=[((246, 255, 250), 'plain'), ((200, 242, 226), 'plain')],
         hook=('NGƯỜI HƯỚNG NỘI\nQUAY VIDEO LẦN ĐẦU', '20 bước từ sợ máy quay\nđến bấm đăng', 'bấm đăng', 'Làm theo thứ tự, không cần can đảm ngay'),
         outro=('Video đầu không cần hay,', 'chỉ cần được đăng', 'được đăng'), emojis=('movie-camera', 'check-mark-button'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
