# Video 57 — carousel bài 4 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('stamp', {'text': (74, 36, 20), 'badge': [(214, 98, 44), (74, 36, 20)], 'badge_fg': (252, 244, 232), 'accent': (214, 98, 44)})
PAGES = [('01–04', 'Chuẩn bị trước khi thử', [(1, 'Ghi lại giờ đăng cũ'), (2, 'Xem giờ người theo dõi online'), (3, 'Nghĩ về một ngày của khách'), (4, 'Chọn 3 khung giờ để thử')]), ('05–07', 'Tuần 1: đăng thử 3 khung', [(5, 'Mỗi khung đăng ít nhất 2 bài'), (6, 'Giữ mọi thứ khác giống nhau'), (7, 'Ghi số sau đúng 24 giờ')]), ('08–10', 'Tuần 2: kiểm tra rồi chốt', [(8, 'Thử lại vào ngày khác'), (9, 'So trung bình, đừng so 1 bài'), (10, 'Chốt 1 giờ chính, 1 giờ phụ')])]
run(dict(num=57, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (252, 244, 232), 'hookA_fg': (74, 36, 20), 'hookA_tape': (120, 170, 120), 'hookB': (214, 98, 44), 'hookB_fg': (252, 244, 232), 'hookB_hl': (74, 36, 20), 'sub': (120, 170, 120), 'sub_fg': (74, 36, 20), 'label_bg': (74, 36, 20), 'label_fg': (120, 170, 120), 'label_sh': (214, 98, 44), 'title_fg': (74, 36, 20), 'tape': [(120, 170, 120), (214, 98, 44)], 'out': (252, 244, 232), 'out_fg': (74, 36, 20), 'out_hl': (120, 170, 120), 'doodle': (214, 98, 44), 'dots': (74, 36, 20)}, styles=[((252, 244, 232), 'plain'), ((246, 222, 196), 'plain')],
         hook=('GIỜ ĐĂNG CỦA\nRIÊNG KÊNH BẠN', 'Đăng đúng giờ\nđể view tốt nhất', 'đúng giờ', 'giờ vàng? · số liệu · giờ riêng'),
         outro=('Tìm giờ', 'của khách mình', 'khách mình'), emojis=('memo', 'check-mark-button'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
