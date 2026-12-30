# Video 66 — carousel bài 13 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('swatch', {'text': (80, 40, 30), 'badge': [(240, 120, 90), (80, 40, 30)], 'badge_fg': (255, 246, 240), 'accent': (240, 120, 90)})
PAGES = [('01–05', 'Về bạn', [(1, 'Vì sao bạn mở tiệm'), (2, 'Bạn giỏi nhất ở việc gì'), (3, 'Một ngày làm việc của bạn'), (4, 'Lần bạn làm sai và đã sửa'), (5, 'Bạn dùng sản phẩm của mình ra sao')]), ('06–10', 'Về sản phẩm', [(6, 'Bạn chọn nguồn hàng thế nào'), (7, 'Món nào hợp với ai'), (8, 'Cách dùng và cách bảo quản'), (9, 'Món bán chạy và vì sao'), (10, 'Điều tiệm không bán')]), ('11–15', 'Về cách tiệm làm việc', [(11, 'Một đơn được chuẩn bị ra sao'), (12, 'Giao hàng mất bao lâu'), (13, 'Đổi trả thế nào'), (14, 'Ai trả lời tin nhắn'), (15, 'Hậu trường lúc đông khách')]), ('16–20', 'Vì sao chọn tiệm bạn', [(16, 'Vì sao giá như vậy'), (17, 'Khách cũ nói gì về tiệm'), (18, 'Tiệm khác ở điểm nào'), (19, 'Bạn hứa gì với khách'), (20, 'Tiệm sắp có gì mới')])]
run(dict(num=66, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=17.5, page_durs=[3.0, 3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (255, 246, 240), 'hookA_fg': (80, 40, 30), 'hookA_tape': (100, 160, 170), 'hookB': (240, 120, 90), 'hookB_fg': (255, 246, 240), 'hookB_hl': (80, 40, 30), 'sub': (100, 160, 170), 'sub_fg': (80, 40, 30), 'label_bg': (80, 40, 30), 'label_fg': (100, 160, 170), 'label_sh': (240, 120, 90), 'title_fg': (80, 40, 30), 'tape': [(100, 160, 170), (240, 120, 90)], 'out': (255, 246, 240), 'out_fg': (80, 40, 30), 'out_hl': (100, 160, 170), 'doodle': (240, 120, 90), 'dots': (80, 40, 30)}, styles=[((255, 246, 240), 'plain'), ((255, 226, 210), 'plain')],
         hook=('THƯƠNG HIỆU CÁ NHÂN\nCHO CHỦ TIỆM NHỎ', '20 điều khách\nmuốn biết về bạn', 'muốn biết', 'Có nên làm không? Có, nếu bạn đang bán hàng!'),
         outro=('Tối nay viết thử', '5 điều đầu tiên về bạn', '5 điều'), emojis=('light-bulb', 'pencil'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
