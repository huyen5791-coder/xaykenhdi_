# Video 46 — listvid + rowstyles ('lens'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('lens', {'text': (60, 36, 24), 'badge': [(140, 82, 50), (60, 36, 24)], 'badge_fg': (250, 242, 228), 'accent': (140, 82, 50)})
run(dict(num=46, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=45.5, page_durs=[4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0], rstep=0.1, rowh=(100, 120),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (250, 242, 228), 'hookA_fg': (60, 36, 24), 'hookA_tape': (245, 190, 120), 'hookB': (140, 82, 50), 'hookB_fg': (250, 242, 228), 'hookB_hl': (60, 36, 24), 'sub': (245, 190, 120), 'sub_fg': (60, 36, 24), 'label_bg': (60, 36, 24), 'label_fg': (245, 190, 120), 'label_sh': (140, 82, 50), 'title_fg': (60, 36, 24), 'tape': [(245, 190, 120), (140, 82, 50)], 'out': (250, 242, 228), 'out_fg': (60, 36, 24), 'out_hl': (245, 190, 120), 'doodle': (140, 82, 50), 'dots': (60, 36, 24)}, styles=[((250, 242, 228), 'plain'), ((226, 200, 168), 'plain')],
         hook=('100 Ý TƯỞNG CONTENT\nQUÁN CÀ PHÊ', 'đăng cả năm không cạn ý', 'cả năm', '10 nhóm × 10 ý · lưu lại dùng dần'),
         outro=('100 ý, mỗi tuần 2 bài,', 'đủ đăng cả năm', 'cả năm'), emojis=('hot-beverage', 'bookmark'),
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
