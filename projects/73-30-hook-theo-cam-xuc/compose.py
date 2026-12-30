# Video 73 — carousel bài 20 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('swatch', {'text': (64, 48, 10), 'badge': [(214, 160, 20), (64, 48, 10)], 'badge_fg': (255, 250, 236), 'accent': (214, 160, 20)}, wrap=True)
PAGES = [('NHÓM', '5 nhóm cảm xúc', [(1, 'Nỗi lo → giúp khách tránh điều họ đang sợ'), (2, 'Mong muốn → chỉ đường tới kết quả khách muốn'), (3, 'Tò mò → mở ra điều ít người biết, trả lời ngay'), (4, 'Tự hào → cho khách thấy họ và tiệm đã làm tốt'), (5, 'Tiếc nuối → giúp khách làm lại tốt hơn, không trách')]), ('CÁCH CHỌN', 'Cách chọn hook', [(6, 'Chọn theo cảm xúc khách đang có'), (7, 'Nói đúng điều video giữ lời'), (8, 'Thử 2 hook cho cùng 1 video')])]
run(dict(num=73, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=13.0, page_durs=[4.5, 3], rstep=0.12, rowh=(140, 160),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (255, 250, 236), 'hookA_fg': (64, 48, 10), 'hookA_tape': (90, 140, 200), 'hookB': (214, 160, 20), 'hookB_fg': (255, 250, 236), 'hookB_hl': (64, 48, 10), 'sub': (90, 140, 200), 'sub_fg': (64, 48, 10), 'label_bg': (64, 48, 10), 'label_fg': (90, 140, 200), 'label_sh': (214, 160, 20), 'title_fg': (64, 48, 10), 'tape': [(90, 140, 200), (214, 160, 20)], 'out': (255, 250, 236), 'out_fg': (64, 48, 10), 'out_hl': (90, 140, 200), 'doodle': (214, 160, 20), 'dots': (64, 48, 10)}, styles=[((255, 250, 236), 'plain'), ((250, 236, 190), 'plain')],
         hook=('30 HOOK\nMỞ ĐẦU BẰNG CẢM XÚC', 'dễ lan toả,\náp dụng cho mọi ngành', 'mọi ngành', 'Lưu lại dùng dần'),
         outro=('Chọn 1 cảm xúc,', 'điền vào chỗ trống', 'chỗ trống'), emojis=('thought-balloon', 'pencil'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
