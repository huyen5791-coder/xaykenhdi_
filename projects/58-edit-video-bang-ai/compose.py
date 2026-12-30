# Video 58 — carousel bài 5 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('calendar', {'text': (52, 30, 78), 'badge': [(128, 82, 190), (52, 30, 78)], 'badge_fg': (248, 244, 252), 'accent': (128, 82, 190)})
PAGES = [('01–04', 'Đọc và chọn đoạn hay', [(1, 'Gỡ băng thành chữ'), (2, 'Tìm đoạn đáng cắt'), (3, 'Xếp thứ tự cảnh'), (4, 'Gợi ý câu mở đầu')]), ('05–09', 'Cắt, phụ đề, âm thanh', [(5, 'Cắt khoảng lặng'), (6, 'Phụ đề tự động'), (7, 'Đổi khung ngang sang dọc'), (8, 'Lọc tiếng ồn'), (9, 'Gợi ý nhạc nền')]), ('10–12', 'Màu, nền và ảnh bìa', [(10, 'Chỉnh màu đồng bộ'), (11, 'Tách nền người, sản phẩm'), (12, 'Làm ảnh bìa')]), ('13–15', 'Lồng tiếng, dịch, caption', [(13, 'Lồng tiếng bằng AI'), (14, 'Dịch phụ đề'), (15, 'Viết caption và hashtag')])]
run(dict(num=58, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=17.5, page_durs=[3.0, 3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (248, 244, 252), 'hookA_fg': (52, 30, 78), 'hookA_tape': (255, 206, 110), 'hookB': (128, 82, 190), 'hookB_fg': (248, 244, 252), 'hookB_hl': (52, 30, 78), 'sub': (255, 206, 110), 'sub_fg': (52, 30, 78), 'label_bg': (52, 30, 78), 'label_fg': (255, 206, 110), 'label_sh': (128, 82, 190), 'title_fg': (52, 30, 78), 'tape': [(255, 206, 110), (128, 82, 190)], 'out': (248, 244, 252), 'out_fg': (52, 30, 78), 'out_hl': (255, 206, 110), 'doodle': (128, 82, 190), 'dots': (52, 30, 78)}, styles=[((248, 244, 252), 'plain'), ((228, 218, 246), 'plain')],
         hook=('EDIT VIDEO\nBẰNG AI', '15 việc AI làm thay', '15 việc', 'khi dựng video cho shop nhỏ'),
         outro=('15 việc,', '4 chặng', '4 chặng'), emojis=('spiral-calendar', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
