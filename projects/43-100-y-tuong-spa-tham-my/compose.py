# Video 43 — listvid + rowstyles ('stamp'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('stamp', {'text': (96, 50, 70), 'badge': [(190, 90, 130), (96, 50, 70)], 'badge_fg': (255, 248, 250), 'accent': (190, 90, 130)})
run(dict(num=43, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=45.5, page_durs=[4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (255, 248, 250), 'hookA_fg': (96, 50, 70), 'hookA_tape': (255, 230, 150), 'hookB': (190, 90, 130), 'hookB_fg': (255, 248, 250), 'hookB_hl': (96, 50, 70), 'sub': (255, 230, 150), 'sub_fg': (96, 50, 70), 'label_bg': (96, 50, 70), 'label_fg': (255, 230, 150), 'label_sh': (190, 90, 130), 'title_fg': (96, 50, 70), 'tape': [(255, 230, 150), (190, 90, 130)], 'out': (255, 248, 250), 'out_fg': (96, 50, 70), 'out_hl': (255, 230, 150), 'doodle': (190, 90, 130), 'dots': (96, 50, 70)}, styles=[((255, 248, 250), 'plain'), ((248, 214, 226), 'plain')],
         hook=('100 Ý TƯỞNG CONTENT\nSPA, THẨM MỸ', 'không cần lộ mặt khách', 'lộ mặt', '10 nhóm × 10 ý · lưu lại dùng dần'),
         outro=('100 ý, mỗi tuần 2 bài,', 'đủ đăng cả năm', 'cả năm'), emojis=('lipstick', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
