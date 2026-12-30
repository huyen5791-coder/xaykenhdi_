# Video 62 — carousel bài 9 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('note', {'text': (56, 36, 26), 'badge': [(140, 92, 60), (56, 36, 26)], 'badge_fg': (250, 244, 236), 'accent': (140, 92, 60)})
PAGES = [('01–05', 'Hook sai 1 đến 5', [(1, 'Chào hỏi dài dòng'), (2, 'Giới thiệu tên tiệm trước'), (3, 'Câu hỏi chung chung'), (4, 'Khoe giá ngay câu đầu'), (5, 'Mở đầu bằng "hôm nay"')]), ('06–10', 'Hook sai 6 đến 10', [(6, 'Quá nhiều chữ trên màn hình'), (7, 'Hứa quá đà'), (8, 'Không nói rõ cho ai'), (9, 'Kể từ đầu câu chuyện'), (10, 'Hook không khớp video')]), ('11–15', 'Hook sai 11 đến 15', [(11, 'Dùng từ chuyên môn'), (12, 'Mở đầu bằng lời xin lỗi'), (13, 'Câu cấm mơ hồ'), (14, 'Giây đầu không có hình'), (15, 'Giống hệt quảng cáo')]), ('16–20', 'Hook sai 16 đến 20', [(16, 'Chê tiệm khác'), (17, 'Câu hỏi có hoặc không'), (18, 'Nói chung chung "nhiều cách"'), (19, 'Nói chậm, ngập ngừng'), (20, 'Thiếu cảm xúc')])]
run(dict(num=62, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=17.5, page_durs=[3.0, 3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (250, 244, 236), 'hookA_fg': (56, 36, 26), 'hookA_tape': (240, 150, 120), 'hookB': (140, 92, 60), 'hookB_fg': (250, 244, 236), 'hookB_hl': (56, 36, 26), 'sub': (240, 150, 120), 'sub_fg': (56, 36, 26), 'label_bg': (56, 36, 26), 'label_fg': (240, 150, 120), 'label_sh': (140, 92, 60), 'title_fg': (56, 36, 26), 'tape': [(240, 150, 120), (140, 92, 60)], 'out': (250, 244, 236), 'out_fg': (56, 36, 26), 'out_hl': (240, 150, 120), 'doodle': (140, 92, 60), 'dots': (56, 36, 26)}, styles=[((250, 244, 236), 'plain'), ((234, 220, 204), 'plain')],
         hook=('20 KIỂU HOOK\nLÀM VIEW LẸT ĐẸT', 'và cách sửa', 'cách sửa', 'Sửa từng câu để từ 0 thành 1000 views'),
         outro=('Lưu lại 20 câu này', 'để sửa hook trước mỗi video', 'sửa hook'), emojis=('movie-camera', 'check-mark-button'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
