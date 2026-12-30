# Video 70 — carousel bài 17 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('box', {'text': (52, 30, 78), 'badge': [(128, 82, 190), (52, 30, 78)], 'badge_fg': (248, 244, 252), 'accent': (128, 82, 190)})
PAGES = [('TUẦN 1', 'Tuần 1 · Hâm nóng', [(1, 'Thứ 2 → Khoe mẫu, menu, gói Tết'), (2, 'Thứ 3 → Video hậu trường'), (3, 'Thứ 4 → Bài mẹo chọn quà, chọn món'), (4, 'Thứ 5 → Bảng giá Tết, cách đặt'), (5, 'Thứ 6 → Mở đặt trước')]), ('TUẦN 2', 'Tuần 2 · Cao điểm', [(6, 'Thứ 2 → Nhận xét của khách cũ'), (7, 'Thứ 3 → So sánh 2 đến 3 gói'), (8, 'Thứ 4 → Trả lời 5 câu hỏi nhiều nhất'), (9, 'Thứ 5 → Số lịch, số đơn còn nhận'), (10, 'Thứ 6 → Video làm cho khách, đóng đơn')]), ('TUẦN 3', 'Tuần 3 · Sát Tết', [(11, 'Thứ 2 → Ngày chốt đơn, ngày giao cuối'), (12, 'Thứ 3 → Lựa chọn cho người mua gấp'), (13, 'Thứ 4 → Lịch nghỉ Tết, ngày mở lại'), (14, 'Thứ 5 → Cảm ơn khách một năm qua'), (15, 'Thứ 6 → Chúc Tết, hẹn gặp sau Tết')])]
run(dict(num=70, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=14.5, page_durs=[3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (248, 244, 252), 'hookA_fg': (52, 30, 78), 'hookA_tape': (255, 206, 110), 'hookB': (128, 82, 190), 'hookB_fg': (248, 244, 252), 'hookB_hl': (52, 30, 78), 'sub': (255, 206, 110), 'sub_fg': (52, 30, 78), 'label_bg': (52, 30, 78), 'label_fg': (255, 206, 110), 'label_sh': (128, 82, 190), 'title_fg': (52, 30, 78), 'tape': [(255, 206, 110), (128, 82, 190)], 'out': (248, 244, 252), 'out_fg': (52, 30, 78), 'out_hl': (255, 206, 110), 'doodle': (128, 82, 190), 'dots': (52, 30, 78)}, styles=[((248, 244, 252), 'plain'), ((228, 218, 246), 'plain')],
         hook=('LỊCH ĐĂNG BÀI\n3 TUẦN TRƯỚC TẾT', 'Tuần nào đăng gì?', 'đăng gì', 'cao điểm · sát Tết'),
         outro=('3 tuần,', '3 việc', '3 việc'), emojis=('magnifying-glass-tilted-left', 'light-bulb'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
