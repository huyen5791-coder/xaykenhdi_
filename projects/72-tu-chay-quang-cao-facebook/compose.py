# Video 72 — carousel bài 19 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('calendar', {'text': (18, 64, 56), 'badge': [(34, 150, 124), (18, 64, 56)], 'badge_fg': (242, 252, 248), 'accent': (34, 150, 124)})
PAGES = [('BƯỚC', '5 bước cơ bản', [(1, 'Chọn mục tiêu'), (2, 'Chọn đối tượng'), (3, 'Vị trí: để hệ thống tự chọn'), (4, 'Ngân sách: bắt đầu nhỏ, thử vài ngày'), (5, 'Đo kết quả')]), ('MẸO', 'Mẹo làm nội dung quảng cáo', [(6, 'Quay bằng điện thoại cũng được'), (7, 'Video dọc, luôn có phụ đề'), (8, '3 giây đầu cho thấy tiệm'), (9, 'Câu chữ ngắn, rõ ràng'), (10, 'Một lời kêu gọi hành động'), (11, 'Thử 3 đến 5 hình hoặc video')])]
run(dict(num=72, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=13.0, page_durs=[3.5, 4], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (242, 252, 248), 'hookA_fg': (18, 64, 56), 'hookA_tape': (255, 160, 140), 'hookB': (34, 150, 124), 'hookB_fg': (242, 252, 248), 'hookB_hl': (18, 64, 56), 'sub': (255, 160, 140), 'sub_fg': (18, 64, 56), 'label_bg': (18, 64, 56), 'label_fg': (255, 160, 140), 'label_sh': (34, 150, 124), 'title_fg': (18, 64, 56), 'tape': [(255, 160, 140), (34, 150, 124)], 'out': (242, 252, 248), 'out_fg': (18, 64, 56), 'out_hl': (255, 160, 140), 'doodle': (34, 150, 124), 'dots': (18, 64, 56)}, styles=[((242, 252, 248), 'plain'), ((208, 240, 230), 'plain')],
         hook=('TỰ CHẠY\nQUẢNG CÁO FACEBOOK', '5 bước cơ bản\ncho tiệm nhỏ', '5 bước', 'mục tiêu · đối tượng · ngân sách'),
         outro=('Chọn mục tiêu, chọn người,', 'đo rồi sửa', 'đo rồi sửa'), emojis=('movie-camera', 'check-mark-button'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
