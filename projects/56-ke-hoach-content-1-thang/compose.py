# Video 56 — carousel bài 3 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('box', {'text': (20, 48, 74), 'badge': [(38, 110, 170), (20, 48, 74)], 'badge_fg': (246, 242, 230), 'accent': (38, 110, 170)})
PAGES = [('BƯỚC', '4 bước', [(1, 'Chọn 3 trụ cột'), (2, 'Viết 12 ý một lần'), (3, 'Quay gộp 1 buổi'), (4, 'Đăng đều, ghi số')]), ('VÍ DỤ', 'Lịch 4 tuần · ví dụ tiệm nails', [(5, 'Tuần 1 → Khoe sản phẩm'), (6, 'Tuần 2 → Khách hỏi'), (7, 'Tuần 3 → Hậu trường'), (8, 'Tuần 4 → Trộn 3 nhóm')])]
run(dict(num=56, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=12.5, page_durs=[3.5, 3.5], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (246, 242, 230), 'hookA_fg': (20, 48, 74), 'hookA_tape': (255, 190, 90), 'hookB': (38, 110, 170), 'hookB_fg': (246, 242, 230), 'hookB_hl': (20, 48, 74), 'sub': (255, 190, 90), 'sub_fg': (20, 48, 74), 'label_bg': (20, 48, 74), 'label_fg': (255, 190, 90), 'label_sh': (38, 110, 170), 'title_fg': (20, 48, 74), 'tape': [(255, 190, 90), (38, 110, 170)], 'out': (246, 242, 230), 'out_fg': (20, 48, 74), 'out_hl': (255, 190, 90), 'doodle': (38, 110, 170), 'dots': (20, 48, 74)}, styles=[((246, 242, 230), 'plain'), ((214, 232, 242), 'plain')],
         hook=('KẾ HOẠCH CONTENT\n1 THÁNG', 'tiệm chỉ có 1 người', '1 người', '4 tuần, 4 buổi quay'),
         outro=('Tháng tới', 'làm thử', 'làm thử'), emojis=('light-bulb', 'pencil'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
