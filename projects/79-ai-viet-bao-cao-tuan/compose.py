# Video 79 — carousel bài 26 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('calendar', {'text': (92, 30, 52), 'badge': [(226, 92, 130), (92, 30, 52)], 'badge_fg': (255, 244, 246), 'accent': (226, 92, 130)}, wrap=True)
PAGES = [('CÂU LỆNH', '5 câu lệnh mẫu', [(1, 'Tóm doanh thu và số đơn trong tuần'), (2, 'Món bán chạy và món đứng yên'), (3, 'Câu khách hỏi nhiều nhất thành ý tưởng bài'), (4, 'Việc còn dở cần làm tiếp'), (5, 'Danh sách việc tuần sau theo ưu tiên')]), ('3 BƯỚC', 'Mỗi cuối tuần chỉ cần 3 bước', [(6, 'Dán ghi chú bán hàng, đã xoá thông tin khách'), (7, 'Dùng lần lượt 5 câu lệnh mẫu'), (8, 'Nhận báo cáo tuần và việc tuần sau')])]
run(dict(num=79, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=12.5, page_durs=[4, 3], rstep=0.12, rowh=(140, 160),
         page_low=True, hook_y=[1420, 1800, 2130], big_size=140,
         theme={'hookA': (255, 244, 246), 'hookA_fg': (92, 30, 52), 'hookA_tape': (255, 214, 102), 'hookB': (226, 92, 130), 'hookB_fg': (255, 244, 246), 'hookB_hl': (92, 30, 52), 'sub': (255, 214, 102), 'sub_fg': (92, 30, 52), 'label_bg': (92, 30, 52), 'label_fg': (255, 214, 102), 'label_sh': (226, 92, 130), 'title_fg': (92, 30, 52), 'tape': [(255, 214, 102), (226, 92, 130)], 'out': (255, 244, 246), 'out_fg': (92, 30, 52), 'out_hl': (255, 214, 102), 'doodle': (226, 92, 130), 'dots': (92, 30, 52)}, styles=[((255, 244, 246), 'plain'), ((252, 220, 228), 'plain')],
         hook=('ĐỂ AI VIẾT\nBÁO CÁO TUẦN', '5 câu lệnh mẫu\ncho chủ sốp', '5 câu lệnh', 'Doanh thu · Đơn hàng · Tuần sau'),
         outro=('Mỗi cuối tuần', 'chỉ cần 3 bước', '3 bước'), emojis=('speech-balloon', 'megaphone'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
