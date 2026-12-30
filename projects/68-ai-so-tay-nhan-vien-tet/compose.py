# Video 68 — carousel bài 15 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('circle', {'text': (20, 48, 74), 'badge': [(38, 110, 170), (20, 48, 74)], 'badge_fg': (246, 242, 230), 'accent': (38, 110, 170)})
PAGES = [('5 BƯỚC', 'Quy trình 5 bước', [(1, 'Ghi nhanh việc hằng ngày'), (2, 'Bảng giá, quy định dễ hiểu'), (3, '10 câu khách hỏi nhiều nhất'), (4, 'Quy trình xử lý tình huống'), (5, 'Checklist ngày đầu + kiểm tra nhanh')]), ('01–05', '10 thứ cần có trong sổ tay', [(1, 'Giờ làm, ca làm, người phụ trách'), (2, 'Việc lúc mở cửa, giữa ca, đóng cửa'), (3, 'Bảng giá, combo, quà Tết'), (4, 'Đổi trả, hoàn tiền, phí giao'), (5, '10 câu khách hỏi + câu trả lời mẫu')]), ('06–10', '10 thứ cần có trong sổ tay', [(6, 'Nhận đơn, ghi đơn, xác nhận'), (7, 'Xử lý phàn nàn, giao trễ, hết hàng'), (8, 'Nội quy: trang phục, điện thoại, giờ nghỉ'), (9, 'Số điện thoại khi có sự cố'), (10, 'Checklist ngày đầu + bài kiểm tra 5 câu')])]
run(dict(num=68, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=16.0, page_durs=[3.5, 3.5, 3.5], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (246, 242, 230), 'hookA_fg': (20, 48, 74), 'hookA_tape': (255, 190, 90), 'hookB': (38, 110, 170), 'hookB_fg': (246, 242, 230), 'hookB_hl': (20, 48, 74), 'sub': (255, 190, 90), 'sub_fg': (20, 48, 74), 'label_bg': (20, 48, 74), 'label_fg': (255, 190, 90), 'label_sh': (38, 110, 170), 'title_fg': (20, 48, 74), 'tape': [(255, 190, 90), (38, 110, 170)], 'out': (246, 242, 230), 'out_fg': (20, 48, 74), 'out_hl': (255, 190, 90), 'doodle': (38, 110, 170), 'dots': (20, 48, 74)}, styles=[((246, 242, 230), 'plain'), ((214, 232, 242), 'plain')],
         hook=('DÙNG AI LÀM\nSỔ TAY NHÂN VIÊN TẾT', 'quy trình 5 bước\n+ 10 thứ cần có', '5 bước', 'Tránh mất khách dịp cao điểm'),
         outro=('Một buổi tối, một cuốn sổ tay,', 'mùa Tết nhẹ đầu hơn', 'nhẹ đầu hơn'), emojis=('spiral-calendar', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
