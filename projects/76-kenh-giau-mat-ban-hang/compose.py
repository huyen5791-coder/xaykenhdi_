# Video 76 — carousel bài 23 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('note', {'text': (24, 24, 30), 'badge': [(236, 60, 130), (24, 24, 30)], 'badge_fg': (250, 248, 250), 'accent': (236, 60, 130)})
PAGES = [('DẠNG', '7 dạng kênh giấu mặt', [(1, 'Quay cận tay làm sản phẩm'), (2, 'Video chữ trên màn hình'), (3, 'Lồng tiếng kể chuyện'), (4, 'Quay góc tiệm và hậu trường'), (5, 'Trước và sau'), (6, 'Review đập hộp, cận sản phẩm'), (7, 'Quay màn hình hoặc slide hướng dẫn')]), ('ĐỂ KHÁCH TIN', 'Không thấy mặt, làm sao khách vẫn tin?', [(8, 'Giọng thật, lặp lại'), (9, 'Dấu nhận diện quen thuộc'), (10, 'Một góc quay cố định'), (11, 'Nhận xét thật của khách'), (12, 'Thông tin rõ ràng')])]
run(dict(num=76, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=13.0, page_durs=[4, 3.5], rstep=0.12, rowh=(106, 126),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (250, 248, 250), 'hookA_fg': (24, 24, 30), 'hookA_tape': (120, 230, 200), 'hookB': (236, 60, 130), 'hookB_fg': (250, 248, 250), 'hookB_hl': (24, 24, 30), 'sub': (120, 230, 200), 'sub_fg': (24, 24, 30), 'label_bg': (24, 24, 30), 'label_fg': (120, 230, 200), 'label_sh': (236, 60, 130), 'title_fg': (24, 24, 30), 'tape': [(120, 230, 200), (236, 60, 130)], 'out': (250, 248, 250), 'out_fg': (24, 24, 30), 'out_hl': (120, 230, 200), 'doodle': (236, 60, 130), 'dots': (24, 24, 30)}, styles=[((250, 248, 250), 'plain'), ((240, 232, 240), 'plain')],
         hook=('GIẤU MẶT\nVẪN XÂY KÊNH BÁN HÀNG', '7 dạng kênh bán online\ncho người hướng nội', 'hướng nội', None),
         outro=('Không lộ mặt', 'vẫn bán được', 'vẫn bán được'), emojis=('light-bulb', 'pencil'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
