# Video 71 — carousel bài 18 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('stamp', {'text': (90, 16, 16), 'badge': [(200, 36, 36), (90, 16, 16)], 'badge_fg': (255, 246, 232), 'accent': (200, 36, 36)})
PAGES = [('MẪU', '6 tình huống, 6 câu nhắn', [(1, 'Khách hỏi giá rồi im'), (2, 'Khách phân vân 2 mẫu'), (3, 'Khách nói giá hơi cao'), (4, 'Khách khen đẹp, hỏi ship'), (5, 'Khách nói để suy nghĩ thêm'), (6, 'Nhắc lại sau vài ngày')]), ('CÁCH', '4 cách để tin nhắn nghe tự nhiên', [(7, 'Lưu sẵn một chỗ'), (8, 'Gọi đúng tên khách'), (9, 'Mỗi tin một câu hỏi'), (10, 'Nhắn vào giờ khách hay online')])]
run(dict(num=71, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=12.5, page_durs=[4, 3], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (255, 246, 232), 'hookA_fg': (90, 16, 16), 'hookA_tape': (255, 196, 60), 'hookB': (200, 36, 36), 'hookB_fg': (255, 246, 232), 'hookB_hl': (90, 16, 16), 'sub': (255, 196, 60), 'sub_fg': (90, 16, 16), 'label_bg': (90, 16, 16), 'label_fg': (255, 196, 60), 'label_sh': (200, 36, 36), 'title_fg': (90, 16, 16), 'tape': [(255, 196, 60), (200, 36, 36)], 'out': (255, 246, 232), 'out_fg': (90, 16, 16), 'out_hl': (255, 196, 60), 'doodle': (200, 36, 36), 'dots': (90, 16, 16)}, styles=[((255, 246, 232), 'plain'), ((252, 226, 206), 'plain')],
         hook=('CHỐT ĐƠN\nMÀ KHÔNG CẦN NÓI NHIỀU', '6 mẫu tin nhắn', '6 mẫu', 'cho người hướng nội'),
         outro=('Lưu lại,', 'khách nhắn là copy liền', 'copy liền'), emojis=('shopping-bags', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
