# Video 67 — carousel bài 14 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('lens', {'text': (92, 30, 52), 'badge': [(226, 92, 130), (92, 30, 52)], 'badge_fg': (255, 244, 246), 'accent': (226, 92, 130)})
PAGES = [('DẠNG', '7 dạng kênh', [(1, 'Nhật ký mẹ bỉm bán hàng'), (2, 'Review đồ dùng cho bé'), (3, 'Kênh giấu mặt, chỉ quay tay'), (4, 'Mẹo nuôi con, lồng sản phẩm'), (5, 'Livestream ngắn giờ con ngủ'), (6, 'Chuyên gia nhỏ từ nghề cũ'), (7, 'Hành trình từ con số 0')]), ('CHỌN', 'Chọn nhanh theo hoàn cảnh', [(8, 'Ngại lên hình → dạng 3'), (9, 'Ít thời gian nhất → dạng 1 hoặc dạng 3'), (10, 'Thích nói chuyện → dạng 5'), (11, 'Có nghề chuyên môn → dạng 6'), (12, 'Mới bắt đầu bán → dạng 7')])]
run(dict(num=67, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=13.0, page_durs=[4, 3.5], rstep=0.12, rowh=(106, 126),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (255, 244, 246), 'hookA_fg': (92, 30, 52), 'hookA_tape': (255, 214, 102), 'hookB': (226, 92, 130), 'hookB_fg': (255, 244, 246), 'hookB_hl': (92, 30, 52), 'sub': (255, 214, 102), 'sub_fg': (92, 30, 52), 'label_bg': (92, 30, 52), 'label_fg': (255, 214, 102), 'label_sh': (226, 92, 130), 'title_fg': (92, 30, 52), 'tape': [(255, 214, 102), (226, 92, 130)], 'out': (255, 244, 246), 'out_fg': (92, 30, 52), 'out_hl': (255, 214, 102), 'doodle': (226, 92, 130), 'dots': (92, 30, 52)}, styles=[((255, 244, 246), 'plain'), ((252, 220, 228), 'plain')],
         hook=('7 DẠNG KÊNH\nCHO MẸ BẬN RỘN', 'xây kênh bán hàng\nmà không cần rảnh cả ngày', 'không cần rảnh', 'Mẹ bận cỡ nào cũng có 1 dạng kênh vừa sức'),
         outro=('Mẹ bận cỡ nào cũng có', '1 dạng kênh vừa sức', 'vừa sức'), emojis=('memo', 'check-mark-button'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
