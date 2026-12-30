# Video 61 — carousel bài 8 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('circle', {'text': (64, 48, 10), 'badge': [(214, 160, 20), (64, 48, 10)], 'badge_fg': (255, 250, 236), 'accent': (214, 160, 20)})
PAGES = [('MẪU 1–3', 'Câu lệnh mẫu 1 đến 3', [(1, 'Khách hỏi giá dịch vụ Tết'), (2, 'Khách hỏi tiệm còn lịch không'), (3, 'Khách hỏi lịch nghỉ Tết')]), ('MẪU 4–6', 'Câu lệnh mẫu 4 đến 6', [(4, 'Khách xin giảm giá'), (5, 'Khách phàn nàn đơn chậm'), (6, 'Chúc Tết khách quen')])]
run(dict(num=61, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=12.5, page_durs=[3.5, 3.5], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (255, 250, 236), 'hookA_fg': (64, 48, 10), 'hookA_tape': (90, 140, 200), 'hookB': (214, 160, 20), 'hookB_fg': (255, 250, 236), 'hookB_hl': (64, 48, 10), 'sub': (90, 140, 200), 'sub_fg': (64, 48, 10), 'label_bg': (64, 48, 10), 'label_fg': (90, 140, 200), 'label_sh': (214, 160, 20), 'title_fg': (64, 48, 10), 'tape': [(90, 140, 200), (214, 160, 20)], 'out': (255, 250, 236), 'out_fg': (64, 48, 10), 'out_hl': (90, 140, 200), 'doodle': (214, 160, 20), 'dots': (64, 48, 10)}, styles=[((255, 250, 236), 'plain'), ((250, 236, 190), 'plain')],
         hook=('AI TRẢ LỜI\nTIN NHẮN MÙA TẾT', '6 câu lệnh mẫu', '6 câu lệnh', 'soạn tin trả lời khách nhanh hơn'),
         outro=('Đọc lại', 'trước khi gửi khách', 'trước khi gửi'), emojis=('shopping-bags', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
