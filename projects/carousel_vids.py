# Chuyển carousel Canva "Xây Kênh Đi · Bài N" thành video (chủ kênh duyệt mẫu #54 ngày 30/12).
# Chữ trên video và caption lấy y hệt carousel (đọc từ Canva 30/12). Không hashtag, CTA PLAN.
# Chạy: python3 projects/carousel_vids.py [số video ...]  -> tạo noi-dung.md + compose.py
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CTA = 'Comment PLAN để nhận bộ hướng dẫn xây kênh cực chi tiết.'
def G(title, s): return (title, [x.strip() for x in s.strip().split('\n') if x.strip()])
def split(g, k):  # chia 1 nhóm dài thành nhiều trang cùng tiêu đề
    t, it = g; return [(t, it[i:i + k]) for i in range(0, len(it), k)]
V = []

V.append(dict(bai=1, canva='DAHfGR4U0Pg', slug='ai-20-viec-moi-tuan',
 hook=('AI: QUY TRÌNH\nTỰ ĐỘNG CHO SHOP', '20 việc giao mỗi tuần', '20 việc', None),
 groups=[G('Ý tưởng và lịch', '''30 ý tưởng cho cả tháng
Lịch đăng 4 tuần
Gom câu hỏi của khách thành chủ đề
Đọc bình luận kênh cùng ngành'''),
 G('Viết chữ', '''Kịch bản video theo khung
Caption 3 bản
5 câu mở đầu để chọn
Sửa lại theo giọng của bạn'''),
 G('Hình và video', '''Phụ đề tự động
Cắt khoảng lặng và câu vấp
Chữ ảnh bìa và bố cục slide'''),
 G('Tin nhắn khách', '''Mẫu trả lời câu hỏi thường gặp
Tin nhắn chăm khách sau khi mua
Dịch tin nhắn khách nước ngoài'''),
 G('Bán hàng, vận hành', '''Bảng theo dõi đơn
Mô tả sản phẩm và bảng giá
Sổ tay cho nhân viên mới'''),
 G('Số liệu và tuần sau', '''Tóm số liệu tuần
Tìm dạng bài nên làm tiếp
Lên ý cho tuần sau''')],
 labels=['KHÂU 1', 'KHÂU 2', 'KHÂU 3', 'KHÂU 4', 'KHÂU 5', 'KHÂU 6'],
 outro=('Lưu lại,', 'làm dần', 'làm dần'),
 intro='AI: quy trình tự động cho shop, 20 việc giao mỗi tuần, chia 6 khâu:',
 tips=['QUY TẮC VÀNG: Nói rõ ngành, khách, giọng văn. Càng rõ, bản nháp càng dùng được ngay.',
       'LỖI HAY GẶP: Đăng nguyên bản AI viết. Đọc lên không giống bạn, người xem nhận ra ngay.',
       'MẸO: Quay 1 buổi, rồi nhờ AI gợi ý cách cắt thành 3 đến 4 video ngắn cho cả tuần.',
       'QUY TẮC VÀNG: Giá, giờ mở cửa, chính sách đổi trả: bạn tự điền số thật. AI chỉ viết câu cho mượt.',
       'LỖI HAY GẶP: Dán cả số điện thoại, địa chỉ khách vào AI. Xoá thông tin cá nhân trước khi dán.',
       'BÀI TẬP: Chủ nhật dành 20 phút: chép số liệu, hỏi AI 3 câu trên, chốt 5 ý cho tuần sau.'],
 close='Lưu lại, làm dần. 20 việc, 6 khâu. Mỗi tuần giao AI 1 khâu trước, quen rồi thêm khâu sau.'))

V.append(dict(bai=3, canva='DAHfG1Yv4V4', slug='ke-hoach-content-1-thang',
 hook=('KẾ HOẠCH CONTENT\n1 THÁNG', 'tiệm chỉ có 1 người', '1 người', '4 tuần, 4 buổi quay'),
 groups=[G('4 bước', '''Chọn 3 trụ cột
Viết 12 ý một lần
Quay gộp 1 buổi
Đăng đều, ghi số'''),
 G('Lịch 4 tuần · ví dụ tiệm nails', '''Tuần 1 → Khoe sản phẩm
Tuần 2 → Khách hỏi
Tuần 3 → Hậu trường
Tuần 4 → Trộn 3 nhóm''')],
 labels=['BƯỚC', 'VÍ DỤ'], pd=[3.5, 3.5],
 outro=('Tháng tới', 'làm thử', 'làm thử'),
 intro='Kế hoạch content 1 tháng cho tiệm chỉ có 1 người: 4 tuần, 4 buổi quay.',
 summary=['1. Chọn 3 trụ cột nội dung.', '2. Viết 12 ý trong 1 buổi.', '3. Quay gộp mỗi tuần 1 buổi.', '4. Đăng đều và ghi lại số liệu.'],
 tips=['LỜI KHUYÊN: Chỉ 3 nhóm thôi. Nhiều hơn là các bạn rối ngay tuần đầu.',
       'MẸO: Lấy ý từ câu khách hỏi trong tin nhắn tuần trước, không lo hết ý.',
       'QUY TẮC VÀNG: Buổi quay là lịch hẹn với chính mình. Đừng dời vì việc vặt.',
       'BÀI TẬP: Cuối tháng khoanh 3 video tốt nhất. Tháng sau làm thêm 3 video giống vậy.',
       'Ví dụ tiệm nails: thứ Ba quay 3 video (khoảng 60 phút), đăng thứ Tư, thứ Sáu, Chủ nhật. Tuần 1 khoe sản phẩm, tuần 2 khách hỏi, tuần 3 hậu trường, tuần 4 trộn 3 nhóm.'],
 close='Lưu bài này lại, đầu tháng mở ra làm theo từng bước.'))

V.append(dict(bai=4, canva='DAHfG0hssss', slug='gio-dang-rieng-kenh-ban',
 hook=('GIỜ ĐĂNG CỦA\nRIÊNG KÊNH BẠN', 'Đăng đúng giờ\nđể view tốt nhất', 'đúng giờ', 'giờ vàng? · số liệu · giờ riêng'),
 groups=[G('Chuẩn bị trước khi thử', '''Ghi lại giờ đăng cũ
Xem giờ người theo dõi online
Nghĩ về một ngày của khách
Chọn 3 khung giờ để thử'''),
 G('Tuần 1: đăng thử 3 khung', '''Mỗi khung đăng ít nhất 2 bài
Giữ mọi thứ khác giống nhau
Ghi số sau đúng 24 giờ'''),
 G('Tuần 2: kiểm tra rồi chốt', '''Thử lại vào ngày khác
So trung bình, đừng so 1 bài
Chốt 1 giờ chính, 1 giờ phụ''')],
 outro=('Tìm giờ', 'của khách mình', 'khách mình'),
 intro='Giờ đăng của riêng kênh bạn. Giờ đăng tốt nhất là giờ khách của bạn đang cầm điện thoại và có thời gian xem hết video. 10 bước sau giúp bạn tìm ra giờ đó trong 2 tuần.',
 summary=['Tuần 0: ghi giờ cũ, xem giờ người theo dõi online, chọn 3 khung.', 'Tuần 1: mỗi khung 2 bài, giữ mọi thứ giống nhau, ghi số sau 24 giờ.', 'Tuần 2: thử lại vào ngày khác, so trung bình, chốt giờ chính và giờ phụ.'],
 tips=['Ghi nhớ: giờ vàng chung chỉ là điểm bắt đầu. Giờ rảnh của khách mình mới là điểm chốt.',
       'Mẹo: kênh mới chưa có số liệu thì cứ bắt đầu với 3 khung ví dụ trên. Tuần 1 sẽ cho bạn số thật.',
       'Mẹo: đặt báo thức nhắc ghi số mỗi ngày. Ghi trễ một hôm là số của bài đó không còn so được với các bài khác.'],
 close='Lưu bài này lại. Tối nay chỉ cần ghi 10 bài cũ vào bảng là xong bước 1.'))

V.append(dict(bai=5, canva='DAHfHBRR9yQ', slug='edit-video-bang-ai',
 hook=('EDIT VIDEO\nBẰNG AI', '15 việc AI làm thay', '15 việc', 'khi dựng video cho shop nhỏ'),
 groups=[G('Đọc và chọn đoạn hay', '''Gỡ băng thành chữ
Tìm đoạn đáng cắt
Xếp thứ tự cảnh
Gợi ý câu mở đầu'''),
 G('Cắt, phụ đề, âm thanh', '''Cắt khoảng lặng
Phụ đề tự động
Đổi khung ngang sang dọc
Lọc tiếng ồn
Gợi ý nhạc nền'''),
 G('Màu, nền và ảnh bìa', '''Chỉnh màu đồng bộ
Tách nền người, sản phẩm
Làm ảnh bìa'''),
 G('Lồng tiếng, dịch, caption', '''Lồng tiếng bằng AI
Dịch phụ đề
Viết caption và hashtag''')],
 outro=('15 việc,', '4 chặng', '4 chặng'),
 intro='Edit video bằng AI: 15 việc AI làm thay khi dựng video cho shop nhỏ, chia 4 chặng:',
 summary=['Quy trình mẫu, ví dụ: shop quay 1 đoạn nói 10 phút, cần ra 3 clip ngắn:', 'Bước 1 · Gỡ băng cả đoạn 10 phút thành chữ.', 'Bước 2 · Nhờ AI chọn 3 đoạn hay, mỗi đoạn kèm 1 câu hook.', 'Bước 3 · Cắt khoảng lặng, đổi sang khung dọc cho cả 3 clip.', 'Bước 4 · Thêm phụ đề tự động, sửa lại tên sản phẩm.', 'Bước 5 · Chỉnh màu theo mẫu của shop, chọn nhạc được phép dùng.', 'Bước 6 · Làm ảnh bìa và caption cho từng clip.', 'Bước 7 · Xem lại một lượt rồi mới đăng.'],
 tips=['Mẹo nhỏ: lưu 1 mẫu màu và 1 mẫu ảnh bìa riêng cho shop. Lần sau AI làm theo mẫu đó, các video trên trang sẽ đều nhau.',
       'Nhớ nhé: AI làm nhanh nhưng vẫn có lúc sai tên, sai giá. Xem lại toàn bộ một lượt trước khi đăng.',
       'Bạn vẫn là người chọn và duyệt. AI chỉ làm phần lặp lại.'],
 close='Lưu bài này lại, lần dựng tới mở ra làm theo.'))

V.append(dict(bai=6, canva='DAHfHFEEox0', slug='22-cong-thuc-viet-bai-ban-hang', wrap=True,
 hook=('22 CÔNG THỨC\nVIẾT BÀI BÁN HÀNG', 'kèm mẫu điền sẵn', 'điền sẵn', None),
 groups=[G('Dễ dùng nhất, bắt đầu từ đây', '''AIDA: Chú ý · Thích thú · Mong muốn · Hành động
PAS: Vấn đề · Khoét sâu · Giải pháp
BAB: Trước · Sau · Cầu nối
4U: Gấp · Độc đáo · Hữu ích · Cụ thể'''),
 G('Nói lợi ích, đưa bằng chứng', '''FAB: Tính năng · Lợi thế · Lợi ích
PPP: Nỗi đau · Lời hứa · Bằng chứng
PAPA: Vấn đề · Lợi ích · Chứng minh · Hành động
FOMO: Sợ bỏ lỡ'''),
 G('Kể chuyện cho khách tin', '''PASTOR: Vấn đề · Khuếch đại · Câu chuyện · Nhận xét · Ưu đãi · Kêu gọi
STAR: Tình huống · Nhiệm vụ · Hành động · Kết quả
QUEST: Khoanh vùng · Thấu hiểu · Chỉ cách · Khơi gợi · Chuyển bước
ACCA: Nhận biết · Hiểu · Tin · Hành động'''),
 G('Cho bài ngắn, rõ ý', '''4Ps: Hình dung · Lời hứa · Chứng minh · Thúc đẩy
3B: Niềm tin · Lợi ích · Cầu nối
ISBE: Xác định · Giải pháp · Lợi ích · Tương tác
SCH: Ngôi sao · Chuỗi lý do · Móc'''),
 G('Soát bài và giữ khách', '''4C: Rõ · Gọn · Cuốn · Đáng tin
VATT: Giá trị · Chú ý · Tin tưởng · Giao dịch
AIU: Chú ý · Quan tâm · Cấp bách'''),
 G('Khi muốn đổi gió', '''4A: Biết · Thích · Hỏi · Làm
SLAP: Dừng · Nhìn · Làm · Mua
UPWORDS: Dùng hình ảnh so sánh''')],
 pd=[4, 4, 4.5, 4, 3.5, 3.5],
 outro=('Bí bài?', 'Chọn theo mục tiêu', 'mục tiêu'),
 intro='22 công thức viết bài bán hàng, kèm mẫu điền sẵn.',
 summary=['Muốn bán ngay: AIDA, PAS, 4U, AIU, FOMO.', 'Muốn khách tin: PPP, VATT, ACCA, 3B, FAB.', 'Muốn kể chuyện: STAR, BAB, PASTOR, QUEST.', 'Muốn bài ngắn: SCH, ISBE, 4Ps, PAPA.', 'Muốn đổi gió: 4A, SLAP, UPWORDS. Soát lại bằng 4C.'],
 tips=['Nhớ nhé: chỉ hứa điều shop làm được. Hạn chót hay số lượng có hạn chỉ dùng khi đúng là có thật, khách nhớ lâu lắm.',
       'Mẹo nhỏ: 4C không phải để viết từ đầu. Dùng nó soát lại bài viết theo bất kỳ công thức nào khác.',
       'Mẹo nhỏ: mỗi tuần thử 1 công thức mới, ghi lại bài nào khách hỏi nhiều nhất. Sau 1 tháng bạn sẽ biết công thức hợp với shop mình.'],
 close='Lưu lại dùng dần.'))

V.append(dict(bai=7, canva='DAHfHQjeUa4', slug='kenh-giau-mat-mua-tet',
 hook=('KÊNH GIẤU MẶT\nMÙA TẾT', '10 ý tưởng video Tết\nkhông cần lộ mặt', 'không cần lộ mặt', 'tiệm nào cũng dùng được'),
 groups=[G('Ý tưởng số 1 đến 3', '''Cận tay làm sản phẩm
Trước và sau
Góc tiệm đón Tết'''),
 G('Ý tưởng số 4 đến 6', '''Bảng màu Tết
Góc nhìn của khách
Kể chuyện bằng giọng đọc'''),
 G('Ý tưởng số 7 đến 10', '''Hỏi đáp bằng chữ
Lịch nhận đơn Tết
Dọn tiệm cuối năm
Gợi ý đồ đi chúc Tết''')],
 outro=('Giấu mặt', 'vẫn có hồn', 'có hồn'),
 intro='Kênh giấu mặt mùa Tết: 10 ý tưởng video Tết không cần lộ mặt, tiệm nào cũng dùng được.',
 tips=['Giấu mặt vẫn có hồn:', 'Giọng nói là thương hiệu: thu giọng thật, nói chậm và rõ.',
       'Đôi tay quen thuộc: cùng một đôi tay, cùng chiếc nhẫn hay vòng tay xuất hiện ở mọi video.',
       'Một góc quay cố định: khách nhìn quầy hay bàn làm là nhận ra tiệm mình.',
       'Chữ to, ít chữ: người xem đọc kịp ngay cả khi lướt nhanh.'],
 close=None))

V.append(dict(bai=8, canva='DAHfHb_My8M', slug='ai-tra-loi-tin-nhan-mua-tet',
 hook=('AI TRẢ LỜI\nTIN NHẮN MÙA TẾT', '6 câu lệnh mẫu', '6 câu lệnh', 'soạn tin trả lời khách nhanh hơn'),
 groups=[G('Câu lệnh mẫu 1 đến 3', '''Khách hỏi giá dịch vụ Tết
Khách hỏi tiệm còn lịch không
Khách hỏi lịch nghỉ Tết'''),
 G('Câu lệnh mẫu 4 đến 6', '''Khách xin giảm giá
Khách phàn nàn đơn chậm
Chúc Tết khách quen''')],
 labels=['MẪU 1–3', 'MẪU 4–6'], pd=[3.5, 3.5],
 outro=('Đọc lại', 'trước khi gửi khách', 'trước khi gửi'),
 intro='AI trả lời tin nhắn mùa Tết: 6 câu lệnh mẫu để soạn tin trả lời khách nhanh hơn.',
 tips=['Mẹo: dán bảng giá thật để AI không tự đoán giá.', 'Mẹo: lưu cả 3 mẫu, lần sau chỉ cần đổi ngày.',
       'Mẹo: kiểm tra lại ngày nghỉ thật trước khi gửi.', 'Mẹo: chỉ đưa ưu đãi mà tiệm thật sự có.',
       'Mẹo: tin xin lỗi nên đọc lại để đúng giọng của mình.', 'Mẹo: gọi tên khách ở đầu tin để thấy gần gũi hơn.',
       'Trước khi bấm gửi:', 'Dán sẵn thông tin tiệm vào đầu cuộc trò chuyện: giờ mở cửa, bảng giá, lịch nghỉ Tết.',
       'Kiểm tra giá, ngày, phí ship trong tin AI viết, vì AI có thể đoán sai.',
       'Sửa lại cho đúng giọng mình rồi mới gửi, khách quen nhận ra ngay.',
       'Lưu tin hay dùng thành mẫu, lần sau chỉ cần đổi tên khách và ngày.'],
 close='Thay phần trong [ ] bằng thông tin thật của tiệm, rồi đọc lại trước khi gửi khách.'))

V.append(dict(bai=9, canva='DAHfHWkCU7g', slug='20-kieu-hook-view-let-det',
 hook=('20 KIỂU HOOK\nLÀM VIEW LẸT ĐẸT', 'và cách sửa', 'cách sửa', 'Sửa từng câu để từ 0 thành 1000 views'),
 groups=[G('Hook sai 1 đến 5', '''Chào hỏi dài dòng
Giới thiệu tên tiệm trước
Câu hỏi chung chung
Khoe giá ngay câu đầu
Mở đầu bằng "hôm nay"'''),
 G('Hook sai 6 đến 10', '''Quá nhiều chữ trên màn hình
Hứa quá đà
Không nói rõ cho ai
Kể từ đầu câu chuyện
Hook không khớp video'''),
 G('Hook sai 11 đến 15', '''Dùng từ chuyên môn
Mở đầu bằng lời xin lỗi
Câu cấm mơ hồ
Giây đầu không có hình
Giống hệt quảng cáo'''),
 G('Hook sai 16 đến 20', '''Chê tiệm khác
Câu hỏi có hoặc không
Nói chung chung "nhiều cách"
Nói chậm, ngập ngừng
Thiếu cảm xúc''')],
 outro=('Lưu lại 20 câu này', 'để sửa hook trước mỗi video', 'sửa hook'),
 intro='20 kiểu hook làm view lẹt đẹt và cách sửa. Sửa từng câu để từ 0 thành 1000 views.',
 tips=['Mẹo: câu đầu nên nói ngay người xem được gì, đừng để họ phải chờ.',
       'Mẹo: hook hứa gì thì vài giây sau video phải trả lời đúng điều đó.',
       'Mẹo: nói như đang trò chuyện với một khách quen, không như đọc quảng cáo.',
       'Mẹo: viết 3 hook cho mỗi video, đọc to lên rồi chọn câu tự nhiên nhất.'],
 close='Lưu lại 20 câu này để sửa hook trước mỗi video.'))

_T10 = [G('Còn 5 tuần: khởi động mùa Tết', '''Tiệm đã sẵn sàng đón Tết chưa
Dọn tiệm cuối năm cùng mình
Kể lại một năm của tiệm
3 điều tiệm làm được năm nay
Kế hoạch Tết của tiệm
Hé lộ bộ sưu tập Tết
Đoán món nào về đầu tiên
Hỏi khách muốn quà Tết gì
Bình chọn mẫu bao lì xì
Lịch nhận đơn Tết
Cách đặt hàng sớm cho kịp Tết
Mở hộp hàng Tết mới về
Một ngày chuẩn bị hàng Tết
Vì sao nên mua quà Tết sớm
Đỏ, vàng hay pastel?
Trang trí góc tiệm đón Tết
Đồng phục Tết của team
Đơn Tết đầu tiên năm nay
Chuyện ngày đầu mở tiệm
Cảm ơn khách quen cả năm'''),
 G('Còn 4 tuần: quà và sản phẩm', '''Gợi ý quà Tết theo ngân sách
Quà Tết cho bố mẹ
Quà Tết cho sếp, đồng nghiệp
Quà Tết cho người ở xa
So sánh 3 mẫu hộp quà
Gói quà Tết trong 1 phút
Phối set quà từ món có sẵn
Chi tiết nhỏ ít ai để ý
Chất liệu làm nên sản phẩm
Món bán chạy nhất năm
Món nên mua kèm khi tặng
Trước và sau khi gói quà
Giao hàng Tết mất bao lâu
Đổi trả dịp Tết thế nào
Khách thật thử sản phẩm
Đánh giá thật từ khách cũ
Quà Tết cho học sinh
Món quà nhỏ mà ý nghĩa
Set quà cho cả gia đình
Câu khách hỏi nhiều nhất'''),
 G('Còn 3 tuần: mẹo và hướng dẫn', '''Chọn quà sao cho không trùng
Cách bảo quản quà Tết
Viết thiệp chúc Tết cho hay
5 câu chúc Tết không sáo rỗng
Gói lì xì cho đẹp mắt
Mẹo trang trí nhà ngày Tết
Chụp ảnh Tết bằng điện thoại
Lên đồ đi chơi Tết
Checklist sắm Tết
Lỗi hay gặp khi mua quà online
Sắm Tết sao cho tiết kiệm
Chuẩn bị gì trước khi về quê
Mẹo giữ sản phẩm như mới
Dùng sản phẩm đúng cách
Đọc nhãn sản phẩm thế nào
Sắm Tết cho người bận rộn
Phong tục Tết ở quê mình
Ý nghĩa các món quà Tết
7 ngày dọn nhà đón Tết
Hỏi nhanh đáp gọn cùng chủ tiệm'''),
 G('Còn 2 tuần: hậu trường', '''Đêm chạy đơn cuối năm
Ngày bận nhất của tiệm
Đóng gói đơn cùng cả team
Đơn hàng dễ thương nhất
Lời nhắn khách gửi kèm đơn
Chuyện giao hàng cận Tết
Đơn hàng đi xa nhất năm
Chuyện của một khách quen
Ảnh khách nhận quà
Team kể kỷ niệm Tết
Bữa tất niên của tiệm
Góc làm việc của chủ tiệm
Sai lầm mùa Tết năm ngoái
Điều tiệm làm khác năm nay
Đọc thư khách gửi
Trả lời bình luận của khách
Cảm ơn người làm phía sau
Hậu trường chụp sản phẩm
Đếm ngược ngày chốt đơn
Lịch giao hàng cuối cùng'''),
 G('Cận Tết và những ngày Tết', '''Thông báo lịch nghỉ Tết
Lời chúc Tết từ cả tiệm
Đóng tiệm, chủ tiệm về quê
Không khí chợ Tết quê mình
Gói bánh chưng cùng gia đình
Mâm cơm chiều ba mươi
Khoảnh khắc giao thừa
Sáng mùng 1 của chủ tiệm
Đi chúc Tết họ hàng
Lì xì đầu năm cho khách
Điều ước năm mới của tiệm
Nhìn lại một năm qua ảnh
Món ăn Tết mình thích nhất
Kỷ niệm Tết hồi nhỏ
Mục tiêu năm mới của tiệm
Ngày mở cửa lại đầu năm
Khách đầu tiên năm mới
Quà mở hàng đầu năm
Cảm ơn vì đã đồng hành
Hẹn gặp lại năm sau''')]
V.append(dict(bai=10, canva='DAHfHVPreiI', slug='100-y-tuong-content-mua-tet',
 hook=('100 Ý TƯỞNG CONTENT\nMÙA TẾT', 'cho tiệm nhỏ', 'tiệm nhỏ', None),
 groups=[p for g in _T10 for p in split(g, 10)], cap_groups=[(t, None) for t, _ in _T10],
 outro=('Lưu bài này lại,', 'mỗi ngày chọn một ý', 'một ý'),
 intro='100 ý tưởng content mùa Tết cho tiệm nhỏ, chia theo 5 chặng tới Tết:',
 tips=['Mẹo: tuần này kể chuyện tiệm, để khách nhớ tới mình trước khi đi sắm Tết.',
       'Mẹo: mỗi video chỉ giới thiệu một món hoặc một set, nói rõ giá và cách đặt.',
       'Mẹo: bài mẹo hay được lưu lại, cuối video nhắc người xem lưu để dùng dần.',
       'Mẹo: hậu trường thật, không cần đẹp. Khách thích thấy tiệm đang làm việc thật.',
       'Mẹo: quay sẵn vài video trước khi nghỉ, để những ngày Tết kênh vẫn có bài.'],
 close='Lưu bài này lại. Mỗi ngày chọn một ý trong danh sách, quay ngắn và đăng đều tới Tết.'))

V.append(dict(bai=11, canva='DAHfHeg2HIk', slug='ke-chuyen-3-hoi',
 hook=('KHUNG KỂ CHUYỆN\nCÔNG THỨC 3 HỒI', 'Áp dụng cho mọi ngành,\ndễ lan toả', 'mọi ngành', 'Dùng cho video và bài đăng bán hàng'),
 groups=[G('Khung kể chuyện 3 hồi', '''Hồi 1 → Mở đầu: ai là nhân vật, gặp chuyện gì
Hồi 2 → Thử thách: đã thử gì, vướng ở đâu
Hồi 3 → Kết: thay đổi, bài học, lời mời'''),
 G('Lỗi hay gặp', '''Mở đầu quá dài
Hồi 2 không có khó khăn
Kết thiếu lời mời
Bịa chuyện
Thời lượng: hồi 1 ~5s · hồi 2 ~30s · hồi 3 ~10s''')],
 labels=['3 HỒI', 'LỖI'], pd=[4, 3.5],
 outro=('Viết 3 câu,', 'mỗi câu là một hồi', 'một hồi'),
 intro='Khung kể chuyện, công thức 3 hồi. Áp dụng cho mọi ngành, dùng cho video và bài đăng bán hàng.',
 summary=['Hồi 1 · Mở đầu: Ai là nhân vật, họ đang gặp chuyện gì? Nói vấn đề ngay câu đầu tiên.',
          'Hồi 2 · Thử thách: Nhân vật đã thử gì, vướng ở đâu, và khoảnh khắc nhận ra cách làm mới.',
          'Hồi 3 · Kết: Kết quả thay đổi ra sao, bài học rút ra, và một lời mời nhẹ nhàng.'],
 tips=['Mẹo: nhân vật có thể là chính chị, một khách hàng hoặc sản phẩm của tiệm.',
       'Mẹo: kể bằng lời của khách sẽ thật hơn lời quảng cáo.',
       'Mẹo: chi tiết nhỏ như giờ giao hay cái lò làm câu chuyện dễ nhớ hơn.',
       'Mẹo: tự thử trên người mình giúp người xem tin lời khuyên hơn.',
       'Mẹo: viết 3 câu, mỗi câu là một hồi, rồi mới bấm quay.'],
 close='Lưu khung này lại. Tuần này thử kể một chuyện thật của tiệm theo 3 hồi. Viết 3 câu, quay một video ngắn, rồi xem khách phản hồi ra sao.'))

V.append(dict(bai=12, canva='DAHfHa6c6BI', slug='ai-quan-ly-don-ton-kho',
 hook=('AI QUẢN LÝ\nĐƠN & TỒN KHO', 'làm mỗi tối', 'mỗi tối', 'Từ tin nhắn đặt hàng thành bảng đơn và bảng tồn kho'),
 groups=[G('Khi đơn chỉ nằm trong tin nhắn', '''Sót đơn
Giao nhầm
Không rõ tồn kho
Cuối tháng không có số'''),
 G('Bước 1: Gom tin nhắn đơn', '''Chọn một giờ cố định
Sao chép đoạn chat
Bỏ thông tin không cần
Ghi rõ nguồn đơn'''),
 G('Bước 2 và 3: bảng đơn, tồn kho', '''Nhờ AI dựng bảng đơn
Lưu bảng lâu dài
Đọc lại trước khi chốt
Cập nhật tồn kho mỗi tối
Đếm hàng thật mỗi tuần''')],
 labels=['VÌ SAO', 'BƯỚC 1', 'BƯỚC 2–3'], pd=[3, 3, 3.5],
 outro=('Gom đơn tối nay,', 'nhờ AI lập bảng đầu tiên', 'bảng đầu tiên'),
 intro='AI quản lý đơn & tồn kho: từ tin nhắn đặt hàng thành bảng đơn và bảng tồn kho, làm mỗi tối.',
 summary=['1. Gom tin nhắn đơn', '2. Nhờ AI dựng bảng đơn', '3. Tính tồn kho mỗi tối'],
 tips=['Mẹo: một bảng đơn đơn giản là đủ để bắt đầu, chưa cần phần mềm riêng.',
       'Mẹo: chỉ đưa cho AI những gì cần để lập bảng.',
       'Mẹo: cột ‘cần hỏi lại’ giúp chị không phải đoán.',
       'Mẹo: giữ cột trạng thái để biết đơn nào chưa giao.',
       'Lưu ý: số lượng trong câu lệnh chỉ là ví dụ.'],
 close='Lưu bài này lại. Tối nay thử gom đơn trong ngày và nhờ AI lập bảng đầu tiên.'))

V.append(dict(bai=13, canva='DAHfHQw0XN4', slug='thuong-hieu-ca-nhan-chu-tiem',
 hook=('THƯƠNG HIỆU CÁ NHÂN\nCHO CHỦ TIỆM NHỎ', '20 điều khách\nmuốn biết về bạn', 'muốn biết', 'Có nên làm không? Có, nếu bạn đang bán hàng!'),
 groups=[G('Về bạn', '''Vì sao bạn mở tiệm
Bạn giỏi nhất ở việc gì
Một ngày làm việc của bạn
Lần bạn làm sai và đã sửa
Bạn dùng sản phẩm của mình ra sao'''),
 G('Về sản phẩm', '''Bạn chọn nguồn hàng thế nào
Món nào hợp với ai
Cách dùng và cách bảo quản
Món bán chạy và vì sao
Điều tiệm không bán'''),
 G('Về cách tiệm làm việc', '''Một đơn được chuẩn bị ra sao
Giao hàng mất bao lâu
Đổi trả thế nào
Ai trả lời tin nhắn
Hậu trường lúc đông khách'''),
 G('Vì sao chọn tiệm bạn', '''Vì sao giá như vậy
Khách cũ nói gì về tiệm
Tiệm khác ở điểm nào
Bạn hứa gì với khách
Tiệm sắp có gì mới''')],
 outro=('Tối nay viết thử', '5 điều đầu tiên về bạn', '5 điều'),
 intro='Thương hiệu cá nhân cho chủ tiệm nhỏ: có nên làm không, và 20 điều khách muốn biết về bạn.',
 tips=['Có nên làm không? Có, nếu bạn đang bán hàng. Khách hay mua của người họ thấy quen. Một gương mặt và một giọng nói thật giúp khách tin tiệm nhanh hơn, kể cả khi bạn không bán rẻ nhất.',
       'Không cần nổi tiếng. Chỉ cần khách nhớ ai đứng sau tiệm.'],
 close='Lưu bài này lại. Tối nay viết thử 5 điều đầu tiên về bạn.'))

V.append(dict(bai=14, canva='DAHfHY-HPsY', slug='7-dang-kenh-me-ban-ron',
 hook=('7 DẠNG KÊNH\nCHO MẸ BẬN RỘN', 'xây kênh bán hàng\nmà không cần rảnh cả ngày', 'không cần rảnh', 'Mẹ bận cỡ nào cũng có 1 dạng kênh vừa sức'),
 groups=[G('7 dạng kênh', '''Nhật ký mẹ bỉm bán hàng
Review đồ dùng cho bé
Kênh giấu mặt, chỉ quay tay
Mẹo nuôi con, lồng sản phẩm
Livestream ngắn giờ con ngủ
Chuyên gia nhỏ từ nghề cũ
Hành trình từ con số 0'''),
 G('Chọn nhanh theo hoàn cảnh', '''Ngại lên hình → dạng 3
Ít thời gian nhất → dạng 1 hoặc dạng 3
Thích nói chuyện → dạng 5
Có nghề chuyên môn → dạng 6
Mới bắt đầu bán → dạng 7''')],
 labels=['DẠNG', 'CHỌN'], pd=[4, 3.5], badge_labels=True,
 outro=('Mẹ bận cỡ nào cũng có', '1 dạng kênh vừa sức', 'vừa sức'),
 intro='7 dạng kênh cho mẹ bận rộn: xây kênh bán hàng mà không cần rảnh cả ngày.',
 summary=['3 tiêu chí để chọn:', '1. Quay xong trong 15 phút, không cần dựng cảnh.', '2. Tận dụng việc mẹ làm mỗi ngày như chăm con, đóng đơn, nấu ăn.', '3. Nói về thứ mẹ đang bán, để người xem biết sẽ mua ở đâu.'],
 tips=['Giữ 1 dạng chính trong 30 ngày đầu, rồi mới thêm dạng thứ hai.',
       'Tối nay chọn 1 dạng kênh và quay thử video đầu tiên trong lúc con ngủ.',
       '1. Chọn 1 dạng hợp nhất với thời gian của mẹ.', '2. Viết sẵn 5 ý tưởng video cho dạng đó.', '3. Quay 1 video trong 15 phút và đăng trong tuần này.'],
 close='Lưu bài này lại.'))

V.append(dict(bai=15, canva='DAHfLPFTcmI', slug='ai-so-tay-nhan-vien-tet',
 cta='Comment PLAN để nhận bộ câu lệnh soạn sổ tay nhân viên chi tiết nha.',
 hook=('DÙNG AI LÀM\nSỔ TAY NHÂN VIÊN TẾT', 'quy trình 5 bước\n+ 10 thứ cần có', '5 bước', 'Tránh mất khách dịp cao điểm'),
 groups=[G('Quy trình 5 bước', '''Ghi nhanh việc hằng ngày
Bảng giá, quy định dễ hiểu
10 câu khách hỏi nhiều nhất
Quy trình xử lý tình huống
Checklist ngày đầu + kiểm tra nhanh'''),
 G('10 thứ cần có trong sổ tay', '''Giờ làm, ca làm, người phụ trách
Việc lúc mở cửa, giữa ca, đóng cửa
Bảng giá, combo, quà Tết
Đổi trả, hoàn tiền, phí giao
10 câu khách hỏi + câu trả lời mẫu'''),
 G('10 thứ cần có trong sổ tay', '''Nhận đơn, ghi đơn, xác nhận
Xử lý phàn nàn, giao trễ, hết hàng
Nội quy: trang phục, điện thoại, giờ nghỉ
Số điện thoại khi có sự cố
Checklist ngày đầu + bài kiểm tra 5 câu''')],
 labels=['5 BƯỚC', '01–05', '06–10'], numbering=[1, 1, 6], pd=[3.5, 3.5, 3.5],
 outro=('Một buổi tối, một cuốn sổ tay,', 'mùa Tết nhẹ đầu hơn', 'nhẹ đầu hơn'),
 intro='Dùng AI làm sổ tay cho nhân viên thời vụ Tết: quy trình tự động 5 bước + 10 thứ cần có, tránh mất khách dịp cao điểm.',
 summary=['Gom việc hằng ngày, nhờ AI chia theo ca', 'Viết lại bảng giá, quy định cho dễ hiểu', 'Soạn sẵn câu trả lời khách theo giọng tiệm', 'Có cách xử lý khi khách phàn nàn, giao trễ', 'Checklist ngày đầu + bài kiểm tra nhanh'],
 tips=['Mẹo nhỏ: Làm cả 5 bước trong cùng một cuộc trò chuyện với AI. Bước sau AI sẽ dựa vào thông tin tiệm và giọng văn đã có ở bước trước, đỡ phải dán lại.',
       'Giữ đúng giọng tiệm: dán kèm vài tin nhắn cũ chủ tiệm từng trả lời khách để AI bắt chước cách xưng hô và độ thân mật.',
       'Dùng lại cho năm sau: lưu file theo tên mùa, ví dụ “Sổ tay Tết 2027”. Năm sau chỉ cần sửa giá, lịch giao và tên người phụ trách.',
       'Lưu ý trước khi đưa nhân viên:', 'Chủ tiệm đọc lại và sửa từng phần, AI có thể viết sai giá hoặc quy định.',
       'Không đưa tên, số điện thoại, địa chỉ của khách vào AI.', 'Giá và số liệu trong câu lệnh mẫu chỉ là ví dụ, thay bằng số của tiệm bạn.'],
 close='Lưu bài này lại, tối nay làm thử cho tiệm của bạn.'))

V.append(dict(bai=16, canva='DAHfLMIvT1s', slug='5-sai-lam-ke-hoach-tet',
 hook=('5 SAI LẦM\nKẾ HOẠCH CONTENT TẾT', 'Soát lại trước khi\nvào tuần cao điểm', 'tuần cao điểm', None),
 groups=[G('5 lỗi xây kênh Tết', '''Đợi sát Tết mới lên plan
Ngày nào cũng đăng bài chốt đơn
Quên lịch nghỉ của bên giao hàng
Bỏ trống kênh những ngày Tết
Đăng đủ bài nhưng không có mục tiêu'''),
 G('Cách sửa', '''Chốt plan từ giữa tháng Chạp
Xen kẽ bài chia sẻ với bài bán
Báo rõ ngày chốt đơn cuối
Soạn sẵn bài cho những ngày nghỉ
Mỗi tuần 1 mục tiêu, ghi lại số đơn''')],
 labels=['SAI LẦM', 'CÁCH SỬA'], pd=[3.5, 3.5],
 outro=('Tối nay mở plan ra,', 'sửa trước lỗi số 1', 'lỗi số 1'),
 intro='5 sai lầm kế hoạch content mùa Tết. Soát lại trước khi vào tuần cao điểm:',
 summary=['1. Đợi sát Tết mới lên plan → Chốt plan từ giữa tháng Chạp. Dành 1 buổi quay dồn cho nội dung cả tuần, sau đó chỉ việc lên lịch đăng.',
          '2. Ngày nào cũng đăng bài chốt đơn → Xen kẽ bài chia sẻ với bài bán. Ví dụ cứ 3 bài kể chuyện hoặc mẹo hay thì mới có 1 bài bán.',
          '3. Quên lịch nghỉ của bên giao hàng → Hỏi trước lịch nghỉ của bên giao hàng. Ghi rõ ngày chốt đơn cuối và ngày giao lại sau Tết, ngay trong plan và trên bài đăng.',
          '4. Bỏ trống kênh những ngày Tết → Soạn và hẹn giờ đăng sẵn từ trước: video chúc Tết, hậu trường đóng đơn, chuyện một năm bán hàng của tiệm.',
          '5. Đăng đủ bài nhưng không có mục tiêu → Mỗi tuần 1 mục tiêu, ví dụ tuần 1 tương tác, tuần 2 ra đơn, tuần 3 giữ khách. Cuối tuần ghi lại số tin nhắn và số đơn.'],
 tips=['Trước khi chốt plan, tick đủ 5 điều:', 'Chốt plan từ giữa tháng Chạp', 'Xen kẽ bài chia sẻ với bài bán', 'Báo rõ ngày chốt đơn cuối', 'Soạn sẵn bài cho những ngày nghỉ', 'Mỗi tuần 1 mục tiêu, ghi lại số đơn'],
 close='Lưu bài này lại. Tối nay mở plan của tiệm ra và sửa trước lỗi số 1 nhé.'))

V.append(dict(bai=17, canva='DAHfKzHYhws', slug='lich-dang-3-tuan-truoc-tet',
 cta='Comment PLAN, tui gửi các sốp bản lịch 3 tuần để điền theo tiệm mình nha.',
 hook=('LỊCH ĐĂNG BÀI\n3 TUẦN TRƯỚC TẾT', 'Tuần nào đăng gì?', 'đăng gì', 'cao điểm · sát Tết'),
 groups=[G('Tuần 1 · Hâm nóng', '''Thứ 2 → Khoe mẫu, menu, gói Tết
Thứ 3 → Video hậu trường
Thứ 4 → Bài mẹo chọn quà, chọn món
Thứ 5 → Bảng giá Tết, cách đặt
Thứ 6 → Mở đặt trước'''),
 G('Tuần 2 · Cao điểm', '''Thứ 2 → Nhận xét của khách cũ
Thứ 3 → So sánh 2 đến 3 gói
Thứ 4 → Trả lời 5 câu hỏi nhiều nhất
Thứ 5 → Số lịch, số đơn còn nhận
Thứ 6 → Video làm cho khách, đóng đơn'''),
 G('Tuần 3 · Sát Tết', '''Thứ 2 → Ngày chốt đơn, ngày giao cuối
Thứ 3 → Lựa chọn cho người mua gấp
Thứ 4 → Lịch nghỉ Tết, ngày mở lại
Thứ 5 → Cảm ơn khách một năm qua
Thứ 6 → Chúc Tết, hẹn gặp sau Tết''')],
 labels=['TUẦN 1', 'TUẦN 2', 'TUẦN 3'],
 outro=('3 tuần,', '3 việc', '3 việc'),
 intro='Lịch đăng bài 3 tuần trước Tết. Tuần 1 hâm nóng, tuần 2 giúp khách chốt, tuần 3 chốt nốt và báo lịch nghỉ. Mỗi tuần có 5 bài gợi ý, bận thì giữ 3 bài.',
 summary=['Tuần 1: Để khách nhớ tiệm có hàng Tết.', 'Tuần 2: Giúp khách đang phân vân chốt đơn.', 'Tuần 3: Báo rõ ngày cuối và lịch nghỉ.'],
 tips=['Lưu ý: Tuần 1 tính từ khoảng 3 tuần trước mùng 1 Tết. Tiệm nào khách hay đặt sớm thì dời cả lịch lên 1 tuần.',
       'Mẹo: Ghim bài bảng giá lên đầu trang, khách quay lại tìm là thấy ngay.',
       'Mẹo: Câu nào khách hỏi từ 3 lần trở lên thì biến luôn thành 1 bài.',
       'Lưu ý: Ngày chốt đơn phải khớp với lịch của bên giao hàng. Kiểm lại trước khi đăng.',
       'Bản rút gọn khi quá bận, giữ 3 bài mỗi tuần là đủ: Tuần 1: thứ 2 mẫu Tết, thứ 4 bảng giá, thứ 6 mở đặt trước. Tuần 2: thứ 2 nhận xét khách, thứ 4 trả lời câu hỏi, thứ 6 video làm cho khách. Tuần 3: thứ 2 ngày chốt đơn, thứ 4 lịch nghỉ, thứ 6 chúc Tết.',
       'Mẹo: Cuối tuần quay dồn 1 buổi cho cả tuần sau. Lúc đông khách chỉ việc đăng.'],
 close='Lưu bài lại để lên lịch Tết.'))

V.append(dict(bai=18, canva='DAHfK8PBd3w', slug='6-mau-tin-nhan-chot-don-huong-noi',
 cta='Comment PLAN, tui gửi các sốp file 6 mẫu này để copy dùng luôn.',
 hook=('CHỐT ĐƠN\nMÀ KHÔNG CẦN NÓI NHIỀU', '6 mẫu tin nhắn', '6 mẫu', 'cho người hướng nội'),
 groups=[G('6 tình huống, 6 câu nhắn', '''Khách hỏi giá rồi im
Khách phân vân 2 mẫu
Khách nói giá hơi cao
Khách khen đẹp, hỏi ship
Khách nói để suy nghĩ thêm
Nhắc lại sau vài ngày'''),
 G('4 cách để tin nhắn nghe tự nhiên', '''Lưu sẵn một chỗ
Gọi đúng tên khách
Mỗi tin một câu hỏi
Nhắn vào giờ khách hay online''')],
 labels=['MẪU', 'CÁCH'], pd=[4, 3],
 outro=('Lưu lại,', 'khách nhắn là copy liền', 'copy liền'),
 intro='Chốt đơn mà không cần nói nhiều, cho người hướng nội: 6 mẫu tin nhắn chốt đơn, mỗi mẫu có ghi lúc nào nên dùng. Lưu lại, khách nhắn tới là copy được liền.',
 summary=['Tin nhắn là sân nhà của bạn:', 'Có thời gian nghĩ: không phải trả lời ngay như khi khách đứng trước mặt.', 'Viết sẵn một lần: lưu mẫu, khách hỏi là dán vào, chỉ sửa tên và chi tiết.', 'Không bị hỏi dồn: mỗi tin một ý, khách đọc cũng dễ hơn.', 'Ít ngại hơn: nhắn lại khách bằng chữ đỡ áp lực hơn gọi điện.'],
 tips=['Mẹo: Kết thúc bằng một câu hỏi dễ trả lời, khách sẽ dễ nhắn lại hơn.',
       'Lưu ý: Khách đã ưng thì xin thông tin đặt hàng luôn, không cần giới thiệu thêm.',
       'Lưu ý: Nhắc tối đa 1 lần. Khách vẫn im thì để khách tự quay lại.',
       'Mẹo: Đọc to tin nhắn trước khi gửi. Nghe giống mình nói chuyện là được.'],
 close='Lưu bài lại, khách nhắn là có sẵn câu trả lời.'))

V.append(dict(bai=19, canva='DAHfKj8kOeY', slug='tu-chay-quang-cao-facebook',
 cta='Comment PLAN để nhận checklist chạy quảng cáo cho tiệm nhỏ nha.',
 hook=('TỰ CHẠY\nQUẢNG CÁO FACEBOOK', '5 bước cơ bản\ncho tiệm nhỏ', '5 bước', 'mục tiêu · đối tượng · ngân sách'),
 groups=[G('5 bước cơ bản', '''Chọn mục tiêu
Chọn đối tượng
Vị trí: để hệ thống tự chọn
Ngân sách: bắt đầu nhỏ, thử vài ngày
Đo kết quả'''),
 G('Mẹo làm nội dung quảng cáo', '''Quay bằng điện thoại cũng được
Video dọc, luôn có phụ đề
3 giây đầu cho thấy tiệm
Câu chữ ngắn, rõ ràng
Một lời kêu gọi hành động
Thử 3 đến 5 hình hoặc video''')],
 labels=['BƯỚC', 'MẸO'], pd=[3.5, 4],
 outro=('Chọn mục tiêu, chọn người,', 'đo rồi sửa', 'đo rồi sửa'),
 intro='Tự chạy quảng cáo Facebook: 5 bước cơ bản để tiệm nhỏ chạy quảng cáo Facebook. Hiểu từng bước trước, rồi mới bắt đầu bỏ tiền.',
 summary=['Chọn · Bước 1, 2: mục tiêu hợp cách tiệm bán, đúng khách gần tiệm.', 'Cài · Bước 3, 4: để hệ thống tự chọn vị trí, ngân sách nhỏ, thử vài ngày.', 'Đo · Bước 5: xem chi phí mỗi kết quả, giữ cái tốt, sửa cái chưa tốt.'],
 tips=['Tiệm nhỏ chọn gì? Bán qua tin nhắn thì chọn tin nhắn, đừng chọn theo cảm tính.',
       'Chọn đúng mục tiêu, hệ thống mới tìm đúng người.',
       'Bắt đầu nhỏ, thử vài ngày: ví dụ 100.000đ mỗi ngày trong 3 đến 5 ngày, xem kết quả rồi mới tăng hay dừng.',
       'Giá thầu cao nhất chưa chắc thắng. Hệ thống còn xét người xem có dễ bấm, nhắn tin, mua hay không, và quảng cáo có hợp với họ không. Vì vậy hãy lo nội dung tốt và chọn đúng người trước.',
       'So chi phí mỗi kết quả giữa các quảng cáo: cái nào rẻ hơn mà vẫn ra khách thì giữ, cái đắt hơn hẳn thì đổi nội dung hoặc đối tượng.'],
 close='Lưu bài này lại, trước khi chạy mở ra xem nha.'))

V.append(dict(bai=20, canva='DAHfK08-gvc', slug='30-hook-theo-cam-xuc',
 cta='Comment PLAN để nhận bản 30 hook điền sẵn, có ví dụ cho từng nhóm nha.',
 hook=('30 HOOK\nMỞ ĐẦU BẰNG CẢM XÚC', 'dễ lan toả,\náp dụng cho mọi ngành', 'mọi ngành', 'Lưu lại dùng dần'),
 groups=[G('5 nhóm cảm xúc', '''Nỗi lo → giúp khách tránh điều họ đang sợ
Mong muốn → chỉ đường tới kết quả khách muốn
Tò mò → mở ra điều ít người biết, trả lời ngay
Tự hào → cho khách thấy họ và tiệm đã làm tốt
Tiếc nuối → giúp khách làm lại tốt hơn, không trách'''),
 G('Cách chọn hook', '''Chọn theo cảm xúc khách đang có
Nói đúng điều video giữ lời
Thử 2 hook cho cùng 1 video''')],
 labels=['NHÓM', 'CÁCH CHỌN'], wrap=True, pd=[4.5, 3],
 outro=('Chọn 1 cảm xúc,', 'điền vào chỗ trống', 'chỗ trống'),
 intro='30 hook mở đầu bằng cảm xúc, áp dụng cho mọi ngành. Lưu lại dùng dần.',
 summary=['Nỗi lo: giúp khách tránh điều họ đang sợ.', 'Mong muốn: chỉ đường tới kết quả khách muốn.', 'Tò mò: mở ra điều ít người biết, trả lời ngay.', 'Tự hào: cho khách thấy họ và tiệm đã làm tốt.', 'Tiếc nuối: giúp khách làm lại tốt hơn, không trách.'],
 tips=['Lưu ý: Chỉ hứa kết quả mà tiệm làm được thật, và nói rõ điều kiện đi kèm để khách không kỳ vọng sai.',
       'Lưu ý: Hook tò mò phải được trả lời ngay trong video. Đừng giấu câu trả lời đến cuối, cũng đừng gợi ra điều video không có.',
       'Lưu ý: Chỉ kể thành quả có thật và được khách đồng ý chia sẻ. Khen điều khách đã làm, không so sánh hạ thấp ai.',
       'Lưu ý: Nhắc tiếc nuối để giúp khách lần sau làm tốt hơn, không làm họ thấy có lỗi hay sợ bỏ lỡ.'],
 close='Mỗi lần quay, chọn 1 cảm xúc, điền vào chỗ trống rồi thử 2 câu cho cùng 1 video. Dùng được cho tiệm nail, tiệm bánh, quán cà phê hay shop đồ handmade.'))

V.append(dict(bai=21, canva='DAHfLHnPiy4', slug='ke-chuyen-khach-khong-lo-thong-tin',
 cta='Comment PLAN để nhận bộ câu nhắn xin phép khách và khung kể chuyện chi tiết nha.',
 hook=('KỂ CHUYỆN\nKHÁCH HÀNG', '15 cách kể mà không\nlộ thông tin khách', 'lộ thông tin', 'Content dễ hot nhưng khó làm nếu không cẩn thận!'),
 groups=[G('Cách 1 đến 5: kể bằng kết quả', '''Trước và sau của sản phẩm
Trước và sau của cảm xúc
Hành trình nhiều buổi
Khách quay lại
Khách giới thiệu bạn bè'''),
 G('Cách 6 đến 10: câu hỏi và hậu trường', '''Câu hỏi khách hỏi nhiều nhất
Nỗi lo trước khi mua
Hiểu lầm thường gặp
Một đơn gấp
Một yêu cầu đặc biệt'''),
 G('Cách 11 đến 15: cảm ơn và kỷ niệm', '''Thiệp cảm ơn viết tay
Lời khen chép lại thành chữ
Một câu khách nói làm tiệm nhớ mãi
Lần tiệm làm sai và sửa
Khách đồng hành lâu năm''')],
 outro=('Xin phép trước,', 'đăng sau', 'đăng sau'),
 intro='Kể chuyện khách hàng: content dễ hot nhưng khó làm nếu không cẩn thận! 15 cách kể mà không lộ thông tin khách.',
 summary=['Bước 1: Xin phép trước khi kể', 'Bước 2: Che thông tin của khách', 'Bước 3: Kể theo khung Trước, Vấn đề, Sau', 'Bước 4: Gửi khách xem lại trước khi đăng'],
 tips=['Những thứ không được để lộ khi chưa xin phép: tên thật, số điện thoại, địa chỉ nhà; ảnh mặt của khách; ảnh chụp tin nhắn còn tên, ảnh đại diện; mã đơn, số tiền, ngày giờ cụ thể.',
       'Khách thấy mình bị đem ra làm nội dung là ngại quay lại.',
       'Tóm lại:', 'Xin phép trước, đăng sau.', 'Đổi tên, làm mờ, chỉ kể chi tiết cần thiết.', 'Kể theo khung Trước, Vấn đề, Sau.', 'Gửi khách xem lại, lưu tin nhắn đồng ý.',
       'Mỗi tuần chọn một trong 15 cách để đăng (ví dụ: tuần này kể một lời cảm ơn).'],
 close=None))

V.append(dict(bai=22, canva='DAHfLBXvEYk', slug='ai-voi-khach-nuoc-ngoai',
 cta='Comment PLAN để nhận trọn bộ 5 câu lệnh mẫu song ngữ chi tiết nha.',
 hook=('DÙNG AI VỚI\nKHÁCH NƯỚC NGOÀI', '10 việc từ dịch tin nhắn\nđến bảng giá song ngữ', 'song ngữ', 'Kèm 5 câu lệnh mẫu copy dùng ngay'),
 groups=[G('10 việc AI làm được', '''Dịch tin nhắn và tóm ý chính của khách
Soạn câu trả lời lịch sự bằng tiếng Anh
Viết bảng giá, menu song ngữ
Giải thích giao hàng, đổi trả, thanh toán
Viết caption, mô tả sản phẩm song ngữ'''),
 G('10 việc AI làm được', '''Mẫu trả lời câu hỏi hay gặp
Hướng dẫn đường đến tiệm bằng tiếng Anh
Tin xác nhận lịch hẹn, đơn hàng
Lời cảm ơn, nhờ khách để lại đánh giá
Dịch, tóm tắt đánh giá của khách''')],
 labels=['01–05', '06–10'], numbering=[1, 6], wrap=True, pd=[4, 4],
 outro=('Trả lời rõ', 'và nhanh', 'nhanh'),
 intro='Dùng AI với khách nước ngoài: 10 việc từ dịch tin nhắn đến bảng giá song ngữ, kèm 5 câu lệnh mẫu copy dùng ngay.',
 summary=['Khách nước ngoài không khó, chỉ cần trả lời rõ và nhanh:', 'Hiểu đúng khách hỏi gì trước khi trả lời.', 'Trả lời nhanh, lịch sự, đúng giọng tiệm.', 'Có sẵn bảng giá, chính sách, caption song ngữ để gửi ngay.', 'Luôn đọc lại, kiểm giá, giữ kín thông tin của khách.'],
 tips=['Mẹo: lưu sẵn các câu lệnh vào ghi chú điện thoại, khách nhắn là mở ra dùng ngay.',
       'Trước khi bấm gửi cho khách:',
       'Đọc lại bản dịch: nhờ AI dịch ngược sang tiếng Việt để xem ý có đúng không, nhất là giá, giờ hẹn, địa chỉ.',
       'Kiểm giá và đơn vị tiền tệ: 120.000 VND (ví dụ) khác hẳn 120 USD. Ghi rõ VND hay USD, kiểm cả dấu chấm, dấu phẩy.',
       'Không đưa thông tin riêng của khách vào AI: số điện thoại, địa chỉ, số tài khoản, ảnh giấy tờ. Thay bằng [tên khách], [địa chỉ] rồi tự điền lại.',
       'Giữ giọng của tiệm: lưu một câu lệnh có sẵn tên tiệm và cách xưng hô để lần nào trả lời cũng đồng đều.',
       'Bạn quyết, AI viết: giá, chính sách, giờ mở cửa do tiệm quyết định, AI chỉ giúp viết lại cho dễ hiểu.'],
 close='Lưu bài này lại, lần tới khách nước ngoài nhắn tin là mở ra dùng ngay.'))

V.append(dict(bai=23, canva='DAHfL7XiuiU', slug='kenh-giau-mat-ban-hang',
 cta='Comment PLAN để nhận bộ hướng dẫn xây kênh chi tiết nha.',
 hook=('GIẤU MẶT\nVẪN XÂY KÊNH BÁN HÀNG', '7 dạng kênh bán online\ncho người hướng nội', 'hướng nội', None),
 groups=[G('7 dạng kênh giấu mặt', '''Quay cận tay làm sản phẩm
Video chữ trên màn hình
Lồng tiếng kể chuyện
Quay góc tiệm và hậu trường
Trước và sau
Review đập hộp, cận sản phẩm
Quay màn hình hoặc slide hướng dẫn'''),
 G('Không thấy mặt, làm sao khách vẫn tin?', '''Giọng thật, lặp lại
Dấu nhận diện quen thuộc
Một góc quay cố định
Nhận xét thật của khách
Thông tin rõ ràng''')],
 labels=['DẠNG', 'ĐỂ KHÁCH TIN'], pd=[4, 3.5],
 outro=('Không lộ mặt', 'vẫn bán được', 'vẫn bán được'),
 intro='Giấu mặt vẫn xây kênh bán hàng: 7 dạng kênh bán online cho người hướng nội.',
 tips=['Mẹo nhỏ: quay dư vài giây ở đầu và cuối mỗi cảnh, lúc ghép video sẽ dễ cắt cho mượt hơn.',
       'Mẹo nhỏ: giọng không cần hay, chỉ cần rõ ràng và tự nhiên như đang tư vấn cho một khách quen.',
       'Mẹo nhỏ: hai dạng này hợp nhất với sản phẩm có màu sắc, chất liệu hoặc kết quả nhìn thấy rõ bằng mắt.',
       'Đừng làm cả 7: chọn vài dạng (ví dụ 2 đến 3) hợp với sản phẩm và thời gian của bạn, làm đều trước đã.',
       'Lỗi hay gặp ở kênh giấu mặt: video không có giọng nào; mỗi video một kiểu; chỉ đăng ảnh sản phẩm.',
       'Mẹo nhỏ: đặt vài video gần nhất cạnh nhau, nếu khách nhìn là biết của cùng một tiệm thì bạn đang làm đúng.',
       'Tóm lại: Chọn vài dạng giấu mặt hợp với tiệm, giữ giọng, góc quay và dấu nhận diện lặp lại, thêm câu chuyện thật để khách tin bạn.',
       '♥ Giọng thật, góc quay quen', '♥ Dấu nhận diện lặp lại', '♥ Câu chuyện thật mỗi bài'],
 close=None))

V.append(dict(bai=24, canva='DAHfL-VkJBI', slug='30-cach-viet-bai-uu-dai-tet',
 cta='Comment PLAN để nhận bộ hướng dẫn xây kênh chi tiết nha.',
 hook=('30 CÁCH VIẾT BÀI\nƯU ĐÃI TẾT', 'khách nghe ưng ngay', 'ưng ngay', '5 công thức: 4U, FOMO thật, BAB, PAS, AIDA'),
 groups=[G('5 nhóm công thức', '''Nhóm 1 · 4U → Mở đầu bằng lợi ích
Nhóm 2 · FOMO thật → Hạn chót, số lượng có thật
Nhóm 3 · BAB → Kể chuyện trước và sau
Nhóm 4 · PAS → Gọi tên nỗi lo, đưa cách giải
Nhóm 5 · AIDA → Quà, combo, lời mời rõ ràng'''),
 G('Soát bài với 3 câu hỏi', '''Có thật không?
Rõ hạn không?
Khách hiểu ngay không?''')],
 labels=['NHÓM', 'SOÁT BÀI'], wrap=True, pd=[4.5, 3],
 outro=('Ưu đãi Tết bán tốt', 'khi khách tin tiệm', 'khách tin'),
 intro='30 cách viết bài ưu đãi Tết, khách nghe ưng ngay. Bên trong: 30 mẫu câu dùng được liền; 5 công thức: 4U, FOMO thật, BAB, PAS, AIDA; ví dụ cho tiệm bánh, hoa, spa, nail, thời trang, mỹ phẩm, cà phê, đồ handmade.',
 tips=['Quy tắc vàng: Hạn chót, số lượng, quà tặng: chỉ ghi khi tiệm có thật. Hết hạn là dừng thật, hết suất là báo hết thật, quà thì ghi rõ là quà gì.',
       'Nên làm khi: tiệm có sản phẩm hợp mùa Tết và đủ hàng để giao; đã tính chi phí, ưu đãi xong vẫn còn lãi; có người trả lời tin nhắn và giao đúng hẹn trong những ngày cao điểm.',
       'Chưa nên làm khi: chưa chắc nguồn hàng; giảm giá chỉ vì thấy tiệm bên cạnh giảm; phải nâng giá gốc lên rồi mới ghi "giảm".',
       'Trước khi bấm đăng, soát bài với 3 câu hỏi:',
       'Có thật không? Hạn chót, số lượng, quà tặng, ảnh trước và sau đều đúng với tiệm.',
       'Rõ hạn không? Khách biết ưu đãi bắt đầu, kết thúc khi nào và áp dụng cho đơn nào.',
       'Khách hiểu ngay không? Đọc một lần là biết được gì, giá bao nhiêu, nhắn đặt thế nào.'],
 close='Ưu đãi Tết bán tốt khi khách tin tiệm. Chọn 1 công thức, điền [chỗ trống] bằng thông tin thật của tiệm rồi hãy đăng. Lưu lại để dùng dần cả mùa Tết nha.'))

V.append(dict(bai=25, canva='DAHfLwijhDM', slug='10-y-tuong-video-dang-ca-nam',
 cta='Comment PLAN để nhận bộ hướng dẫn xây kênh chi tiết nha.',
 hook=('ĐĂNG CẢ NĂM\nKHÔNG BÍ BÀI', '10 ý tưởng video cho shop', '10 ý tưởng', 'Dễ áp dụng cho mọi ngách'),
 groups=[G('10 ý tưởng video', '''Một ngày ở tiệm
Trước và sau
Trả lời câu khách hay hỏi
Món bán chạy nhất và vì sao
Hậu trường chuẩn bị đơn
Mẹo dùng hoặc bảo quản
So sánh 2 lựa chọn
Câu chuyện khách quen
Sai lầm khách hay gặp
Theo mùa và dịp lễ'''),
 G('Biến 10 ý thành 52 tuần', '''Xoay vòng
Đổi sản phẩm
Đổi mùa
Đổi khách
Ghi lại ý được hỏi nhiều''')],
 labels=['Ý TƯỞNG', '52 TUẦN'], pd=[4, 3],
 outro=('Không cạn ý,', 'chỉ cần đổi cách kể', 'đổi cách kể'),
 intro='Đăng cả năm không bí bài: 10 ý tưởng video cho shop, dễ áp dụng cho mọi ngách.',
 summary=['Biến 10 ý thành 52 tuần đăng bài:', 'Xoay vòng: Mỗi tuần chọn 1 đến 2 ý trong danh sách, làm hết 10 ý thì quay lại từ đầu.', 'Đổi sản phẩm: Cùng một ý nhưng mỗi lần làm với một món hoặc một dịch vụ khác của tiệm.', 'Đổi mùa: Mẹo mùa nóng khác mùa mưa, ngày lễ khác ngày thường, nên mỗi mùa lại có video mới.', 'Đổi khách: Cùng một món, kể cho khách đi làm, khách mua tặng, khách lần đầu ghé, mỗi nhóm một góc nhìn.', 'Ghi lại ý được hỏi nhiều: Video nào nhiều người bình luận hay hỏi thêm thì ghi lại và làm tiếp phần 2.'],
 tips=['Ví dụ: 10 ý, mỗi ý đổi 5 kiểu (sản phẩm, mùa, khách, góc quay, câu mở đầu) là đã có khoảng 50 video, gần đủ mỗi tuần một video cả năm.',
       'Tóm lại: Không cạn ý, chỉ cần đổi cách kể. Giữ 10 ý tưởng này, xoay vòng và đổi sản phẩm, đổi mùa, đổi khách là tiệm có video đều đặn cả năm.'],
 close='Lưu bài này lại, tuần nào bí ý thì mở ra xem nha.'))

V.append(dict(bai=26, canva='DAHfL7XtdxI', slug='ai-viet-bao-cao-tuan',
 cta='Comment PLAN để nhận bộ hướng dẫn xây kênh chi tiết nha.',
 hook=('ĐỂ AI VIẾT\nBÁO CÁO TUẦN', '5 câu lệnh mẫu\ncho chủ sốp', '5 câu lệnh', 'Doanh thu · Đơn hàng · Tuần sau'),
 groups=[G('5 câu lệnh mẫu', '''Tóm doanh thu và số đơn trong tuần
Món bán chạy và món đứng yên
Câu khách hỏi nhiều nhất thành ý tưởng bài
Việc còn dở cần làm tiếp
Danh sách việc tuần sau theo ưu tiên'''),
 G('Mỗi cuối tuần chỉ cần 3 bước', '''Dán ghi chú bán hàng, đã xoá thông tin khách
Dùng lần lượt 5 câu lệnh mẫu
Nhận báo cáo tuần và việc tuần sau''')],
 labels=['CÂU LỆNH', '3 BƯỚC'], wrap=True, pd=[4, 3],
 outro=('Mỗi cuối tuần', 'chỉ cần 3 bước', '3 bước'),
 intro='Để AI viết báo cáo tuần: 5 câu lệnh mẫu cho chủ sốp. Mỗi cuối tuần dán ghi chú bán hàng vào, AI tóm giúp doanh thu, đơn hàng và việc cần làm tuần sau.',
 summary=['Báo cáo tuần trong 3 bước:', '1. Dán ghi chú bán hàng của tuần, đã xoá thông tin khách.', '2. Dùng lần lượt 5 câu lệnh mẫu, điền vào [chỗ trống].', '3. Nhận báo cáo tuần và danh sách việc tuần sau.'],
 tips=['Mẹo: Chọn một giờ cố định, ví dụ tối Chủ nhật, để làm báo cáo mỗi tuần cho thành thói quen.',
       'Mẹo: Dán thêm số liệu tuần trước để AI so sánh tuần này tăng hay giảm.',
       'Mẹo: Ghi thêm size, màu hoặc vị vào danh sách để AI chỉ ra loại nào hết nhanh nhất.',
       'Mẹo: Câu nào khách hỏi nhiều, trả lời bằng một bài ghim đầu trang cho khách tự xem.',
       'Mẹo: Shop mỹ phẩm ghi thêm hạn sử dụng vào ghi chú để AI nhắc lô hàng sắp hết hạn.',
       'Mẹo: Hỏi cả 5 câu lệnh trong cùng một cuộc trò chuyện để AI nhớ số liệu ở các bước trước.',
       'Nhớ nha: AI có thể tính nhầm. Luôn so con số AI đưa ra với sổ sách, bảng đơn thật trước khi quyết định nhập hàng hay chi tiền.'],
 close=None))

V.append(dict(bai=27, canva='DAHfLw85w6Q', slug='nghi-tet-van-co-bai',
 cta='Comment PLAN để nhận bộ hướng dẫn xây kênh chi tiết nha.',
 hook=('NGHỈ TẾT\nVẪN CÓ BÀI', 'quay trước, đăng sau', 'đăng sau', 'Lịch đăng soạn sẵn để nghỉ Tết thật'),
 groups=[G('3 bước soạn trước', '''Chọn số bài và loại bài cho kỳ nghỉ
Quay gộp 1 đến 2 buổi trước Tết
Viết sẵn caption, hẹn giờ đăng'''),
 G('Lịch mẫu kỳ nghỉ', '''Trước Tết 2 ngày → Lịch nghỉ, ngày giao cuối
Trước Tết 1 ngày → Hậu trường dọn tiệm
Mùng 1 → Lời chúc Tết từ tiệm
Mùng 2 → Cảm ơn khách cả năm
Mùng 3 → Mẹo dùng sản phẩm dịp Tết
Mùng 4 → Khoảnh khắc đẹp của tiệm
Mùng 5 → Nhắc lịch mở cửa lại
Ngày mở lại → Chào năm mới, mời khách ghé''')],
 labels=['3 BƯỚC', 'LỊCH MẪU'], pd=[3, 4.5],
 outro=('Quay trước, viết trước,', 'hẹn giờ trước', 'hẹn giờ'),
 intro='Nghỉ Tết vẫn có bài: quay trước, đăng sau. Lịch đăng soạn sẵn để nghỉ Tết thật mà kênh vẫn đều bài.',
 summary=['Vì sao nên soạn trước: khách rảnh lướt mạng, chủ tiệm bận nhất năm.', 'Bước 1: Chọn số bài và loại bài cho kỳ nghỉ.', 'Bước 2: Quay gộp 1 đến 2 buổi trước Tết.', 'Bước 3: Viết sẵn caption, hẹn giờ đăng từng bài.'],
 tips=['Mẹo nhỏ: chọn một câu chốt chung cho cả loạt bài, ví dụ lời chúc riêng của tiệm, để kênh nhìn liền mạch suốt kỳ nghỉ.',
       'Mẹo nhỏ: quay dư vài cảnh phụ như cận tay, cận sản phẩm, toàn cảnh tiệm. Cảnh phụ ghép vào bài nào cũng hợp.',
       'Đây là lịch ví dụ, bạn đổi theo ngày nghỉ thật của tiệm mình nha.',
       'Lưu ý: Ghi rõ lịch nghỉ và ngày giao hàng cuối. Soạn sẵn câu trả lời tin nhắn cho ngày nghỉ. Không hứa giao trong ngày nghỉ.',
       'Mẹo nhỏ: để bài lịch nghỉ ở chỗ dễ thấy nhất trên kênh, khách ghé vào là biết ngay tiệm nghỉ tới hôm nào.',
       'Tóm lại: Soạn xong lịch đăng trước Tết để tiệm được nghỉ thật mà kênh vẫn đều bài.'],
 close='Lưu lại để soạn trước Tết nha.'))

V.append(dict(bai=28, canva='DAHfL1MDTeU', slug='ke-chuyen-mua-tet',
 cta='Comment PLAN để nhận bộ hướng dẫn xây kênh chi tiết nha.',
 hook=('KỂ CHUYỆN\nBÁN HÀNG MÙA TẾT', '10 ý tưởng video\ncho tiệm nhỏ trước Tết', '10 ý tưởng', None),
 groups=[G('Mở màn và phía sau quầy', '''Đơn hàng Tết đầu tiên của năm
Khách quen quay lại mỗi Tết
Làm hỏng rồi làm lại kịp Tết
Tết đầu tiên mở tiệm'''),
 G('Đơn có chuyện, con người', '''Món quà gửi người thân ở xa
Đêm cuối năm chạy đơn
Điều tiệm học được trong năm
Người phía sau tiệm'''),
 G('Khép năm cũ, mở năm mới', '''Lời cảm ơn gửi khách
Ngày dọn tiệm và mở cửa lại''')],
 numbering=[1, 5, 9], pd=[3.5, 3.5, 3],
 outro=('Tết này,', 'tiệm kể chuyện gì?', 'kể chuyện gì'),
 intro='Kể chuyện bán hàng mùa Tết: 10 ý tưởng video kể chuyện cho tiệm nhỏ trước Tết, ví dụ cho tiệm bánh, tiệm hoa, spa, nail, thời trang, cà phê, đồ handmade.',
 tips=['Mẹo kể cho ấm:', 'Kể chuyện thật: Chỉ kể điều đã thật sự xảy ra ở tiệm. Chuyện nhỏ mà thật vẫn chạm hơn chuyện lớn mà dựng.',
       'Quay chi tiết nhỏ: Tiếng giấy gói sột soạt, mùi bánh mới ra lò, đôi tay đang cắm hoa hay sơn móng. Người xem như đang đứng trong tiệm.',
       'Xin phép và che thông tin: Hỏi khách trước khi quay hay nhắc tới. Che tên, số điện thoại, địa chỉ trên đơn hàng và tin nhắn.',
       'Kết bằng lời cảm ơn: Khép video bằng một câu cảm ơn thay vì chốt đơn. Khách nhớ cảm giác ấm áp và tự tìm tới tiệm.'],
 close='Tóm lại: chọn một ý tưởng, kể bằng chuyện thật và chi tiết nhỏ, rồi kết bằng lời cảm ơn. Khách sẽ nhớ tiệm lâu hơn một mùa Tết.'))

V.append(dict(bai=29, canva='DAHfLzdyEMA', slug='6-mau-bai-tong-ket-nam',
 cta='Comment PLAN để nhận bộ hướng dẫn xây kênh chi tiết nha.',
 hook=('6 MẪU BÀI\nTỔNG KẾT NĂM', 'cách siêu tốt\nđể khách nhớ sốp', 'khách nhớ', None),
 groups=split(G('6 mẫu bài tổng kết năm', '''Một năm nhìn lại: 3 điều tiệm làm được
Điều mình học được từ khách
Lần làm sai và cách tiệm đã sửa
Cảm ơn những người phía sau tiệm
Món được yêu thích nhất năm
Điều tiệm muốn làm tốt hơn năm tới'''), 3),
 wrap=True, pd=[3, 3],
 outro=('Chọn 1 mẫu', 'và viết ngay', 'viết ngay'),
 intro='6 mẫu bài tổng kết năm, cách siêu tốt để khách nhớ sốp.',
 summary=['3 nguyên tắc khi viết:', '1. Kể thật, không tô vẽ cho đẹp.', '2. Không cần khoe doanh thu hay số đơn nếu bạn không muốn.', '3. Không cần kể chuyện riêng tư, chỉ cần chuyện của tiệm.'],
 tips=['Mẹo: điền xong khung, đọc to một lần và sửa chữ nào nghe chưa giống giọng của bạn.',
       'Mẹo: kể ngắn phần lỗi, kể kỹ phần sửa. Không đổ lỗi cho khách, cho shipper hay cho nhà cung cấp.',
       'Mẹo: hỏi ý người đó trước khi nêu tên hay đăng ảnh của họ. Có thể cảm ơn cả gia đình, bạn bè hay nhà cung cấp.',
       'Mẹo: chọn 1 mẫu, viết trong 15 phút, đăng kèm ảnh thật của tiệm. Viết như đang kể cho một khách quen nghe.'],
 close='Lưu bài này lại, cuối năm mở ra là có sẵn khung để viết.'))

V.append(dict(bai=30, canva='DAHfLy1-WQ4', slug='lo-trinh-xay-kenh-sau-tet',
 cta='Comment PLAN để nhận bộ hướng dẫn xây kênh chi tiết nha.',
 hook=('LỘ TRÌNH\nXÂY KÊNH SAU TẾT', '4 bước đơn giản, dễ làm', '4 bước', 'siêu dễ áp dụng'),
 groups=[G('4 bước', '''Mùng 6–10 → Báo mở cửa lại, cảm ơn khách
Tuần 2 → Nhìn lại số Tết, chọn 3 trụ
Tuần 3 → Lên lịch tháng, quay gộp 1 buổi
Cuối tháng Giêng → Kéo khách quay lại'''),
 G('10 việc tuần đầu mở cửa', '''Cập nhật giờ mở cửa trên trang và bản đồ
Đổi ảnh bìa mới cho năm mới
Trả lời hết tin nhắn tồn dịp Tết
Đăng bài báo mở cửa lại
Ghim bài mở cửa lên đầu trang'''),
 G('10 việc tuần đầu mở cửa', '''Đăng tin ngắn hậu trường ngày đầu
Cảm ơn khách đã ủng hộ mùa Tết
Kiểm tra hàng, cập nhật món còn, món hết
Gom ảnh, video Tết vào một thư mục
Ghi lại những câu khách hỏi nhiều nhất''')],
 labels=['4 BƯỚC', '01–05', '06–10'], numbering=[1, 1, 6], wrap=True, pd=[3.5, 3.5, 3.5],
 outro=('Mở cửa lại, nhìn lại số,', 'lên lịch, kéo khách quay lại', 'kéo khách'),
 intro='Lộ trình xây kênh sau Tết: 4 bước đơn giản, dễ làm, siêu dễ áp dụng.',
 summary=['Tuần đầu sau Tết là lúc khách tìm lại tiệm. Kênh im lặng lúc này, khách dễ nghĩ tiệm vẫn còn nghỉ.',
          'Bước 1 · Mùng 6 đến mùng 10: Báo mở cửa lại và cảm ơn khách.',
          'Bước 2 · Tuần thứ hai: Nhìn lại số mùa Tết, chọn 3 trụ nội dung.',
          'Bước 3 · Tuần thứ ba: Lên lịch tháng mới, quay gộp một buổi.',
          'Bước 4 · Cuối tháng Giêng: Một hoạt động kéo khách quay lại.'],
 tips=['Ghim bài mở cửa lên đầu trang và cập nhật giờ mở cửa ở phần giới thiệu để khách khỏi phải hỏi lại.',
       'Chỉ đăng ưu đãi khi tiệm thật sự áp dụng, ghi rõ điều kiện và thời hạn để khách tin.',
       'Chụp lại checklist 10 việc tuần đầu mở cửa để tick dần từng việc nha.'],
 close='Lưu lại làm theo nha.'))

# ---------- Clip, màu, kiểu dòng (mỗi video 1 clip riêng, không dùng 1112_V15 của #54) ----------
NUM = {1: 55}; NUM.update({b: b + 53 for b in range(3, 31)})
CLIPS = {  # bài: (tên file trên Drive, file tải về work/src2)
 1: ('1112_V01.mov', 'V01.mov'), 3: ('1206(9).mov', 'c1206_9.mov'), 4: ('0922.mov', 'c0922.mov'),
 5: ('1112_V02.mov', 'V02.mov'), 6: ('1206.mov', 'c1206_0.mov'), 7: ('1206(1).mov', 'c1206_1.mov'),
 8: ('1112_V03.mov', 'V03.mov'), 9: ('1206(2).mov', 'c1206_2.mov'), 10: ('1206(3).mov', 'c1206_3.mov'),
 11: ('1206(4).mov', 'c1206_4.mov'), 12: ('1112_V04.mov', 'V04.mov'), 13: ('1206(5).mov', 'c1206_5.mov'),
 14: ('1206(6).mov', 'c1206_6.mov'), 15: ('1112_V11.mov', 'V11.mov'), 16: ('1206(7).mov', 'c1206_7.mov'),
 17: ('1206(8).mov', 'c1206_8.mov'), 18: ('1 (1).mov', 'm1.mov'), 19: ('2 (1).mov', 'm2.mov'),
 20: ('3 (1).mov', 'm3.mov'), 21: ('1.mov', 'n01.mov'), 22: ('2.mov', 'n02.mov'), 23: ('3.mov', 'n03.mov'),
 24: ('5.mov', 'n05.mov'), 25: ('6.mov', 'n06.mov'), 26: ('7.mov', 'n07.mov'), 27: ('8.mov', 'n08.mov'),
 28: ('9.mov', 'n09.mov'), 29: ('10.mov', 'n10.mov'), 30: ('11.mov', 'n11.mov')}
PALS = [  # (tên, ink, p1, p2, acc, acc2)
 ('Hồng sữa', (92, 30, 52), (255, 244, 246), (252, 220, 228), (226, 92, 130), (255, 214, 102)),
 ('Xanh biển cát', (20, 48, 74), (246, 242, 230), (214, 232, 242), (38, 110, 170), (255, 190, 90)),
 ('Cam đất', (74, 36, 20), (252, 244, 232), (246, 222, 196), (214, 98, 44), (120, 170, 120)),
 ('Tím khoai', (52, 30, 78), (248, 244, 252), (228, 218, 246), (128, 82, 190), (255, 206, 110)),
 ('Đỏ Tết', (90, 16, 16), (255, 246, 232), (252, 226, 206), (200, 36, 36), (255, 196, 60)),
 ('Xanh bạc hà', (18, 64, 56), (242, 252, 248), (208, 240, 230), (34, 150, 124), (255, 160, 140)),
 ('Vàng mù tạt', (64, 48, 10), (255, 250, 236), (250, 236, 190), (214, 160, 20), (90, 140, 200)),
 ('Nâu cà phê', (56, 36, 26), (250, 244, 236), (234, 220, 204), (140, 92, 60), (240, 150, 120)),
 ('Xanh rêu chanh', (36, 56, 20), (248, 252, 236), (228, 242, 196), (110, 160, 40), (255, 140, 100)),
 ('Đen hồng neon', (24, 24, 30), (250, 248, 250), (240, 232, 240), (236, 60, 130), (120, 230, 200)),
 ('Xanh navy đỏ', (18, 30, 60), (246, 246, 250), (222, 228, 244), (40, 60, 140), (230, 70, 70)),
 ('Đào cam', (80, 40, 30), (255, 246, 240), (255, 226, 210), (240, 120, 90), (100, 160, 170)),
]
STYLES = ['note', 'box', 'stamp', 'calendar', 'swatch', 'lens', 'circle']
EMO = [('writing-hand', 'bookmark'), ('light-bulb', 'pencil'), ('memo', 'check-mark-button'), ('spiral-calendar', 'bookmark'),
       ('speech-balloon', 'megaphone'), ('magnifying-glass-tilted-left', 'light-bulb'), ('shopping-bags', 'bookmark'),
       ('movie-camera', 'check-mark-button'), ('thought-balloon', 'pencil'), ('open-book', 'bookmark')]
LOWFACE = {'IMG1427.mov', 'IMG1428.mov', 'IMG1429.mov', 'IMG1430.mov', 'IMG1431.mov'}

def lc(s): return s[0].lower() + s[1:] if len(s) > 1 and s[1].islower() and s[0] != s[0].lower() else s
def caption(v):
    L = [v['intro'], '']
    seen = []
    for t, it in v['groups']:
        for e in seen:
            if e[0] == t: e[1].extend(it); break
        else: seen.append([t, list(it)])
    for i, (t, it) in enumerate(seen, 1): L.append(f"{i}. {t}: " + ', '.join(lc(x) for x in it) + '.')
    if v.get('summary'): L += [''] + v['summary']
    if v.get('tips'): L += [''] + [x for t in v['tips'] for x in (t, '')][:-1]
    if v.get('close'): L += ['', v['close']]
    L += ['', v.get('cta', CTA)]
    return '\n'.join(L)

def fmt(x): return (f'{x:.2f}'.rstrip('0').rstrip('.')).replace('.', ',')

def build(v, idx):
    b = v['bai']; n = NUM[b]; d = f"{HERE}/{n}-{v['slug']}"; os.makedirs(d, exist_ok=True)
    gs = v['groups']; numb = v.get('numbering') or []
    pal = PALS[idx % len(PALS)]; name, ink, p1, p2, a, a2 = pal
    style = STYLES[idx % len(STYLES)]; emojis = EMO[idx % len(EMO)]
    maxr = max(len(g[1]) for g in gs)
    wrap = v.get('wrap', False) or max(len(x) for g in gs for x in g[1]) > 46
    pd = v.get('pd') or [4.0 if len(g[1]) >= 7 else 3.5 if len(g[1]) == 6 else 3.0 for g in gs]
    labels = v.get('labels')
    pages = []; k = 1
    for i, (t, it) in enumerate(gs):
        if i < len(numb): k = numb[i]
        lab = labels[i] if labels else f'{k:02d}–{k + len(it) - 1:02d}'
        pages.append((lab, t, [(k + j, x) for j, x in enumerate(it)])); k += len(it)
    big, acc, hl, sub = v['hook']; clipname, clipfile = CLIPS[b]
    t = 3.0
    md = [f"# {n} · {big.replace(chr(10), ' ')}: {acc.replace(chr(10), ' ')}",
          f"**Nguồn:** carousel Canva bài {b} ({v['canva']}) · **Style:** {name} / {style} · **Clip:** {clipname}", '',
          '## Quay gì', f"Clip {clipname} trên Drive (đã dùng ở video cũ, lần đầu dùng trong loạt carousel). Chữ đặt nửa dưới khung.", '',
          '## Nội dung theo mốc giây', '', '### 0–3s HOOK (hiện đủ ngay từ khung 0)', '',
          f"- Dòng lớn (IN HOA): {big.replace(chr(10), ' ')}",
          f"- Dòng nhấn (nghiêng): {acc.replace(chr(10), ' ')}   ← chữ được tô nổi: \"{hl}\"",
          f"- Dòng phụ: {sub or '(không)'}", '']
    for i, (lab, title, items) in enumerate(pages):
        md += [f"### {fmt(t)}–{fmt(t + pd[i])}s THÂN — Trang {i + 1}: {title} [{lab}]", '']
        md += [f"- **{kk}.** {x}" for kk, x in items] + ['']; t += pd[i]
    l1, l2, ohl = v['outro']; dur = t + 2.5
    md += [f"### {fmt(t)}–{fmt(dur)}s CHỐT", '', f"- Câu chốt: {l1} {l2}   ← chữ tô nổi: \"{ohl}\"", f"- CTA: {v.get('cta', CTA)}", '',
           f"**Tổng thời lượng: ~{fmt(dur)} s**", '', '## Caption đăng', '', caption(v), '', '## Nguồn / kiểm tra',
           f"- Chữ y hệt carousel Canva bài {b} (đọc 30/12). Video hiện tiêu đề từng ý; phần giải thích, ví dụ, mẹo đưa vào caption, giữ nguyên câu chữ. Không hashtag.",
           f"- {sum(len(p[2]) for p in pages)} dòng, {len(pages)} trang; thời lượng trang {', '.join(fmt(x) for x in pd)} s (≥ 0,4 s/dòng)."]
    open(d + '/noi-dung.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    C = dict(text=ink, badge=[a, ink], badge_fg=p1, accent=a)
    TH = dict(hookA=p1, hookA_fg=ink, hookA_tape=a2, hookB=a, hookB_fg=p1, hookB_hl=ink, sub=a2, sub_fg=ink, label_bg=ink, label_fg=a2,
              label_sh=a, title_fg=ink, tape=[a2, a], out=p1, out_fg=ink, out_hl=a2, doodle=a, dots=ink)
    rowh = (140, 160) if wrap else (100, 120) if maxr >= 10 else (106, 126) if maxr >= 7 else (112, 134)
    two = '\n' in acc
    hook_y = v.get('hook_y') or ([1560, 1930, 2190] if clipfile in LOWFACE else [1420, 1800, 2130] if two else [1450, 1790, 2010])
    code = f'''# Video {n} — carousel bài {b} → video. Cấu hình ở projects/carousel_vids.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
prepare, draw_row = rowstyles.make({style!r}, {C!r}{', wrap=True' if wrap else ''})
PAGES = {pages!r}
run(dict(num={n}, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur={dur}, page_durs={pd}, rstep={0.1 if maxr >= 10 else 0.12}, rowh={rowh},
         page_low=True, hook_y={hook_y}, big_size=140,
         theme={TH!r}, styles={[(p1, 'plain'), (p2, 'plain')]!r},
         hook=({big!r}, {acc!r}, {hl!r}, {sub!r}),
         outro={v['outro']!r}, emojis={emojis!r},
         pages=PAGES, prepare=prepare, draw_row=draw_row))
'''
    open(d + '/compose.py', 'w', encoding='utf-8').write(code)
    open(d + '/clip.txt', 'w').write(clipfile + '\n')
    return n, d, dur, clipfile

if __name__ == '__main__':
    assert len({c[1] for c in CLIPS.values()}) == len(CLIPS) == len(V)
    for i, v in enumerate(V):
        if len(sys.argv) < 2 or str(NUM[v['bai']]) in sys.argv[1:]: print(*build(v, i))
