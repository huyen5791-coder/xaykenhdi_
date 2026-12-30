# Video 64 — carousel bài 11 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('stamp', {'text': (24, 24, 30), 'badge': [(236, 60, 130), (24, 24, 30)], 'badge_fg': (250, 248, 250), 'accent': (236, 60, 130)}, wrap=True)
PAGES = [('3 HỒI', 'Khung kể chuyện 3 hồi', [(1, 'Hồi 1 → Mở đầu: ai là nhân vật, gặp chuyện gì'), (2, 'Hồi 2 → Thử thách: đã thử gì, vướng ở đâu'), (3, 'Hồi 3 → Kết: thay đổi, bài học, lời mời')]), ('LỖI', 'Lỗi hay gặp', [(4, 'Mở đầu quá dài'), (5, 'Hồi 2 không có khó khăn'), (6, 'Kết thiếu lời mời'), (7, 'Bịa chuyện'), (8, 'Thời lượng: hồi 1 ~5s · hồi 2 ~30s · hồi 3 ~10s')])]
run(dict(num=64, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=13.0, page_durs=[4, 3.5], rstep=0.12, rowh=(140, 160),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (250, 248, 250), 'hookA_fg': (24, 24, 30), 'hookA_tape': (120, 230, 200), 'hookB': (236, 60, 130), 'hookB_fg': (250, 248, 250), 'hookB_hl': (24, 24, 30), 'sub': (120, 230, 200), 'sub_fg': (24, 24, 30), 'label_bg': (24, 24, 30), 'label_fg': (120, 230, 200), 'label_sh': (236, 60, 130), 'title_fg': (24, 24, 30), 'tape': [(120, 230, 200), (236, 60, 130)], 'out': (250, 248, 250), 'out_fg': (24, 24, 30), 'out_hl': (120, 230, 200), 'doodle': (236, 60, 130), 'dots': (24, 24, 30)}, styles=[((250, 248, 250), 'plain'), ((240, 232, 240), 'plain')],
         hook=('KHUNG KỂ CHUYỆN\nCÔNG THỨC 3 HỒI', 'Áp dụng cho mọi ngành,\ndễ lan toả', 'mọi ngành', 'Dùng cho video và bài đăng bán hàng'),
         outro=('Viết 3 câu,', 'mỗi câu là một hồi', 'một hồi'), emojis=('open-book', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
