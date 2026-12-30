# Đợt 15/12 (#40–53): nội dung + cấu hình dựng. Chạy file này để (tạo lại) noi-dung.md + compose.py từng video.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
CTA = 'Comment "AI" hoặc "FILE", tui gửi các sốp tài liệu miễn phí.'

def G(title, s): return (title, [x.strip() for x in s.strip().split('\n') if x.strip()])

V = []
# ---------------------------------------------------------------- N1
V.append(dict(num=40, slug='100-y-tuong-shop-quan-ao', clip='V01', name='Ổ cherry', style='note',
 pal=((74,20,30),(255,246,236),(250,215,215),(200,40,60),(255,205,90)), emojis=('shopping-bags','bookmark'),
 hook=('100 Ý TƯỞNG CONTENT\nSHOP QUẦN ÁO','đăng cả năm không cạn ý','cả năm','10 nhóm × 10 ý · lưu lại dùng dần'),
 outro=('100 ý, mỗi tuần 2 bài,','đủ đăng cả năm','cả năm'),
 groups=[G('Giới thiệu sản phẩm','''Thử 1 áo, phối 3 kiểu
Mở hộp hàng mới về
Cận cảnh chất vải, đường may
So sánh 2 màu cùng mẫu
Áo này hợp dáng người nào
3 cách mặc 1 chân váy
Hàng sắp hết, còn mấy size
Mẫu bán chạy nhất tuần
Món dưới 200k đáng mua
Trước và sau khi là ủi'''),
 G('Phối đồ','''Phối đồ đi làm cả tuần
Phối đồ đi cà phê cuối tuần
1 áo trắng, 5 cách phối
Phối đồ cho người thấp
Phối đồ che bụng
Phối màu không bao giờ sai
Đồ đi đám cưới không lố
Đồ du lịch gọn 1 vali
Phối đồ theo thời tiết hôm nay
Lên đồ theo trend đang hot'''),
 G('Kiến thức','''Chọn size không cần thử
Phân biệt các loại vải
Giặt đồ len không bị xù
Giữ đồ trắng luôn trắng
Chọn quần jeans theo dáng
Màu hợp với da ngăm
Gấp đồ gọn tủ
Đọc nhãn mác quần áo
Đồ nào không nên sấy
Tủ đồ tối giản 20 món'''),
 G('Hậu trường','''Một ngày đi lấy hàng
Đóng gói đơn hàng
Chụp ảnh sản phẩm tại nhà
Soạn hàng mùa sale
Kệ hàng trước giờ mở cửa
Chọn mẫu cho đợt hàng mới
Đếm đơn cuối ngày
Góc làm việc của shop
Sửa đồ trước khi giao
Nhãn, túi, thiệp của shop'''),
 G('Khách hàng','''Khách thử đồ và nhận xét
Ảnh khách gửi sau khi mặc
Đọc tin nhắn khen của khách
Trả lời câu khách hay hỏi
Khách quen quay lại lần thứ 5
Phối đồ theo yêu cầu khách
Khách hỏi size, shop tư vấn
Chuyện vui với khách
Biến đánh giá thành video
Cảm ơn khách cuối tháng'''),
 G('Bán hàng','''Mã giảm giá chỉ 24 giờ
Đồng giá cuối tuần
Combo áo + quần
Mua 2 tặng 1 phụ kiện
Đếm ngược mở bán mẫu mới
Hàng đặt trước, giao sau
Quà cho đơn đầu tiên
Xả hàng tồn, nói rõ lý do
Chính sách đổi trả rõ ràng
Giao trong ngày nội thành'''),
 G('Câu chuyện','''Lý do mở shop
Đơn hàng đầu tiên
Lần nhập phải hàng lỗi
Mẫu tưởng ế lại bán chạy
Một ngày bán được 0 đơn
Bài học sau 1 năm bán hàng
Người đứng sau shop
Ước mơ có cửa hàng riêng
Shop 1 năm trước và bây giờ
Lời nhắn gửi khách quen'''),
 G('Mùa vụ, dịp lễ','''Đồ Tết cho cả nhà
Đồ đi chơi Noel
Áo dài mùa Tết
Đồ đi biển mùa hè
Đồ tựu trường
Quà 8/3, 20/10
Đồ ấm mùa đông
Đồ đi chùa đầu năm
Đồ đôi ngày Valentine
Sale cuối năm'''),
 G('Tương tác','''Chọn A hay B
Đoán giá món đồ
Bình chọn mẫu nhập tiếp
Thử thách 1 tuần không mua đồ
Khách đặt tên cho mẫu mới
Hỏi size ngay dưới bình luận
Mini game tặng áo
Món nào đáng tiền nhất
Chấm điểm bộ đồ
Kể món bạn mặc nhiều nhất'''),
 G('Xu hướng','''Màu đang được tìm nhiều
Trend biến hình 1 giây
Âm thanh đang hot + phối đồ
Phối đồ cũ theo trend mới
Thử đồ theo phong cách phim
Phong cách Hàn, Nhật, Âu
Đồ công sở kiểu mới
Đồ thể thao mặc đi chơi
Phụ kiện nhỏ đổi cả bộ
Trend nào không nên chạy theo''')],
 caption='''Mở shop quần áo được vài tháng, đăng hết mẫu mới, hết ảnh khách, rồi tới một tối ngồi nhìn trang mà không biết mai đăng gì. Đăng lại ảnh cũ thì ngại, không đăng thì trang nguội.

Tui gom 100 ý tưởng content cho shop quần áo, chia 10 nhóm: giới thiệu sản phẩm, phối đồ, kiến thức, hậu trường, khách hàng, bán hàng, câu chuyện, mùa lễ, tương tác, xu hướng.

Mẹo nhỏ không kịp ghi trong video: mỗi tuần lấy 1 nhóm bán hàng và 1 nhóm không bán hàng. Trang có cả chuyện lẫn hàng thì khách đọc lâu hơn, không thấy bị chào hàng liên tục.

Shop nhỏ không thiếu hàng để bán, chỉ thiếu lý do để khách dừng lại xem. Các sốp lưu ý thêm:

1. Ý nào cũng quay được bằng điện thoại, không cần lộ mặt.
2. Một ý có thể làm cả video lẫn ảnh, đừng dùng 1 lần rồi bỏ.
3. Nhóm "Khách hàng" phải hỏi khách trước khi đăng ảnh, tin nhắn.
4. Ghi lại ý nào có nhiều bình luận để làm phần 2.

Lưu lại, tuần này chọn 2 ý làm thử.

''' + CTA + '''

#shopquanao #ytuongcontent #banhangonline #xaykenh #lamcontent''',
 source='Trục "100 ý tưởng content các ngành" chủ kênh chốt 15/12.'))

# ---------------------------------------------------------------- K1
V.append(dict(num=41, slug='30-cau-ke-chuyen-ban-hang', clip='V02', name='Ngọc lam', style='circle',
 pal=((16,60,64),(240,250,246),(190,230,222),(20,130,130),(255,214,102)), emojis=('speech-balloon','check-mark-button'),
 hook=('KỂ CHUYỆN BÁN HÀNG','30 câu chuyển từ chuyện\nsang chốt đơn không lộ liễu','chốt đơn','Điền chuyện của bạn vào chỗ ___'),
 outro=('Kể chuyện trước,','chốt đơn nhẹ sau','chốt đơn'),
 groups=[G('Chuyện của khách','''Khách cũng từng giống bạn, cho tới khi ___
Dùng 1 tuần, khách nhắn đúng 1 câu: ___
Khách quay lại lần 3, lần này mua cho mẹ
Câu khách hỏi nhiều nhất: ___
Hôm đó chỉ hỏi giá, giờ là khách quen
Khách bảo "giá mà biết sớm hơn"
Khách đặt làm quà, kèm lời nhắn ___
Khách đã thử ___ chỗ khác trước tui
Khách ở xa, chờ ___ ngày vẫn đặt
Khách chê đúng 1 điểm, tui sửa ngay: ___'''),
 G('Chuyện của mình','''Tui làm món này vì chính tui từng ___
Làm hỏng lần đầu, tui mới hiểu phải ___
Tui đã thử ___ cách, chỉ giữ lại cách này
Tui dùng mỗi ngày nên mới dám bán
Lý do tui không bán rẻ hơn: ___
Tui từng định bỏ món này, cho tới khi ___
Mỗi đợt tui chỉ làm ___ phần, vì ___
Tui sợ nhất khách thất vọng, nên tui ___
Hồi đầu ế, tui đổi đúng 1 thứ: ___
Tui giữ món này suốt ___ năm vì ___'''),
 G('Câu chốt nhẹ','''Bạn cũng đang ___? Món này dành cho bạn
Tuần này tui còn ___ phần
Cần thì nhắn, tui tư vấn trước khi mua
Muốn thử trước thì có gói nhỏ
Đặt hôm nay, ___ tui giao
Không hợp thì đổi, tui chịu phí
Thông tin tui để ở bình luận đầu
Bình luận "CẦN", tui nhắn riêng
Lưu lại, lúc nào cần thì mở ra
Gửi cho người đang cần nghe chuyện này''')],
 caption='''Viết bài bán hàng xong đọc lại, thấy toàn giá, size, ưu đãi. Đăng lên thì người quen thả tim, người lạ lướt qua. Còn kể chuyện thì sợ dài dòng, kể xong lại không biết chuyển sang bán thế nào cho khỏi gượng.

Tui gom 30 câu mẫu chia 3 phần: chuyện của khách, chuyện của mình, câu chốt nhẹ. Các sốp chỉ cần điền chuyện thật vào chỗ trống.

Mẹo nhỏ không kịp ghi trong video: ghép 1 câu ở phần 1 hoặc phần 2 với 1 câu ở phần 3 là đủ một bài ngắn. Đừng dùng cả 3 câu chốt trong cùng 1 bài.

Kể chuyện bán hàng không phải để khách thương, mà để khách thấy mình trong câu chuyện. Các sốp lưu ý thêm:

1. Chỉ kể chuyện thật, có thật mới điền.
2. Chuyện của khách thì hỏi khách trước khi kể.
3. Câu chốt đặt cuối bài, đừng đặt ngay câu đầu.
4. Một bài một câu chuyện, đừng nhồi 3 chuyện.

Lưu lại, viết thử 1 bài tối nay.

''' + CTA + '''

#kechuyen #banhangonline #vietcontent #chotdon #xaykenh''',
 source='Trục "kể chuyện" chủ kênh chốt 15/12. Câu mẫu có chỗ trống, không có số liệu.'))

# ---------------------------------------------------------------- H1
V.append(dict(num=42, slug='huong-noi-30-video-khong-noi', clip='V03', name='Xám xanh cam', style='box',
 pal=((40,48,60),(245,245,240),(214,222,230),(84,104,140),(255,170,90)), emojis=('shushing-face','bookmark'),
 hook=('NGƯỜI HƯỚNG NỘI','30 ý tưởng video\nkhông cần nói một câu','không cần nói','Chỉ cần tay, chữ và cảnh quay'),
 outro=('Không cần nói nhiều,','chỉ cần đăng đều','đăng đều'),
 groups=[G('Quay tay, quay đồ vật','''Một ngày làm việc qua đôi tay
Dọn bàn làm việc
Mở hộp đồ mới mua
Viết kế hoạch tuần lên sổ
Pha đồ uống buổi sáng
Gói quà cho khách
Sắp xếp tủ đồ
Viết chữ đẹp, vẽ nguệch ngoạc
Nấu 1 món trong 60 giây
Chăm cây trong nhà'''),
 G('Chữ trên màn hình','''5 điều tui học được tuần này
Trước và sau 1 năm
Danh sách việc, gạch từng dòng
Nhắn cho chính mình 1 năm trước
Câu khách hay hỏi, trả lời bằng chữ
Mẹo nhanh trong 3 dòng
Đúng hay sai, hiện từng câu
Lịch trình 1 ngày theo giờ
Sách, phim, công cụ nên thử
Lời nhắn cho người mới bắt đầu'''),
 G('Cảnh và màn hình','''Quay màn hình thao tác
Góc làm việc buổi tối
Đường đi làm mỗi sáng
Cảnh mưa + 1 câu suy nghĩ
Tua nhanh 1 buổi làm việc
Bàn trước và sau khi dọn
Lật sổ ghi chép cũ
Món đồ dùng nhiều nhất
Cửa sổ lúc bình minh
Đồng hồ chạy + việc làm được''')],
 caption='''Người hướng nội muốn xây kênh thường kẹt ở đúng một chỗ: bật camera lên là không biết nói gì, nói được vài câu thì thấy giọng mình lạ, quay lại 10 lần rồi tắt máy.

Tui gom 30 ý tưởng video không cần nói câu nào, chia 3 nhóm: quay tay và đồ vật, chữ trên màn hình, cảnh và màn hình điện thoại.

Mẹo nhỏ không kịp ghi trong video: chọn 1 ý ở nhóm 1 ghép với 1 ý ở nhóm 2. Hình là tay đang làm, chữ là điều mình muốn nói. Thế là đủ một video có nội dung.

Không nói không có nghĩa là không có gì để kể. Các sốp lưu ý thêm:

1. Chữ trên màn hình phải to, đọc kịp trong 2 giây.
2. Câu đầu tiên hiện ngay giây đầu, đừng để màn hình trống.
3. Âm thanh thật của việc mình làm cũng là nội dung.
4. Giữ 1 góc quay quen để người xem nhận ra kênh.

Lưu lại, mai quay thử 1 ý ở nhóm 1.

''' + CTA + '''

#nguoihuongnoi #kenhgiaumat #ytuongvideo #xaykenh #lamcontent''',
 source='Trục "hướng nội xây kênh" chủ kênh chốt 15/12; nối tiếp 01/11 (FB 92k) và #18 (37k).'))

# ---------------------------------------------------------------- N2
V.append(dict(num=43, slug='100-y-tuong-spa-tham-my', clip='V04', name='Hồng phấn', style='stamp',
 pal=((96,50,70),(255,248,250),(248,214,226),(190,90,130),(255,230,150)), emojis=('lipstick','bookmark'),
 hook=('100 Ý TƯỞNG CONTENT\nSPA, THẨM MỸ','không cần lộ mặt khách','lộ mặt','10 nhóm × 10 ý · lưu lại dùng dần'),
 outro=('100 ý, mỗi tuần 2 bài,','đủ đăng cả năm','cả năm'),
 groups=[G('Dịch vụ','''Một liệu trình từ đầu đến cuối
Cận cảnh 1 bước làm dịch vụ
Dịch vụ hợp với da dầu
Gói nào cho người mới
Phòng dịch vụ trước giờ mở
Dụng cụ được khử khuẩn ra sao
Một buổi gội đầu dưỡng sinh
Massage vai gáy cho dân văn phòng
Một liệu trình gồm những gì
Thời gian từng dịch vụ'''),
 G('Kiến thức da','''Tự biết da mình loại gì
Thứ tự bôi kem đúng
Rửa mặt sai cách
Bôi kem chống nắng bao nhiêu
Da mụn nên tránh gì
Tẩy da chết mấy lần 1 tuần
Da khô mùa lạnh
Đọc bảng thành phần
Ngủ muộn ảnh hưởng da ra sao
Chăm da tuổi 30'''),
 G('Hỏi đáp','''Đi spa lần đầu cần chuẩn bị gì
Bao lâu nên đi 1 lần
Làm xong có cần kiêng gì
Có đau không
Da nhạy cảm làm được không
Bao giờ thấy thay đổi
Khác gì tự làm ở nhà
Có cần đặt lịch trước
Đi một mình có ngại không
Giá đã gồm những gì'''),
 G('Không gian','''Một vòng quanh spa
Góc chụp ảnh đẹp nhất
Phòng chờ: trà, nhạc, khăn ấm
Mùi hương của tiệm
Sắp xếp phòng buổi sáng
Chuẩn bị khăn, gối
Góc sản phẩm bán kèm
Ánh đèn từng phòng
Spa ngày mưa
Spa trước Tết'''),
 G('Khách, không lộ mặt','''Bàn tay khách trước và sau
Lời nhắn khách để lại
Khách quen 1 năm
Câu khách hỏi nhiều nhất
Khách ngủ quên khi massage
Quà nhỏ ngày sinh nhật khách
Đánh giá thật từ khách
Khách đi spa cùng mẹ
Khách dẫn bạn tới
Cảm ơn khách cuối năm'''),
 G('Nhân viên','''Một ngày của kỹ thuật viên
Học nghề mất bao lâu
Đôi tay kỹ thuật viên
Buổi đào tạo nội bộ
Đồng phục và quy tắc
Câu nói quen của nhân viên
Nhân viên của tháng
Bữa trưa của tiệm
Kỹ thuật viên tự dùng gì
Trước giờ đóng cửa'''),
 G('Ưu đãi','''Ưu đãi khách mới
Thẻ liệu trình tiết kiệm
Giờ vàng giảm giá
Đi 2 người giảm thêm
Quà cho người giới thiệu
Gói quà tặng mẹ
Ưu đãi sinh nhật
Combo cuối tuần
Đặt lịch online được giảm
Đếm ngược ưu đãi'''),
 G('Mùa, dịp lễ','''Chăm da trước Tết
Da sau kỳ nghỉ
Quà 8/3 cho mẹ, cho vợ
Chăm da đi biển
Da mùa hanh khô
Chuẩn bị cho cô dâu
Thư giãn sau mùa bận cuối năm
Quà 20/10
Spa mùa mưa
Lịch kín ngày lễ'''),
 G('Chuyện nghề','''Lý do mở spa
Ngày đầu chỉ có 1 khách
Sai lầm khi mới mở tiệm
Món đầu tư đắt nhất
Bài học giữ khách
Spa sau 1 năm
Điều khách không thấy
Áp lực ngày lễ
Lời khuyên cho người muốn mở spa
Ước mơ của chủ tiệm'''),
 G('Tương tác','''Đoán dịch vụ qua âm thanh
Chọn mùi tinh dầu
Bình chọn dịch vụ mới
Da bạn thuộc loại nào
Đúng hay sai về chăm da
Bình luận để được tư vấn
Thử thách uống đủ nước 7 ngày
Kể thói quen chăm da của bạn
Mini game tặng buổi thư giãn
Hỏi chủ tiệm bất cứ điều gì''')],
 caption='''Làm spa có cái khó riêng: khách đẹp lên thì muốn khoe, nhưng đa số khách không muốn lộ mặt. Thế là trang chỉ còn bảng giá với ảnh phòng, đăng mãi cũng hết.

Tui gom 100 ý tưởng content cho spa, thẩm mỹ, chia 10 nhóm: dịch vụ, kiến thức da, hỏi đáp, không gian, khách hàng, nhân viên, ưu đãi, mùa lễ, chuyện nghề, tương tác. Ý nào cũng làm được mà không cần quay mặt khách.

Mẹo nhỏ không kịp ghi trong video: âm thanh trong spa là nội dung rất riêng. Tiếng nước, tiếng khăn, tiếng nhạc nhẹ, quay cận cảnh là người xem thấy thư giãn rồi.

Khách đi spa mua cảm giác yên tâm trước khi mua dịch vụ. Các sốp lưu ý thêm:

1. Ảnh, tin nhắn của khách phải hỏi trước khi đăng.
2. Nhóm kiến thức da chỉ nói điều chắc chắn, không hứa hẹn kết quả.
3. Quay bàn tay, phòng, dụng cụ thay cho mặt khách.
4. Mỗi tuần 1 bài hỏi đáp để trả lời câu khách hay nhắn.

Lưu lại, tuần này chọn 2 ý làm thử.

''' + CTA + '''

#spa #ytuongcontent #thammy #xaykenh #lamcontent''',
 source='Trục "100 ý tưởng content các ngành" chủ kênh chốt 15/12. Nhóm kiến thức da: chỉ nêu chủ đề, không có số liệu.'))

# ---------------------------------------------------------------- K2
V.append(dict(num=44, slug='20-chuyen-nho-hang-ngay', clip='V05', name='Xanh lá rừng', style='calendar',
 pal=((30,56,36),(248,246,232),(214,232,196),(60,120,70),(250,200,80)), emojis=('thought-balloon','bookmark'),
 hook=('20 CHUYỆN NHỎ\nHẰNG NGÀY','biến thành video kể chuyện','kể chuyện','Không cần biến cố lớn mới có chuyện để kể'),
 outro=('Chuyện nhỏ kể thật,','người xem nhớ lâu','kể thật'),
 groups=[G('Ở nhà','''Bữa sáng vội trước giờ làm
Tin nhắn đầu tiên trong ngày
Cuộc gọi của mẹ
Món ăn nấu hỏng
Câu nói của con trước khi ngủ
Món đồ cũ dọn ra từ tủ
Cái cây tưởng chết lại ra lá
Một đêm mất điện
Buổi chiều không làm gì
Lần đầu tự sửa đồ trong nhà'''),
 G('Ở ngoài, công việc','''Đơn hàng bị hoàn
Người lạ giúp mình trên đường
Chuyến xe về muộn
Bình luận làm mình nghĩ cả ngày
Video đăng lên được 0 view
Câu khen bất ngờ của khách
Lần đầu dám nói "không"
Cuộc họp mình không dám lên tiếng
Quán quen đóng cửa
Ngày đầu tiên quay video''')],
 caption='''Nhiều người bảo tui: muốn làm video kể chuyện lắm mà đời mình bình thường quá, chẳng có biến cố gì để kể. Thật ra người xem không cần biến cố, họ cần thấy mình trong chuyện của bạn.

Tui gom 20 chuyện nhỏ hằng ngày có thể biến thành video kể chuyện, chia 2 nhóm: ở nhà, ở ngoài và công việc.

Mẹo nhỏ không kịp ghi trong video: kể chuyện nhỏ thì kết bằng 1 điều mình nhận ra, không cần bài học to tát. Một câu "từ hôm đó tui ___" là đủ.

Chuyện nhỏ mà thật luôn chạm hơn chuyện lớn mà gồng. Các sốp lưu ý thêm:

1. Mở đầu bằng khoảnh khắc, không mở đầu bằng "hôm nay tui kể".
2. Có 1 chi tiết cụ thể: giờ, đồ vật, câu nói.
3. Chuyện của người khác thì xin phép hoặc giấu tên.
4. Giữ video ngắn, một chuyện một video.

Lưu lại, ghi chú 1 chuyện nhỏ của hôm nay.

''' + CTA + '''

#kechuyen #ytuongvideo #lamcontent #xaykenh #storytelling''',
 source='Trục "kể chuyện" chủ kênh chốt 15/12.'))

# ---------------------------------------------------------------- H2
V.append(dict(num=45, slug='huong-noi-so-nguoi-quen-thay', clip='V06', name='Xanh dương nhạt', style='swatch',
 pal=((24,40,80),(244,248,255),(204,222,250),(60,100,200),(255,222,90)), emojis=('bust-in-silhouette','check-mark-button'),
 hook=('HƯỚNG NỘI\nSỢ NGƯỜI QUEN THẤY?','15 cách xây kênh mà không ngại','không ngại','Riêng tư trước, tự tin sau'),
 outro=('Người quen lướt qua,','người lạ mới cần bạn','người lạ'),
 groups=[G('Giữ riêng tư','''Lập kênh mới, không liên kết danh bạ
Đặt tên kênh, không dùng tên thật
Tắt gợi ý kênh cho người trong danh bạ
Không lộ mặt, chỉ quay tay và chữ
Tránh góc nhà dễ bị nhận ra'''),
 G('Bớt ngại','''Đăng 10 video đầu, chưa cần ai xem
Chọn chủ đề mình hiểu, không phải để khoe
Soạn sẵn câu trả lời khi người quen hỏi
Nghĩ tới 1 người lạ đang cần video này
Đếm số video đã đăng, không đếm người quen'''),
 G('Khi bị phát hiện','''Nói thật: tui đang học làm kênh
Không xoá video vì 1 câu trêu
Mời người quen góp ý thành người ủng hộ
Chặn bớt người làm mình mệt
Nhớ rằng người quen lướt qua rất nhanh''')],
 caption='''Có người làm xong video, bấm đăng rồi xoá ngay trong 5 phút, chỉ vì nghĩ tới cảnh đồng nghiệp, họ hàng lướt thấy. Không sợ người lạ chê, chỉ sợ người quen nhìn.

Tui gom 15 cách xây kênh mà không ngại người quen, chia 3 nhóm: giữ riêng tư, bớt ngại, và khi lỡ bị phát hiện thì làm gì.

Mẹo nhỏ không kịp ghi trong video: soạn sẵn đúng 1 câu trả lời cho câu "ủa đang làm gì vậy". Có câu sẵn thì gặp không bị lúng túng, và nghe rất bình thường.

Phần lớn người xem kênh là người lạ, và họ không biết bạn ngại. Các sốp lưu ý thêm:

1. Cài đặt riêng tư mỗi nền tảng mỗi khác, kiểm tra trong phần cài đặt tài khoản.
2. Giấu mặt được, nhưng đừng giấu giá trị video mang lại.
3. Lời trêu của người quen thường chỉ có 1 lần.
4. Người quen ủng hộ thì cảm ơn, không ủng hộ cũng không sao.

Lưu lại, đọc lại mỗi lần định xoá video.

''' + CTA + '''

#nguoihuongnoi #xaykenh #kenhgiaumat #lamcontent #tutin''',
 source='Trục "hướng nội xây kênh" chủ kênh chốt 15/12. Mục 3: tên cài đặt khác nhau theo nền tảng, chủ kênh kiểm lại trên máy [xác nhận].'))

# ---------------------------------------------------------------- N3
V.append(dict(num=46, slug='100-y-tuong-quan-ca-phe', clip='V07', name='Cà phê đậm', style='lens',
 pal=((60,36,24),(250,242,228),(226,200,168),(140,82,50),(245,190,120)), emojis=('hot-beverage','bookmark'),
 hook=('100 Ý TƯỞNG CONTENT\nQUÁN CÀ PHÊ','đăng cả năm không cạn ý','cả năm','10 nhóm × 10 ý · lưu lại dùng dần'),
 outro=('100 ý, mỗi tuần 2 bài,','đủ đăng cả năm','cả năm'),
 groups=[G('Món','''Pha 1 ly từ đầu đến cuối
Cận cảnh lớp kem trên ly
Món bán chạy nhất quán
Món mới tuần này
Món ít đường
Đồ uống theo mùa
Topping quán tự làm
So sánh nóng và đá
Size nào lợi hơn
Món chỉ quán mình có'''),
 G('Hậu trường','''Mở quán lúc 6 giờ sáng
Rang, xay cà phê
Nấu trân châu
Rửa ly cuối ngày
Đi nhập nguyên liệu
Thử công thức mới
Dọn quán sau giờ đóng
Giờ cao điểm trong quầy
Đóng ly mang đi
Vệ sinh máy pha'''),
 G('Kiến thức','''Phân biệt arabica, robusta
Phin, máy, ủ lạnh khác gì
Pha phin ngon tại nhà
Chọn trà cho buổi tối
Bảo quản cà phê hạt
Uống cà phê lúc nào hợp
Vì sao cà phê bị chua
Đánh bọt sữa
Đá viên làm đổi vị
Đọc nhãn bao cà phê'''),
 G('Không gian','''Góc ngồi đẹp nhất quán
Quán ngày mưa
Quán buổi sáng sớm
Góc làm việc có ổ cắm
Bàn ngoài trời buổi tối
Danh sách nhạc của quán
Đổi trang trí theo mùa
Góc sách
Quán vắng giờ trưa
Nhìn từ ngoài cửa vào'''),
 G('Khách','''Ly quen của khách quen
Khách ngồi làm việc cả ngày
Khách gọi món lạ
Lời nhắn trên giấy note
Thú cưng của khách
Câu chuyện khách kể
Khách mua mang đi mỗi sáng
Ghi tên trên ly
Khách tới lần đầu
Cảm ơn khách quen'''),
 G('Ưu đãi','''Giờ vàng mua 1 tặng 1
Tích điểm ly thứ 10
Mang ly riêng được giảm
Combo bánh + nước
Món giá sinh viên
Ưu đãi ngày mưa
Giảm giá đơn nhóm
Ưu đãi thứ 2 đầu tuần
Sinh nhật được tặng
Thẻ trả trước'''),
 G('Câu chuyện','''Lý do mở quán
Ý nghĩa tên quán
Ly đầu tiên bán được
Tháng đầu vắng khách
Món bị chê, sửa lại
Nhân viên đầu tiên
Quán sau 1 năm
Ngày quán đông nhất
Điều chủ quán sợ nhất
Ước mơ mở thêm quán'''),
 G('Mùa, dịp lễ','''Món nóng mùa đông
Đồ uống Noel
Trà, mứt ngày Tết
Món giải nhiệt mùa hè
Quán mùa thi
Trung thu: bánh và trà
Valentine 2 ly
Quán ngày đầu năm
Đồ uống mùa mưa
Quà cuối năm cho khách quen'''),
 G('Tương tác','''Đoán món qua tiếng pha
Đặt tên cho món mới
Bình chọn topping
Cà phê hay trà sữa
Ngọt hay ít ngọt
Kể ly đầu tiên bạn uống
Thử thách pha phin
Ghé quán chụp ảnh nhận quà
Bình luận món muốn thử
Hỏi chủ quán bất cứ điều gì'''),
 G('Xu hướng','''Món đang được tìm nhiều
Ly nhiều tầng màu
Cà phê muối, cà phê trứng
Đồ uống ít đường
Ly giấy, ống hút giấy
Quán cho người làm việc
Quán đón thú cưng
Trà thảo mộc buổi tối
Đồ uống theo màu
Âm thanh đang hot + quy trình pha''')],
 caption='''Quán cà phê nào mới mở cũng đăng đều được vài tuần: ảnh quán, ảnh món, ảnh khai trương. Sau đó trang im dần, vì món thì vẫn vậy, quán thì vẫn vậy, chẳng biết chụp gì mới.

Tui gom 100 ý tưởng content cho quán cà phê, đồ uống, chia 10 nhóm: món, hậu trường, kiến thức, không gian, khách, ưu đãi, câu chuyện, mùa lễ, tương tác, xu hướng.

Mẹo nhỏ không kịp ghi trong video: quay cùng 1 góc quán vào 3 giờ khác nhau trong ngày. Sáng, trưa, tối là 3 video khác nhau mà không tốn thêm công.

Người ta chọn quán vì cảm giác trước, vì món sau. Các sốp lưu ý thêm:

1. Âm thanh pha chế quay cận là nội dung giữ người xem rất tốt.
2. Quay khách thì quay tay, quay ly, hỏi trước khi quay mặt.
3. Nhóm kiến thức chỉ nói điều quán chắc chắn, tránh chê quán khác.
4. Ưu đãi nên có hạn rõ ràng để khách ghé sớm.

Lưu lại, tuần này chọn 2 ý làm thử.

''' + CTA + '''

#quancaphe #ytuongcontent #kinhdoanhdouong #xaykenh #lamcontent''',
 source='Trục "100 ý tưởng content các ngành" chủ kênh chốt 15/12.'))

# ---------------------------------------------------------------- K3
V.append(dict(num=47, slug='ke-chuyen-khong-lo-mat', clip='V08', name='Đen trắng vàng', style='box',
 pal=((25,25,25),(250,250,245),(232,232,226),(60,60,60),(255,222,40)), emojis=('movie-camera','bookmark'),
 hook=('KỂ CHUYỆN\nKHÔNG LỘ MẶT','20 cách kể bằng tay,\nđồ vật, chữ trên màn hình','bằng tay','Kênh giấu mặt vẫn kể chuyện được'),
 outro=('Không lộ mặt,','chuyện vẫn chạm người xem','chạm'),
 groups=[G('Bằng tay và đồ vật','''Tay viết chữ lên giấy
Tay pha cà phê, kể song song
Xếp đồ vật theo từng đoạn chuyện
Lật từng tấm ảnh cũ
Mở hộp đồ kỷ niệm
Tay gõ phím, chữ hiện dần
Đôi giày đi qua từng nơi
Ly nước đầy dần theo câu chuyện
Bóng người trên tường
Quay lưng bước trên đường'''),
 G('Bằng chữ và âm thanh','''Tin nhắn hiện từng dòng
Gõ trực tiếp trong ghi chú điện thoại
Chữ lớn giữa màn hình, đổi theo nhịp
Giọng đọc trên cảnh mưa
Lật từng tờ lịch cũ
Ảnh chụp màn hình trước và sau
Giấy note dán kín tường
Bản đồ đánh dấu từng nơi
Âm thanh thật: tiếng bếp, tiếng xe
Cảnh trống, chỉ có chữ và nhạc''')],
 caption='''Làm kênh giấu mặt, nhiều người nghĩ chỉ làm được video mẹo, video danh sách. Còn kể chuyện thì phải thấy mặt, thấy biểu cảm mới cảm được.

Tui gom 20 cách kể chuyện không lộ mặt, chia 2 nhóm: bằng tay và đồ vật, bằng chữ và âm thanh. Cách nào cũng quay được bằng điện thoại ở nhà.

Mẹo nhỏ không kịp ghi trong video: chọn 1 món đồ làm "nhân vật" xuyên suốt câu chuyện, ví dụ cái cốc, đôi giày, cuốn sổ. Người xem bám theo món đồ thay cho khuôn mặt.

Kể chuyện cần cảm xúc, không bắt buộc cần khuôn mặt. Các sốp lưu ý thêm:

1. Nhịp chữ phải khớp nhịp giọng hoặc nhịp nhạc.
2. Mỗi cảnh chỉ nói 1 ý, đổi cảnh khi đổi ý.
3. Âm thanh thật làm chuyện gần hơn nhạc nền.
4. Giữ 1 cách kể quen để người xem nhận ra kênh.

Lưu lại, chọn 1 cách quay thử cho chuyện của tuần này.

''' + CTA + '''

#kenhgiaumat #kechuyen #khonglomat #xaykenh #lamcontent''',
 source='Trục "kể chuyện" chủ kênh chốt 15/12; nối tiếp "Kênh giấu mặt vẫn viral" đã đăng.'))

# ---------------------------------------------------------------- H4
V.append(dict(num=48, slug='huong-noi-lam-livestream', clip='V09', name='Cam hoàng hôn', style='circle',
 pal=((80,30,20),(255,246,234),(255,214,180),(230,100,50),(255,230,120)), emojis=('microphone','check-mark-button'),
 hook=('HƯỚNG NỘI\nLÀM LIVESTREAM','15 cách live không run,\nkhông cần nói nhiều','không run','Chia 3 chặng: trước, trong, sau buổi live'),
 outro=('Live đều mỗi tuần,','run sẽ giảm dần','giảm dần'),
 groups=[G('Trước buổi live','''Live thử 1 lần chỉ mình xem
Viết sẵn 5 ý chính ra giấy
Chọn đúng 1 chủ đề
Hẹn lịch cố định, báo trước
Chuẩn bị việc cho đôi tay'''),
 G('Trong buổi live','''Quay tay, không cần quay mặt
Vừa làm vừa nói: gói hàng, pha nước
Đọc to bình luận rồi trả lời
Im lặng vài giây cũng không sao
Live 15 phút thôi, đừng cố 2 tiếng'''),
 G('Sau buổi live','''Cắt đoạn hay thành video ngắn
Ghi câu hỏi để làm video sau
Trả lời bình luận còn sót
Ghi 1 điều mình làm tốt
Giữ lịch live mỗi tuần''')],
 caption='''Người hướng nội nghe tới chữ live là đã thấy mệt: phải nói liên tục, không cắt được, không quay lại được, lỡ không ai xem thì càng ngượng.

Tui gom 15 cách live cho người hướng nội, chia 3 chặng: trước, trong và sau buổi live. Không cần nói nhiều, không cần quay mặt.

Mẹo nhỏ không kịp ghi trong video: luôn có 1 việc cho đôi tay khi live, như gói hàng, pha nước, viết bảng. Tay có việc thì đầu bớt run, và người xem có cái để nhìn.

Live không phải màn trình diễn, mà là ngồi làm việc cùng người xem. Các sốp lưu ý thêm:

1. Ít người xem lúc đầu là chuyện bình thường, cứ live hết giờ đã hẹn.
2. Viết 5 ý chính ra giấy dán cạnh điện thoại.
3. Gọi tên người bình luận, người ta sẽ ở lại lâu hơn.
4. Mỗi buổi live là nguyên liệu cho vài video ngắn.

Lưu lại, hẹn lịch buổi live thử đầu tiên.

''' + CTA + '''

#nguoihuongnoi #livestream #banhangonline #xaykenh #lamcontent''',
 source='Trục "hướng nội xây kênh" chủ kênh chốt 15/12. Mục 1: live chế độ riêng tư tuỳ nền tảng [xác nhận].'))

# ---------------------------------------------------------------- N4
V.append(dict(num=49, slug='100-y-tuong-tiem-banh', clip='V10', name='Vàng bơ', style='stamp',
 pal=((90,60,20),(255,251,236),(255,232,170),(200,130,40),(250,180,190)), emojis=('shortcake','bookmark'),
 hook=('100 Ý TƯỞNG CONTENT\nTIỆM BÁNH, ĐỒ ĂN','đăng cả năm không cạn ý','cả năm','Bán online từ bếp nhà cũng dùng được'),
 outro=('100 ý, mỗi tuần 2 bài,','đủ đăng cả năm','cả năm'),
 groups=[G('Món','''Làm 1 mẻ bánh từ đầu
Cắt bánh cận cảnh
Món bán chạy nhất
Món mới tuần này
Bánh ít ngọt
So sánh 2 vị
Hộp bánh nhìn từ trên xuống
Bánh để được bao lâu
Món chỉ làm cuối tuần
Thực đơn tuần này'''),
 G('Hậu trường','''Bếp lúc 4 giờ sáng
Đi chợ nguyên liệu
Nhào bột, ủ bột
Mẻ bánh hỏng
Rửa khuôn cuối ngày
Đóng hộp, dán tem
Giao hàng ngày mưa
Chuẩn bị đơn tiệc
Sắp xếp tủ lạnh
Thử công thức mới'''),
 G('Kiến thức','''Bảo quản bánh đúng cách
Hâm nóng không bị khô
Phân biệt bơ và bơ thực vật
Bánh nào ít đường hơn
Các loại bột mì khác gì
Vì sao bánh bị xẹp
Ăn kèm gì cho ngon
Đặt bánh sinh nhật cần báo gì
Nên đặt trước bao lâu
Đọc hạn sử dụng'''),
 G('Khách','''Bánh sinh nhật khách đặt
Lời nhắn viết trên bánh
Ảnh khách gửi lại
Đơn đặt cho đám cưới
Khách đặt hằng tuần
Đơn bất ngờ lúc nửa đêm
Đơn ở xa gửi xe
Khách nhờ làm bánh tặng mẹ
Đánh giá thật từ khách
Cảm ơn khách quen'''),
 G('Đóng gói, giao hàng','''Đóng hộp chống móp
Túi giữ nhiệt
Thiệp viết tay
Hộp quà Tết
Giao trong ngày
Gói hàng đi tỉnh
Mở hộp như lúc khách nhận
Tem niêm phong
Bao bì thân thiện môi trường
Phí giao rõ ràng'''),
 G('Bán hàng','''Mở đơn đặt trước
Mỗi đợt chỉ làm số lượng ít
Combo dùng thử
Đặt sớm được giảm
Mua theo nhóm
Món tặng kèm
Hết hàng, hẹn tuần sau
Làm bánh theo yêu cầu
Quà tặng cho công ty
Bảng giá rõ ràng'''),
 G('Câu chuyện','''Lý do bắt đầu bán
Công thức của mẹ, của bà
Đơn hàng đầu tiên
Mẻ bánh hỏng nhất
Bán online từ bếp nhà
Bài học sau 100 đơn
Từ văn phòng vào bếp
Tiệm sau 1 năm
Người phụ bếp đầu tiên
Ước mơ có tiệm riêng'''),
 G('Mùa, dịp lễ','''Bánh chưng, mứt Tết
Bánh Noel
Bánh Trung thu
Bánh 8/3, 20/10
Bánh Valentine
Đồ ăn mùa hè
Món ấm mùa lạnh
Quà biếu cuối năm
Bánh mùa cưới
Thực đơn ngày Rằm'''),
 G('Tương tác','''Đoán vị bánh
Đặt tên cho món mới
Bình chọn vị tháng sau
Ngọt hay ít ngọt
Kể món ăn tuổi thơ
Thử thách bánh 3 nguyên liệu
Bình luận để nhận công thức
Chấm điểm bánh
Mini game tặng hộp bánh
Hỏi chủ tiệm bất cứ điều gì'''),
 G('Xu hướng','''Món đang được tìm nhiều
Bánh nhỏ cho 1 người
Bánh ít đường
Đồ ăn lành mạnh
Âm thanh cắt bánh giòn
Bánh theo màu đang hot
Hộp quà in tên riêng
Đồ ăn vặt văn phòng
Bánh trong cốc
Công thức 15 phút''')],
 caption='''Bán bánh, bán đồ ăn online thì món ngon chưa đủ, trang phải có thứ để đăng mỗi ngày. Mà ngày nào cũng ảnh bánh thì chính mình còn thấy chán, nói gì khách.

Tui gom 100 ý tưởng content cho tiệm bánh, đồ ăn online, chia 10 nhóm: món, hậu trường, kiến thức, khách, đóng gói, bán hàng, câu chuyện, mùa lễ, tương tác, xu hướng. Bán từ bếp nhà cũng dùng được.

Mẹo nhỏ không kịp ghi trong video: mỗi mẻ bánh quay đủ 3 cảnh là nhào bột, ra lò, cắt bánh. Một mẻ là đủ nguyên liệu cho 3 video khác nhau.

Đồ ăn bán bằng mắt và bằng niềm tin vào bếp. Các sốp lưu ý thêm:

1. Quay bếp sạch, gọn, đủ sáng, khách nhìn bếp trước khi nhìn bánh.
2. Âm thanh cắt bánh, rót kem quay cận là giữ người xem.
3. Hạn dùng, cách bảo quản phải nói đúng, không phỏng đoán.
4. Ghi lại món được hỏi nhiều để làm video riêng.

Lưu lại, tuần này chọn 2 ý làm thử.

''' + CTA + '''

#tiembanh #banhangonline #ytuongcontent #xaykenh #lamcontent''',
 source='Trục "100 ý tưởng content các ngành" chủ kênh chốt 15/12.'))

# ---------------------------------------------------------------- K5
V.append(dict(num=50, slug='15-loi-ke-chuyen', clip='V11', name='Xám đỏ cảnh báo', style='note',
 pal=((30,30,36),(246,244,240),(220,218,214),(205,45,45),(255,215,0)), emojis=('warning','check-mark-button'),
 hook=('15 LỖI KỂ CHUYỆN','người xem lướt qua\nngay giây thứ 3','giây thứ 3','Kiểm lại video của bạn trước khi đăng'),
 outro=('Kể ít mà đúng,','người xem ở lại tới cuối','tới cuối'),
 groups=[G('Mở đầu','''Chào hỏi, giới thiệu quá dài
Kể từ đầu, không vào thẳng chuyện
Câu đầu không có hình ảnh nào
Không rõ chuyện gì sắp xảy ra
Mở bằng "hôm nay tui sẽ kể"'''),
 G('Giữa chuyện','''Quá nhiều nhân vật
Kể cảm xúc, không kể việc
Không có khó khăn, không có lựa chọn
Lan man chi tiết thừa
Câu dài, không ngắt nhịp'''),
 G('Kết chuyện','''Kết bằng bài học dạy đời
Bỏ lửng mà không cố ý
Chốt bán hàng quá gắt
Nhạc to át giọng kể
Chữ trên màn hình quá nhỏ''')],
 caption='''Viết được một câu chuyện hay, quay xong, đăng lên, mở số liệu thì người xem rời đi từ giây đầu. Không phải chuyện dở, mà cách kể làm người ta chưa kịp vào chuyện đã lướt.

Tui gom 15 lỗi kể chuyện hay gặp, chia 3 phần: mở đầu, giữa chuyện, kết chuyện. Phần mở đầu là nơi mất người xem nhiều nhất.

Mẹo nhỏ không kịp ghi trong video: đọc to câu đầu tiên rồi tự hỏi "người lạ nghe câu này có muốn biết chuyện gì tiếp không". Nếu không, đổi câu đầu trước khi sửa bất cứ thứ gì khác.

Người xem không bỏ đi vì chuyện ngắn, mà vì chuyện chậm. Các sốp lưu ý thêm:

1. Vào thẳng khoảnh khắc căng nhất, phần trước kể sau.
2. Mỗi câu một ý, ngắt nhịp bằng hình.
3. Kết bằng điều mình nhận ra, không giảng giải.
4. Xem lại video khi tắt tiếng để kiểm tra chữ.

Lưu lại, đối chiếu với video sắp đăng.

''' + CTA + '''

#kechuyen #loikechuyen #lamcontent #xaykenh #storytelling''',
 source='Trục "kể chuyện" chủ kênh chốt 15/12. Không nêu số liệu giữ chân.'))

# ---------------------------------------------------------------- H5
V.append(dict(num=51, slug='huong-noi-quay-video-lan-dau', clip='V12', name='Bạc hà hồng', style='calendar',
 pal=((20,70,60),(246,255,250),(200,242,226),(40,160,130),(255,190,200)), emojis=('movie-camera','check-mark-button'),
 hook=('NGƯỜI HƯỚNG NỘI\nQUAY VIDEO LẦN ĐẦU','20 bước từ sợ máy quay\nđến bấm đăng','bấm đăng','Làm theo thứ tự, không cần can đảm ngay'),
 outro=('Video đầu không cần hay,','chỉ cần được đăng','được đăng'),
 groups=[G('Chuẩn bị','''Chọn chủ đề mình nói được 1 phút
Viết kịch bản 5 câu
Đọc to 3 lần cho quen
Chọn góc quay quen, sáng cửa sổ
Kê điện thoại ngang tầm mắt'''),
 G('Quay','''Quay tay trước, chưa cần mặt
Nhìn camera như nhìn 1 người bạn
Quay từng câu, không cần 1 lần là xong
Vấp thì dừng 2 giây, nói lại
Quay 3 bản, chọn bản tự nhiên nhất'''),
 G('Dựng','''Cắt khoảng lặng đầu và cuối
Thêm chữ cho câu mở đầu
Thêm phụ đề cả video
Nhạc nhỏ, không át giọng
Xem lại 1 lần, sửa tối đa 3 lần'''),
 G('Bấm đăng','''Viết caption 3 dòng
Chọn ảnh bìa có chữ
Hẹn giờ đăng để khỏi đổi ý
Tắt điện thoại 1 tiếng sau khi đăng
Ghi 1 điều làm tốt hơn lần sau''')],
 caption='''Video đầu tiên của người hướng nội thường nằm trong máy rất lâu. Quay rồi, dựng rồi, nhưng cứ mở ra xem lại là thấy chỗ chưa ổn, thế là chưa đăng, rồi không bao giờ đăng.

Tui gom 20 bước từ lúc sợ máy quay đến lúc bấm đăng, chia 4 chặng: chuẩn bị, quay, dựng, bấm đăng. Làm theo thứ tự, mỗi bước nhỏ thôi.

Mẹo nhỏ không kịp ghi trong video: hẹn giờ đăng ngay khi dựng xong. Khi đã hẹn giờ, mình không còn phải quyết định "có đăng không" thêm lần nào nữa.

Video đầu không cần hay, nó chỉ cần tồn tại để video thứ hai tốt hơn. Các sốp lưu ý thêm:

1. Quay ở chỗ quen thuộc, đỡ run hơn chỗ lạ.
2. Không cần nói một lèo, cắt ghép từng câu là bình thường.
3. Đừng so video đầu của mình với video thứ 100 của người khác.
4. Sau khi đăng, chỉ ghi 1 điều cần sửa, đừng ghi 10.

Lưu lại, làm bước 1 ngay hôm nay.

''' + CTA + '''

#nguoihuongnoi #quayvideo #videodautien #xaykenh #lamcontent''',
 source='Trục "hướng nội xây kênh" chủ kênh chốt 15/12.'))

# ---------------------------------------------------------------- N5
V.append(dict(num=52, slug='100-y-tuong-tiem-nail-toc', clip='V13', name='Tím mận', style='swatch',
 pal=((60,24,60),(252,244,252),(234,210,240),(150,60,150),(255,210,120)), emojis=('nail-polish','bookmark'),
 hook=('100 Ý TƯỞNG CONTENT\nTIỆM NAIL, TÓC','đăng cả năm không cạn ý','cả năm','10 nhóm × 10 ý · lưu lại dùng dần'),
 outro=('100 ý, mỗi tuần 2 bài,','đủ đăng cả năm','cả năm'),
 groups=[G('Mẫu','''Mẫu nail hot tuần này
Kiểu tóc hợp mặt tròn
Làm 1 bộ nail từ đầu
Cắt, uốn từ đầu đến cuối
Mẫu nail đi làm
Mẫu nail đi tiệc
Màu nhuộm hợp da ngăm
Kiểu tóc dễ chăm
Trước và sau
Bảng màu mới về'''),
 G('Kiến thức','''Giữ nail lâu bong
Tháo gel đúng cách
Dưỡng móng yếu
Giữ màu tóc nhuộm lâu
Gội đầu mấy lần 1 tuần
Chăm tóc uốn
Chọn kiểu tóc theo mặt
Sấy tóc không hư
Tóc gãy rụng, nên làm gì
Bao lâu nên tỉa tóc'''),
 G('Hậu trường','''Mở tiệm buổi sáng
Khử khuẩn dụng cụ
Pha màu nhuộm
Tập mẫu mới
Bàn làm nail
Tiệm giờ cao điểm
Thử mẫu trên móng giả
Nhập màu sơn mới
Dọn tiệm cuối ngày
Đồ nghề của thợ'''),
 G('Khách','''Khách đổi kiểu lần đầu
Khách mang ảnh mẫu tới
Khách quen 2 năm
Khách ngủ quên khi gội
Lời khen của khách
Câu chuyện khách kể
Khách đi cùng con
Khách làm đẹp đi cưới
Đánh giá thật
Cảm ơn khách cuối năm'''),
 G('Thợ','''Một ngày của thợ
Học nghề mất bao lâu
Đôi tay thợ nail
Mẫu khó nhất từng làm
Sai lầm khi mới vào nghề
Thợ tự làm cho mình
Buổi đào tạo
Thợ của tháng
Đồ nghề yêu thích
Lời khuyên cho người học nghề'''),
 G('Ưu đãi','''Ưu đãi khách mới
Đi 2 người được giảm
Thẻ thành viên
Giờ vàng
Combo nail + gội
Ưu đãi sinh nhật
Giới thiệu bạn được tặng
Đặt lịch online được giảm
Quà nhỏ sau mỗi lần làm
Ưu đãi học sinh, sinh viên'''),
 G('Mùa, dịp lễ','''Nail Tết đỏ vàng
Tóc đón Tết
Nail Noel
Nail mùa hè
Tóc cô dâu
Nail Valentine
Tóc đi biển
Tóc tựu trường
Nail mùa thu
Lịch kín trước Tết'''),
 G('Câu chuyện','''Lý do mở tiệm
Vị khách đầu tiên
Tiệm sau 1 năm
Lần làm hỏng mẫu
Món đầu tư đắt nhất
Bài học giữ khách
Áp lực mùa Tết
Điều khách không thấy
Từ thợ thành chủ tiệm
Ước mơ của tiệm'''),
 G('Tương tác','''Chọn mẫu A hay B
Đoán giá bộ nail
Bình chọn màu tháng sau
Kiểu tóc nào hợp bạn
Chấm điểm mẫu
Bình luận mẫu muốn làm
Đúng hay sai về chăm tóc
Mini game tặng bộ nail
Kể kiểu tóc tệ nhất từng có
Hỏi thợ bất cứ điều gì'''),
 G('Xu hướng','''Mẫu đang được tìm nhiều
Nail tối giản
Màu nhuộm đang lên
Tóc ngắn dễ chăm
Nail đính đá, gắn charm
Âm thanh đang hot + biến hình
Màu theo mùa
Tóc tỉa tầng
Nail mắt mèo
Trend nào không nên chạy theo''')],
 caption='''Tiệm nail, tiệm tóc có lợi thế lớn: mỗi ngày đều có "trước và sau". Nhưng đăng mãi một kiểu trước và sau thì người xem quen, lướt qua mà không dừng.

Tui gom 100 ý tưởng content cho tiệm nail, tóc, chia 10 nhóm: mẫu, kiến thức, hậu trường, khách, thợ, ưu đãi, mùa lễ, câu chuyện, tương tác, xu hướng.

Mẹo nhỏ không kịp ghi trong video: quay bàn tay hoặc mái tóc dưới cùng một nguồn sáng, cùng một góc. Trang nhìn đồng bộ, và màu sơn, màu nhuộm lên đúng màu thật.

Khách chọn tiệm vì tin tay nghề, và tay nghề cần được thấy đều đặn. Các sốp lưu ý thêm:

1. Hỏi khách trước khi đăng ảnh, nhất là ảnh có mặt.
2. Quay cận quá trình làm, khách thích xem hơn chỉ xem kết quả.
3. Nhóm kiến thức chỉ nói điều thợ chắc chắn.
4. Ghi lại mẫu được hỏi nhiều để làm video riêng.

Lưu lại, tuần này chọn 2 ý làm thử.

''' + CTA + '''

#tiemnail #salontoc #ytuongcontent #xaykenh #lamcontent''',
 source='Trục "100 ý tưởng content các ngành" chủ kênh chốt 15/12.'))

# ---------------------------------------------------------------- N6
V.append(dict(num=53, slug='100-y-tuong-gia-su-lop-hoc', clip='V14', name='Xanh bảng lớp', style='lens',
 pal=((20,52,44),(250,250,240),(220,236,222),(36,92,74),(255,224,100)), emojis=('books','bookmark'),
 hook=('100 Ý TƯỞNG CONTENT\nGIA SƯ, LỚP HỌC','đăng cả năm không cạn ý','cả năm','Gia sư, lớp nhỏ, trung tâm đều dùng được'),
 outro=('100 ý, mỗi tuần 2 bài,','đủ đăng cả năm','cả năm'),
 groups=[G('Mẹo học','''Học thuộc từ vựng nhanh
Ghi chép gọn 1 trang
Ôn thi trong 30 ngày
Học 25 phút, nghỉ 5 phút
Đọc hiểu nhanh hơn
Nhớ công thức toán
Sửa lỗi phát âm hay gặp
Luyện viết 10 phút mỗi ngày
Học khi không có hứng
Lịch học cho học sinh bận'''),
 G('Kiến thức nhanh','''Mỗi ngày 1 từ mới
Lỗi ngữ pháp hay gặp
Mẹo tính nhẩm
Dạng câu hỏi hay gặp trong đề
Phân biệt từ dễ nhầm
Giải 1 bài trong 60 giây
Mẹo làm trắc nghiệm
Sơ đồ tư duy 1 chương
Đọc biểu đồ trong đề
Gạch từ khoá trong đề bài'''),
 G('Lớp học','''Một buổi học diễn ra thế nào
Góc lớp học
Bàn của giáo viên
Học sinh làm bài nhóm
Trò chơi khởi động
Bảng trước và sau buổi học
Tài liệu phát mỗi buổi
Lớp học online
Giờ ra chơi
Lớp cuối ngày'''),
 G('Học sinh, không lộ mặt','''Bài làm trước và sau
Điểm số tiến bộ
Lời nhắn học sinh viết
Câu học sinh hay hỏi
Học sinh nhút nhát dám nói
Vở ghi của học sinh
Học sinh đỗ trường mơ ước
Phụ huynh nhắn cảm ơn
Học sinh cũ về thăm
Câu trả lời ngây ngô'''),
 G('Phụ huynh','''Chọn lớp học thêm thế nào
Con học bao lâu là đủ
Kèm con học ở nhà
Dấu hiệu con cần học thêm
Nên hỏi giáo viên những gì
Theo dõi tiến bộ của con
Con lười học, làm sao
Học online hay học trực tiếp
Học phí gồm những gì
Lịch học cân bằng cho con'''),
 G('Giáo viên','''Một ngày của giáo viên
Soạn bài buổi tối
Chấm bài
Lý do theo nghề dạy
Học sinh khó dạy nhất
Lần đầu đứng lớp
Đồ dùng dạy học tự làm
Giáo viên học gì mỗi tuần
Áp lực mùa thi
Lời khuyên cho giáo viên mới'''),
 G('Tuyển sinh','''Học thử miễn phí
Kiểm tra đầu vào
Lộ trình 3 tháng
Lịch khai giảng
Ưu đãi đăng ký sớm
Học nhóm giảm học phí
Mục tiêu từng khoá
Giới thiệu bạn được giảm
Lớp còn mấy chỗ
Hỏi đáp trước khi đăng ký'''),
 G('Mùa học','''Ôn thi học kỳ
Thi vào lớp 10
Ôn thi đại học
Học hè vui
Tựu trường chuẩn bị gì
Lịch học dịp Tết
Lấy lại nhịp học sau Tết
Ngày 20/11
Tổng kết năm học
Mục tiêu học năm mới'''),
 G('Tương tác','''Đố vui 10 giây
Chọn đáp án A, B, C
Tìm lỗi sai trong câu
Bình luận đáp án
Thử thách 7 ngày học từ mới
Kể thầy cô bạn nhớ nhất
Bình chọn chủ đề video sau
Bạn thuộc kiểu học nào
Đố bạn giải trong 30 giây
Hỏi giáo viên bất cứ điều gì'''),
 G('Câu chuyện','''Lý do mở lớp
Lớp đầu tiên có mấy học sinh
Học sinh đầu tiên đỗ
Sai lầm khi mới dạy
Lớp học sau 1 năm
Học sinh làm mình xúc động
Lần thất bại của giáo viên
Cách dạy tự nghĩ ra
Điều phụ huynh không thấy
Ước mơ của người dạy''')],
 caption='''Dạy học thêm, mở lớp nhỏ, ai cũng biết phải làm trang để tuyển sinh. Nhưng ngoài lịch khai giảng với bảng học phí thì đăng gì, nhất là khi không thể đăng mặt học sinh.

Tui gom 100 ý tưởng content cho gia sư, lớp học, trung tâm, chia 10 nhóm: mẹo học, kiến thức nhanh, lớp học, học sinh, phụ huynh, giáo viên, tuyển sinh, mùa học, tương tác, câu chuyện.

Mẹo nhỏ không kịp ghi trong video: nhóm "Kiến thức nhanh" là nhóm dễ được lưu nhất vì người xem dùng được ngay. Làm thành loạt bài cố định mỗi tuần một ngày để người xem quay lại.

Phụ huynh chọn lớp vì thấy được cách thầy cô dạy, không chỉ vì lời quảng cáo. Các sốp lưu ý thêm:

1. Học sinh là trẻ em, không đăng mặt, tên, trường khi chưa hỏi phụ huynh.
2. Bài làm, vở ghi quay cận và che tên.
3. Điểm số tiến bộ chỉ đăng khi có thật và được đồng ý.
4. Trả lời câu phụ huynh hay hỏi bằng video, đỡ phải nhắn lại nhiều lần.

Lưu lại, tuần này chọn 2 ý làm thử.

''' + CTA + '''

#giasu #lophoc #ytuongcontent #xaykenh #lamcontent''',
 source='Trục "100 ý tưởng content các ngành" chủ kênh chốt 15/12.'))

# ---------------------------------------------------------------- Mẫu chuyển carousel → video (30/12): carousel bài 2
CTA_PLAN = 'Comment "PLAN" để nhận bộ hướng dẫn xây kênh cực chi tiết.'
V.append(dict(num=54, slug='mau-carousel-huong-noi-xay-kenh', clip='V15', name='Xanh rêu kem', style='circle', cta=CTA_PLAN, hook_y=[1600, 1930, 2150],
 pal=((40,54,30),(250,247,236),(222,232,206),(92,120,62),(255,200,120)), emojis=('bust-in-silhouette','bookmark'),
 hook=('NGƯỜI HƯỚNG NỘI\nXÂY KÊNH','20 cách làm theo\nkiểu của mình','kiểu của mình','Không cần diễn, không cần nói nhiều'),
 outro=('Lưu lại,','làm dần','làm dần'),
 groups=[G('Quay không cần diễn','''Quay đôi tay đang làm việc
Làm video chữ trên màn hình
Quay trước, lồng tiếng sau
Quay màn hình điện thoại, máy tính
Quay góc lưng, góc nghiêng'''),
 G('Giữ sức','''Quay gộp nhiều video trong 1 buổi
Hẹn giờ 45 phút rồi nghỉ
Chừa ngày nghỉ trong lịch đăng
Hẹn giờ đăng sẵn cả tuần
Tắt thông báo sau khi đăng'''),
 G('Nội dung tự đến','''Mỗi câu khách hỏi là một video
Ghi ý tưởng ngay vào điện thoại
Biến tin nhắn khách thành bài hỏi đáp
Kể lại một ngày làm việc
Làm lại bài cũ theo cách mới'''),
 G('Tương tác kiểu của mình','''Đặt giờ cố định trả lời tin nhắn
Hỏi kiểu A hay B cho dễ trả lời
Soạn sẵn câu trả lời hay dùng
Trả lời bình luận bằng video
Ghim câu hỏi thường gặp''')],
 caption='''Người hướng nội làm kênh hay mệt vì cứ nghĩ phải giống người khác: lên hình nói nhiều, đăng liên tục, trả lời tin nhắn cả ngày. Làm được vài tuần là cạn sức, rồi bỏ.

Tui gom 20 cách xây kênh theo kiểu của người hướng nội, chia 4 nhóm: quay không cần diễn, giữ sức, nội dung tự đến, tương tác kiểu của mình.

Mẹo nhỏ không kịp ghi trong video: mỗi tuần chọn đúng 1 buổi quay gộp, đặt hẹn giờ 45 phút. Hết giờ là dừng, quay được bao nhiêu đăng bấy nhiêu.

Kênh của người hướng nội không cần ồn ào, cần đều và đúng sức mình. Các sốp lưu ý thêm:

1. Quay tay, video chữ, lồng tiếng sau đều là cách quay chính thức, không phải cách tạm.
2. Chừa ngày nghỉ trong lịch để không bỏ kênh giữa chừng.
3. Câu khách hỏi là nguồn ý tưởng không bao giờ hết.
4. Trả lời tin nhắn theo giờ cố định, không cần trực cả ngày.

Lưu lại, làm dần.

''' + CTA_PLAN + '''

#nguoihuongnoi #xaykenh #kenhgiaumat #lamcontent #banhangonline''',
 source='Chuyển từ carousel bài 2 "Người hướng nội xây kênh" (tóm tắt gửi 30/12: 4 nhóm + ví dụ quay tay, video chữ, lồng tiếng sau, quay gộp, hẹn giờ 45 phút, chừa ngày nghỉ, câu khách hỏi, giờ trả lời tin nhắn, hỏi A hay B). Các dòng còn lại tự bổ sung cho đủ 20 [xác nhận khớp carousel].'))


def fmt(x): return (f'{x:.1f}'.rstrip('0').rstrip('.')).replace('.', ',')

def build(v):
    n = v['num']; d = f"{HERE}/{n}-{v['slug']}"; os.makedirs(d, exist_ok=True)
    gs = v['groups']; per = len(gs[0][1]); pd = 4.0 if per >= 10 else 3.0
    total = sum(len(g[1]) for g in gs)
    big, acc, hl, sub = v['hook']; t = 3.0
    md = [f"# {n} · {big.replace(chr(10), ' ')}: {acc.replace(chr(10), ' ')}",
          f"**Khuôn:** danh sách {len(gs)} nhóm × {per} · **Style:** {v['name']} · **Clip:** 1112_{v['clip']}.mov", '',
          '## Quay gì', f"Clip 1112_{v['clip']}.mov chủ kênh đã quay (mặt nửa trên khung, chữ đặt nửa dưới).", '',
          '## Nội dung theo mốc giây', '', '### 0–3s HOOK (hiện đủ ngay từ khung 0)', '',
          f"- Dòng lớn (IN HOA): {big.replace(chr(10), ' ')}",
          f"- Dòng nhấn (nghiêng): {acc.replace(chr(10), ' ')}   ← chữ được tô nổi: \"{hl}\"",
          f"- Dòng phụ: {sub}", '']
    k = 1
    for i, (title, items) in enumerate(gs):
        md += [f"### {fmt(t)}–{fmt(t + pd)}s THÂN — Trang {i + 1}: {title} ({k:02d}–{k + len(items) - 1:02d})", '']
        for it in items: md.append(f"- **{k}.** {it}"); k += 1
        md.append(''); t += pd
    l1, l2, ohl = v['outro']
    md += [f"### {fmt(t)}–{fmt(t + 2.5)}s CHỐT", '', f"- Câu chốt: {l1} {l2}   ← chữ tô nổi: \"{ohl}\"", f"- CTA: {v.get('cta', CTA)}", '',
           f"**Tổng thời lượng: ~{fmt(t + 2.5)} s**", '', '## Caption đăng', '', v['caption'], '', '## Nguồn / kiểm tra',
           f"- {v['source']}", f"- {total} dòng, {len(gs)} trang × {per}; mỗi trang {fmt(pd)} s (≥ 0,4 s/dòng)."]
    open(d + '/noi-dung.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    ink, p1, p2, a, a2 = v['pal']
    C = dict(text=ink, badge=[a, ink], badge_fg=p1, accent=a)
    TH = dict(hookA=p1, hookA_fg=ink, hookA_tape=a2, hookB=a, hookB_fg=p1, hookB_hl=ink, sub=a2, sub_fg=ink, label_bg=ink, label_fg=a2,
              label_sh=a, title_fg=ink, tape=[a2, a], out=p1, out_fg=ink, out_hl=a2, doodle=a, dots=ink)
    wrap = max(len(x) for g in gs for x in g[1]) > 46
    rowh = (140, 160) if wrap else (100, 120) if per >= 10 else (112, 134)
    code = f'''# Video {n} — listvid + rowstyles ('{v['style']}'). Cấu hình ở projects/dot1512.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make({v['style']!r}, {C!r}{', wrap=True' if wrap else ''})
run(dict(num={n}, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur={t + 2.5}, page_durs={[pd] * len(gs)}, rstep={0.1 if per >= 10 else 0.12}, rowh={rowh},
         page_low=True, hook_y={v.get('hook_y', [1450, 1790, 2010])}, big_size=140,
         theme={TH!r}, styles={[(p1, 'plain'), (p2, 'plain')]!r},
         hook=({big!r}, {acc!r}, {hl!r}, {sub!r}),
         outro={v['outro']!r}, emojis={v['emojis']!r},
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
'''
    open(d + '/compose.py', 'w', encoding='utf-8').write(code)
    return d, t + 2.5, total

if __name__ == '__main__':
    import sys
    for v in V:
        if len(sys.argv) < 2 or str(v['num']) in sys.argv[1:]: print(*build(v))
