# Video 69 — carousel bài 16 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('note', {'text': (74, 36, 20), 'badge': [(214, 98, 44), (74, 36, 20)], 'badge_fg': (252, 244, 232), 'accent': (214, 98, 44)})
PAGES = [('SAI LẦM', '5 lỗi xây kênh Tết', [(1, 'Đợi sát Tết mới lên plan'), (2, 'Ngày nào cũng đăng bài chốt đơn'), (3, 'Quên lịch nghỉ của bên giao hàng'), (4, 'Bỏ trống kênh những ngày Tết'), (5, 'Đăng đủ bài nhưng không có mục tiêu')]), ('CÁCH SỬA', 'Cách sửa', [(6, 'Chốt plan từ giữa tháng Chạp'), (7, 'Xen kẽ bài chia sẻ với bài bán'), (8, 'Báo rõ ngày chốt đơn cuối'), (9, 'Soạn sẵn bài cho những ngày nghỉ'), (10, 'Mỗi tuần 1 mục tiêu, ghi lại số đơn')])]
run(dict(num=69, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=12.5, page_durs=[3.5, 3.5], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (252, 244, 232), 'hookA_fg': (74, 36, 20), 'hookA_tape': (120, 170, 120), 'hookB': (214, 98, 44), 'hookB_fg': (252, 244, 232), 'hookB_hl': (74, 36, 20), 'sub': (120, 170, 120), 'sub_fg': (74, 36, 20), 'label_bg': (74, 36, 20), 'label_fg': (120, 170, 120), 'label_sh': (214, 98, 44), 'title_fg': (74, 36, 20), 'tape': [(120, 170, 120), (214, 98, 44)], 'out': (252, 244, 232), 'out_fg': (74, 36, 20), 'out_hl': (120, 170, 120), 'doodle': (214, 98, 44), 'dots': (74, 36, 20)}, styles=[((252, 244, 232), 'plain'), ((246, 222, 196), 'plain')],
         hook=('5 SAI LẦM\nKẾ HOẠCH CONTENT TẾT', 'Soát lại trước khi\nvào tuần cao điểm', 'tuần cao điểm', None),
         outro=('Tối nay mở plan ra,', 'sửa trước lỗi số 1', 'lỗi số 1'), emojis=('speech-balloon', 'megaphone'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
