# Video 65 — carousel bài 12 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('calendar', {'text': (18, 30, 60), 'badge': [(40, 60, 140), (18, 30, 60)], 'badge_fg': (246, 246, 250), 'accent': (40, 60, 140)})
PAGES = [('VÌ SAO', 'Khi đơn chỉ nằm trong tin nhắn', [(1, 'Sót đơn'), (2, 'Giao nhầm'), (3, 'Không rõ tồn kho'), (4, 'Cuối tháng không có số')]), ('BƯỚC 1', 'Bước 1: Gom tin nhắn đơn', [(5, 'Chọn một giờ cố định'), (6, 'Sao chép đoạn chat'), (7, 'Bỏ thông tin không cần'), (8, 'Ghi rõ nguồn đơn')]), ('BƯỚC 2–3', 'Bước 2 và 3: bảng đơn, tồn kho', [(9, 'Nhờ AI dựng bảng đơn'), (10, 'Lưu bảng lâu dài'), (11, 'Đọc lại trước khi chốt'), (12, 'Cập nhật tồn kho mỗi tối'), (13, 'Đếm hàng thật mỗi tuần')])]
run(dict(num=65, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=15.0, page_durs=[3, 3, 3.5], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (246, 246, 250), 'hookA_fg': (18, 30, 60), 'hookA_tape': (230, 70, 70), 'hookB': (40, 60, 140), 'hookB_fg': (246, 246, 250), 'hookB_hl': (18, 30, 60), 'sub': (230, 70, 70), 'sub_fg': (18, 30, 60), 'label_bg': (18, 30, 60), 'label_fg': (230, 70, 70), 'label_sh': (40, 60, 140), 'title_fg': (18, 30, 60), 'tape': [(230, 70, 70), (40, 60, 140)], 'out': (246, 246, 250), 'out_fg': (18, 30, 60), 'out_hl': (230, 70, 70), 'doodle': (40, 60, 140), 'dots': (18, 30, 60)}, styles=[((246, 246, 250), 'plain'), ((222, 228, 244), 'plain')],
         hook=('AI QUẢN LÝ\nĐƠN & TỒN KHO', 'làm mỗi tối', 'mỗi tối', 'Từ tin nhắn đặt hàng thành bảng đơn và bảng tồn kho'),
         outro=('Gom đơn tối nay,', 'nhờ AI lập bảng đầu tiên', 'bảng đầu tiên'), emojis=('writing-hand', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
