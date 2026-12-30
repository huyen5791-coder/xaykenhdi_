# Video 77 — carousel bài 24 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('box', {'text': (18, 30, 60), 'badge': [(40, 60, 140), (18, 30, 60)], 'badge_fg': (246, 246, 250), 'accent': (40, 60, 140)}, wrap=True)
PAGES = [('NHÓM', '5 nhóm công thức', [(1, 'Nhóm 1 · 4U → Mở đầu bằng lợi ích'), (2, 'Nhóm 2 · FOMO thật → Hạn chót, số lượng có thật'), (3, 'Nhóm 3 · BAB → Kể chuyện trước và sau'), (4, 'Nhóm 4 · PAS → Gọi tên nỗi lo, đưa cách giải'), (5, 'Nhóm 5 · AIDA → Quà, combo, lời mời rõ ràng')]), ('SOÁT BÀI', 'Soát bài với 3 câu hỏi', [(6, 'Có thật không?'), (7, 'Rõ hạn không?'), (8, 'Khách hiểu ngay không?')])]
run(dict(num=77, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=13.0, page_durs=[4.5, 3], rstep=0.12, rowh=(140, 160),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (246, 246, 250), 'hookA_fg': (18, 30, 60), 'hookA_tape': (230, 70, 70), 'hookB': (40, 60, 140), 'hookB_fg': (246, 246, 250), 'hookB_hl': (18, 30, 60), 'sub': (230, 70, 70), 'sub_fg': (18, 30, 60), 'label_bg': (18, 30, 60), 'label_fg': (230, 70, 70), 'label_sh': (40, 60, 140), 'title_fg': (18, 30, 60), 'tape': [(230, 70, 70), (40, 60, 140)], 'out': (246, 246, 250), 'out_fg': (18, 30, 60), 'out_hl': (230, 70, 70), 'doodle': (40, 60, 140), 'dots': (18, 30, 60)}, styles=[((246, 246, 250), 'plain'), ((222, 228, 244), 'plain')],
         hook=('30 CÁCH VIẾT BÀI\nƯU ĐÃI TẾT', 'khách nghe ưng ngay', 'ưng ngay', '5 công thức: 4U, FOMO thật, BAB, PAS, AIDA'),
         outro=('Ưu đãi Tết bán tốt', 'khi khách tin tiệm', 'khách tin'), emojis=('memo', 'check-mark-button'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
