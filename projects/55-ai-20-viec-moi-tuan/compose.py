# Video 55 — carousel bài 1 → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make('note', {'text': (92, 30, 52), 'badge': [(226, 92, 130), (92, 30, 52)], 'badge_fg': (255, 244, 246), 'accent': (226, 92, 130)})
PAGES = [('KHÂU 1', 'Ý tưởng và lịch', [(1, '30 ý tưởng cho cả tháng'), (2, 'Lịch đăng 4 tuần'), (3, 'Gom câu hỏi của khách thành chủ đề'), (4, 'Đọc bình luận kênh cùng ngành')]), ('KHÂU 2', 'Viết chữ', [(5, 'Kịch bản video theo khung'), (6, 'Caption 3 bản'), (7, '5 câu mở đầu để chọn'), (8, 'Sửa lại theo giọng của bạn')]), ('KHÂU 3', 'Hình và video', [(9, 'Phụ đề tự động'), (10, 'Cắt khoảng lặng và câu vấp'), (11, 'Chữ ảnh bìa và bố cục slide')]), ('KHÂU 4', 'Tin nhắn khách', [(12, 'Mẫu trả lời câu hỏi thường gặp'), (13, 'Tin nhắn chăm khách sau khi mua'), (14, 'Dịch tin nhắn khách nước ngoài')]), ('KHÂU 5', 'Bán hàng, vận hành', [(15, 'Bảng theo dõi đơn'), (16, 'Mô tả sản phẩm và bảng giá'), (17, 'Sổ tay cho nhân viên mới')]), ('KHÂU 6', 'Số liệu và tuần sau', [(18, 'Tóm số liệu tuần'), (19, 'Tìm dạng bài nên làm tiếp'), (20, 'Lên ý cho tuần sau')])]
run(dict(num=55, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur=23.5, page_durs=[3.0, 3.0, 3.0, 3.0, 3.0, 3.0], rstep=0.12, rowh=(112, 134),
         page_low=True, hook_y=[1450, 1790, 2010], big_size=140,
         theme={'hookA': (255, 244, 246), 'hookA_fg': (92, 30, 52), 'hookA_tape': (255, 214, 102), 'hookB': (226, 92, 130), 'hookB_fg': (255, 244, 246), 'hookB_hl': (92, 30, 52), 'sub': (255, 214, 102), 'sub_fg': (92, 30, 52), 'label_bg': (92, 30, 52), 'label_fg': (255, 214, 102), 'label_sh': (226, 92, 130), 'title_fg': (92, 30, 52), 'tape': [(255, 214, 102), (226, 92, 130)], 'out': (255, 244, 246), 'out_fg': (92, 30, 52), 'out_hl': (255, 214, 102), 'doodle': (226, 92, 130), 'dots': (92, 30, 52)}, styles=[((255, 244, 246), 'plain'), ((252, 220, 228), 'plain')],
         hook=('AI: QUY TRÌNH\nTỰ ĐỘNG CHO SHOP', '20 việc giao mỗi tuần', '20 việc', None),
         outro=('Lưu lại,', 'làm dần', 'làm dần'), emojis=('writing-hand', 'bookmark'),
         pages=PAGES, prepare=prepare, draw_row=draw_row))
