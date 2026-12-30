# Video 74 — carousel bài 21 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('lens', {'text': (56, 36, 26), 'badge': [(140, 92, 60), (56, 36, 26)], 'badge_fg': (250, 244, 236), 'accent': (140, 92, 60)})
PAGES = [('01–05', 'Cách 1 đến 5: kể bằng kết quả', [(1, 'Trước và sau của sản phẩm'), (2, 'Trước và sau của cảm xúc'), (3, 'Hành trình nhiều buổi'), (4, 'Khách quay lại'), (5, 'Khách giới thiệu bạn bè')]), ('06–10', 'Cách 6 đến 10: câu hỏi và hậu trường', [(6, 'Câu hỏi khách hỏi nhiều nhất'), (7, 'Nỗi lo trước khi mua'), (8, 'Hiểu lầm thường gặp'), (9, 'Một đơn gấp'), (10, 'Một yêu cầu đặc biệt')]), ('11–15', 'Cách 11 đến 15: cảm ơn và kỷ niệm', [(11, 'Thiệp cảm ơn viết tay'), (12, 'Lời khen chép lại thành chữ'), (13, 'Một câu khách nói làm tiệm nhớ mãi'), (14, 'Lần tiệm làm sai và sửa'), (15, 'Khách đồng hành lâu năm')])]
run(dict(num=74, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (250, 244, 236), 'hookA_fg': (56, 36, 26), 'hookA_tape': (240, 150, 120), 'hookB': (140, 92, 60), 'hookB_fg': (250, 244, 236), 'hookB_hl': (56, 36, 26), 'sub': (240, 150, 120), 'sub_fg': (56, 36, 26), 'label_bg': (56, 36, 26), 'label_fg': (240, 150, 120), 'label_sh': (140, 92, 60), 'title_fg': (56, 36, 26), 'tape': [(240, 150, 120), (140, 92, 60)], 'out': (250, 244, 236), 'out_fg': (56, 36, 26), 'out_hl': (240, 150, 120), 'doodle': (140, 92, 60), 'dots': (56, 36, 26)}, styles=[((250, 244, 236), 'plain'), ((234, 220, 204), 'plain')],
         hook=('KỂ CHUYỆN\nKHÁCH HÀNG', '15 cách kể mà không\nlộ thông tin khách', 'lộ thông tin', 'Content dễ hot nhưng khó làm nếu không cẩn thận!'),
         outro=('Xin phép trước,', 'đăng sau', 'đăng sau'), emojis=('open-book', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
