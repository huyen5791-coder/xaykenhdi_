# Video 75 — carousel bài 22 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('circle', {'text': (36, 56, 20), 'badge': [(110, 160, 40), (36, 56, 20)], 'badge_fg': (248, 252, 236), 'accent': (110, 160, 40)}, wrap=True)
PAGES = [('01–05', '10 việc AI làm được', [(1, 'Dịch tin nhắn và tóm ý chính của khách'), (2, 'Soạn câu trả lời lịch sự bằng tiếng Anh'), (3, 'Viết bảng giá, menu song ngữ'), (4, 'Giải thích giao hàng, đổi trả, thanh toán'), (5, 'Viết caption, mô tả sản phẩm song ngữ')]), ('06–10', '10 việc AI làm được', [(6, 'Mẫu trả lời câu hỏi hay gặp'), (7, 'Hướng dẫn đường đến tiệm bằng tiếng Anh'), (8, 'Tin xác nhận lịch hẹn, đơn hàng'), (9, 'Lời cảm ơn, nhờ khách để lại đánh giá'), (10, 'Dịch, tóm tắt đánh giá của khách')])]
run(dict(num=75, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=13.5, page_durs=[4, 4], rstep=0.12, rowh=(140, 160),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (248, 252, 236), 'hookA_fg': (36, 56, 20), 'hookA_tape': (255, 140, 100), 'hookB': (110, 160, 40), 'hookB_fg': (248, 252, 236), 'hookB_hl': (36, 56, 20), 'sub': (255, 140, 100), 'sub_fg': (36, 56, 20), 'label_bg': (36, 56, 20), 'label_fg': (255, 140, 100), 'label_sh': (110, 160, 40), 'title_fg': (36, 56, 20), 'tape': [(255, 140, 100), (110, 160, 40)], 'out': (248, 252, 236), 'out_fg': (36, 56, 20), 'out_hl': (255, 140, 100), 'doodle': (110, 160, 40), 'dots': (36, 56, 20)}, styles=[((248, 252, 236), 'plain'), ((228, 242, 196), 'plain')],
         hook=('DÙNG AI VỚI\nKHÁCH NƯỚC NGOÀI', '10 việc từ dịch tin nhắn\nđến bảng giá song ngữ', 'song ngữ', 'Kèm 5 câu lệnh mẫu copy dùng ngay'),
         outro=('Trả lời rõ', 'và nhanh', 'nhanh'), emojis=('writing-hand', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
