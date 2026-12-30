# Video 81 — carousel bài 28 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('lens', {'text': (74, 36, 20), 'badge': [(214, 98, 44), (74, 36, 20)], 'badge_fg': (252, 244, 232), 'accent': (214, 98, 44)})
PAGES = [('01–04', 'Mở màn và phía sau quầy', [(1, 'Đơn hàng Tết đầu tiên của năm'), (2, 'Khách quen quay lại mỗi Tết'), (3, 'Làm hỏng rồi làm lại kịp Tết'), (4, 'Tết đầu tiên mở tiệm')]), ('05–08', 'Đơn có chuyện, con người', [(5, 'Món quà gửi người thân ở xa'), (6, 'Đêm cuối năm chạy đơn'), (7, 'Điều tiệm học được trong năm'), (8, 'Người phía sau tiệm')]), ('09–10', 'Khép năm cũ, mở năm mới', [(9, 'Lời cảm ơn gửi khách'), (10, 'Ngày dọn tiệm và mở cửa lại')])]
run(dict(num=81, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=15.5, page_durs=[3.5, 3.5, 3], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (252, 244, 232), 'hookA_fg': (74, 36, 20), 'hookA_tape': (120, 170, 120), 'hookB': (214, 98, 44), 'hookB_fg': (252, 244, 232), 'hookB_hl': (74, 36, 20), 'sub': (120, 170, 120), 'sub_fg': (74, 36, 20), 'label_bg': (74, 36, 20), 'label_fg': (120, 170, 120), 'label_sh': (214, 98, 44), 'title_fg': (74, 36, 20), 'tape': [(120, 170, 120), (214, 98, 44)], 'out': (252, 244, 232), 'out_fg': (74, 36, 20), 'out_hl': (120, 170, 120), 'doodle': (214, 98, 44), 'dots': (74, 36, 20)}, styles=[((252, 244, 232), 'plain'), ((246, 222, 196), 'plain')],
         hook=('KỂ CHUYỆN\nBÁN HÀNG MÙA TẾT', '10 ý tưởng video\ncho tiệm nhỏ trước Tết', '10 ý tưởng', None),
         outro=('Tết này,', 'tiệm kể chuyện gì?', 'kể chuyện gì'), emojis=('shopping-bags', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
