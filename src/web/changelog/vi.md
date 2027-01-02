# Changelog (bản tóm tắt tiếng Việt)

Bản tóm tắt đã dịch của `../CHANGELOG.md`: cùng các phiên bản, mục và ý, ngắn hơn. Bản đầy đủ bằng tiếng Bồ Đào Nha.

## 4.0.0 — 2026-12-19

- Giờ đây bạn có thể [bốc thăm](/sorteio), chia sẻ kết quả và tải thẻ người thắng cuộc.
- Giờ đây bạn có thể [làm áp phích sự kiện](/cartaz) khổ A4, A3 hoặc A2.
- Giờ đây bạn có thể [lập lịch hoạt động](/calendario-de-atividades), sẵn sàng để in.
- Giờ đây bạn có thể [lưu mẫu và các tùy chọn dưới một tên](/criar), trong “Mục đã lưu của tôi”.
- Giờ đây bạn có thể [chọn thiết kế vé từ thư viện](/criar) mà không cần mở Canva.

### Mới
- **[Hướng dẫn ví dụ đã giải](/exemplo-de-rifa-resolvido)**: trang mới với một trường hợp giả định, đầy đủ từ đầu đến cuối — buổi bốc thăm Giáng sinh của một trường học, với mục tiêu, giá, số lượng in, sê-ri theo lớp, ba tuần bán vé và bốc thăm, tất cả với số liệu cụ thể.
- **[Hướng dẫn «bốc thăm hay cách khác»](/rifa-ou-outra-forma-de-angariar-fundos)**: trang mới so sánh bốc thăm với bán bánh, gây quỹ cộng đồng và phí thêm — công sức, lợi nhuận và cách báo cáo của mỗi phương pháp.
- **Liên kết quảng bá trên trang xác minh QR**: trang xác nhận mã của vé giờ đây cũng hiển thị liên kết đến trang web, mời người xem tạo vé số của riêng mình miễn phí.
- **Chữ ký tùy chọn trên vé**: hộp kiểm mới (mặc định tắt) hiện địa chỉ trang web trong một dòng nhỏ ở chân mỗi vé, để ai chụp ảnh hoặc giữ vé cũng tìm thấy công cụ tạo.
- **Trang chủ mới**: `/` giờ đây giải thích về dịch vụ; trình tạo chuyển sang `/criar`, có chuyển hướng từ các liên kết cũ.
- **Menu trên được sắp xếp lại** theo danh mục (Tạo, Học, Công cụ), giờ chiếm toàn bộ chiều rộng đầu trang.
- **Thông báo cookie**: ngôn ngữ, giao diện và độ tương phản giờ được lưu bằng cookie, với thông báo kín đáo lần đầu.
- **Lịch hoạt động**: công cụ mới để lên kế hoạch nhiều ngày trong tuần, mỗi ngày có cấu hình riêng.
- **Nhãn đánh số với mẫu riêng**: kích thước và định dạng tùy chọn, đánh số tự động.
- **Blog**: trang `/blog`, bằng 23 ngôn ngữ, có một bài viết dài cho mỗi video trong chín video của kênh. Video chỉ kết nối với YouTube sau khi bạn nhấp vào nó.
- **Áp phích sự kiện**: trình tạo mới khổ A4/A3/A2, kèm chương trình sự kiện, ảnh nền của riêng bạn và mã QR (ví dụ, tới bảng giá).
- **Đọc to số đã quay**: nút mới trên trang Quay số.
- **Thẻ người thắng cuộc**: PDF có giải thưởng, số đã quay và mã QR xác minh.
- **Phiếu đặt hàng cho nhà in**: PDF một trang với thông số của lô.
- **Tin nhắn WhatsApp soạn sẵn** cho người mua, kèm số vé và giờ quay số.
- **Đối chiếu doanh thu tiền mặt** trong máy tính lợi nhuận.
- **Xổ số nhiều giải**, mỗi giải có mã công khai kiểm chứng riêng.
- **API: đăng ký tự phục vụ** lấy khóa với hạn mức nhỏ, không cần liên hệ chủ sở hữu.
- **API: callback khi lô hoàn tất**, thay vì chỉ kiểm tra định kỳ.
- **API: cửa sổ yêu cầu, khóa idempotency, xác thực miễn phí, và phiếu/nhãn theo lô**.
- **Trang giới thiệu API** (`/api-publica`, liên kết ở chân trang), giải thích công dụng và liên kết tới tài liệu Swagger, nơi đã có thể yêu cầu khóa.
- **Mục đã lưu của tôi**: một nút mới lưu mẫu, tệp chữ số và mọi tùy chọn dưới một tên, để dùng lại sau này — mọi thứ nằm trong trình duyệt. Chỉ khi bạn yêu cầu một mã (có hiệu lực 90 ngày) để mang các tùy chọn (không phải tệp) sang thiết bị khác, máy chủ mới lưu các tùy chọn đó và tên.
- **Khóa API không phải chờ ai:** người xin khóa nhận một mã và tự lấy khóa, chỉ một lần, sau khi được duyệt. Không cần tài khoản hay e-mail.
- **Hướng dẫn có tác giả và ngày:** mỗi hướng dẫn ghi rõ ai viết và cập nhật khi nào.
- **Bảng quản trị của chủ trang:** số vé đã tạo theo quy mô, robot được đếm riêng và có cảnh báo khi việc tạo bị lỗi, kể cả khi cơ sở dữ liệu ngừng hoạt động.
- **Chia sẻ kết quả bốc thăm:** một nút gửi các con số và liên kết để bất kỳ ai cũng kiểm tra được.
- **Tờ nộp cho chính quyền địa phương:** hướng dẫn bốc thăm mô tả phương pháp trên một tờ, để in và kèm theo đơn xin phép.
- **Một tờ A4 chứa được bao nhiêu vé:** hướng dẫn về số lượng vé có bảng nhiều kích thước.
- **Canva và Word:** mục câu hỏi thường gặp giải thích cách đánh số vé làm bằng các chương trình này.
- **Trình chỉnh sửa trên điện thoại:** một danh sách cho chọn bất kỳ thành phần nào của vé, không cần chạm trúng bằng ngón tay trên hình.
- **Vé nhỏ hơn:** trong thư viện thiết kế, chọn 5, 8 hoặc 10 vé trên một tờ A4 và thấy ngay sẽ tốn bao nhiêu tờ.
- **Giá và giấy phép trên vé:** hai ô không bắt buộc trong các thiết kế của thư viện. Số giấy phép được in bằng chữ nhỏ.
- **Sẽ quyên được bao nhiêu:** nhập giá mỗi vé và xem phép tính, nếu bán hết.
- **Bắt đầu từ một thiết kế:** ở trang chủ, chạm vào một thiết kế để mở trình tạo với thiết kế đó đã được chọn.
- **Mã nhận dạng của đợt bốc thăm trong mã QR:** phân biệt đợt của bạn với các đợt khác trùng tên. Hãy giữ lại để in lại đúng đợt đó.
- **Trích dẫn bình luận:** khi bình luận, bạn có thể cho phép chúng tôi trích dẫn. Đây là tùy chọn và mặc định tắt.
- **Mẫu vé số bốc thăm để in:** trang mới với 25 thiết kế xếp theo dịp; mỗi thiết kế mở trình tạo với thiết kế đó đã được chọn.
- **Bảng bốc thăm 100 số:** một trang A4 với 100 ô, từ 00 đến 99 hoặc từ 1 đến 100, để viết tay tên người nhận từng số. Cuối trang có liên kết đến phần bốc thăm.
- **Hướng dẫn cho xưởng in:** trang mới dành cho người in vé bốc thăm cho khách hàng, từ đơn hàng đến giao hàng, được liên kết từ trang chủ, API và phiếu đặt hàng.
- **Đánh số theo chồng:** cắt chung các tờ của mỗi PDF, mỗi chồng vé sẽ có sẵn thứ tự. Chọn ở “Thứ tự các số”.
- **Phiếu giao tập vé:** nhập số vé mỗi tập rồi tải PDF, mỗi tập một dòng, có chỗ ghi người bán, ngày, đã bán, trả lại và chữ ký.
- **Chỉ bốc thăm trong các vé đã bán:** trong trang [bốc thăm](/sorteio), mở danh sách vé hoặc dán các số và chỉ những số đó tham gia. Tên không rời khỏi thiết bị của bạn, và người nhận liên kết xác nhận được danh sách nào đã dùng.
- **Bốc thăm toàn màn hình:** để chiếu trong buổi lễ. Ở trang [bốc thăm](/sorteio) có tên, đếm ngược ngắn và số trúng bằng chữ thật lớn, mỗi lần một giải.
- **Đánh số cách 2 và hậu tố:** đếm cách 2, cách 5 hoặc theo bước khác và thêm chữ sau các chữ số (0001-A). Có ở “Bước số” và “Hậu tố”.
- **[Thẻ tên, giấy khen và bảng tên để bàn](/crachas-e-certificados):** dán danh sách tên và tải một tệp PDF A4; tên dài tự thu nhỏ và danh sách không được lưu.
- **Bảng số còn trống và đã có người:** trên [bảng](/quadro-de-numeros), đánh dấu các số đã có người lấy, chia sẻ hình ảnh chỉ có số và cuối cùng bốc thăm trong các số đó. Tên nằm trên thiết bị của bạn.
- **Chữ ở mặt sau của vé:** viết quy định, cách nhận giải hoặc thông tin liên hệ vào “Chữ ở mặt sau”, và sau mỗi tờ PDF có mặt sau tương ứng, sẵn sàng để in hai mặt.
- **Ảnh bốc thăm:** tại [bốc thăm](/sorteio), tạo ảnh kết quả vuông hoặc dọc cho mạng xã hội. Các lần bốc thăm của bạn nằm trong danh sách chỉ trên thiết bị này.
- **Biên nhận vé dạng ảnh:** trong tin nhắn cho người mua, tạo ảnh có tên đợt xổ số, số vé và ngày quay, để chia sẻ hoặc tải xuống. Không có tên người mua hay giá, và ghi rõ không thay thế vé giấy.
- **Bốc thăm tên:** tại [bốc thăm](/sorteio), dán danh sách tên rồi quay vòng quay, hoặc xem các tên chạy qua nếu danh sách dài. Bạn có thể bỏ những người đã được bốc, và tên không rời khỏi thiết bị nếu bạn không yêu cầu.
- **[Phiếu bingo và bốc số](/cartoes-de-bingo):** phiếu 75 hoặc 90 số, hoặc với từ, không phiếu nào giống nhau, trong một tệp PDF. Ngày hội, bốc số toàn màn hình, có giọng đọc, và kiểm tra phiếu thắng. Không có số tiền nào.
- **Giấy đục lỗ sẵn:** chọn định dạng theo kích thước, in trang thử và chỉnh độ lệch của máy in: mỗi vé nằm đúng trên thẻ của nó.
- **Bốc thăm trên trang web của bạn:** tại [bốc thăm](/sorteio), “Đưa lên trang web của tôi” cho bạn mã HTML để hiển thị kết quả, hoặc một lần bốc thăm trống, trên trang của tổ chức bạn. Không dùng cookie và không lưu gì.
- **Mã vạch trên vé:** số ở dạng Code 128 để máy quét gõ giúp bạn, trên mẫu trong thư viện và nhãn đánh số. Mã này không thay thế mã QR xác minh.
- **Vòng tay đánh số:** nhãn đánh số có thêm cỡ “Vòng tay giấy” (19 × 256 mm, 10 vòng mỗi tờ A4), đầu dán keo để trống và số dễ nhìn.
- **[Bảng tổ chức](/folhas-de-organizacao):** điền trên màn hình hoặc in trống các bảng điểm danh, phân việc và “ai mang gì” dạng PDF A4.
- **Sơ đồ bàn tiệc:** trong [sơ đồ bàn](/mapa-de-mesas), dán tên, chia vào các bàn rồi in sơ đồ và danh sách. Trang báo khi thiếu ghế, và tên nằm trên thiết bị của bạn.
- **Chia đội, ghép cặp và Secret Santa:** trong [bốc thăm](/sorteio), dán danh sách tên để chia đội, ghép cặp hoặc chơi Secret Santa với quy tắc ai không được bốc trúng ai. Mỗi người nhận liên kết riêng và tên không được gửi lên máy chủ của chúng tôi.
- **Thiệp mời trên điện thoại và lịch:** ở [áp phích lễ hội](/cartaz), tải ảnh vuông hoặc ảnh dọc và tệp cho lịch Google, Apple hoặc Outlook.
- **Tên trên từng vé:** mở bảng tính dạng CSV rồi chọn cột và vị trí: mỗi dòng là một vé. Tên dài tự thu nhỏ, bạn được báo khi thừa hoặc thiếu dòng, và danh sách không được lưu lại.
- Khi quay thưởng, nay bạn có thể lấy đúng giờ hoặc vòng drand đã công bố, và kết quả hiện vòng cùng thời gian.

### Đã cải thiện
- **Hướng dẫn và Trợ giúp hợp nhất** thành một mục.
- **Bảng quản trị**: bảng bản ghi hằng ngày giờ có phân trang.
- **Email báo cáo hợp nhất**; nhiều quốc gia và bot hơn hiển thị tên trong thống kê.
- **Ước tính số tờ giấy** trong phần tóm tắt, trước khi tạo.
- **Thông báo về giấy phép** ở bước đầu tiên của trình tạo.
- **API: tiêu đề giới hạn yêu cầu** trong mọi phản hồi.
- **Cảnh báo phiên sắp hết hạn**: ở bước "Tạo", một cảnh báo kín đáo xuất hiện khi chỉ còn vài phút trước khi hết hạn do không hoạt động, kèm theo nút để tiếp tục mà không mất công việc.
- **Trang chủ đầy đủ hơn**: cách hoạt động trong ba bước, các trường hợp sử dụng có liên kết đến hướng dẫn và tóm tắt câu hỏi thường gặp.
- **Trang chủ có hình ảnh**: tờ vé đã đánh số, hình cắt của từng bước và các thiết kế trong thư viện, bằng ngôn ngữ bạn chọn. Nội dung ngắn gọn hơn.
- **Không còn Microsoft Clarity**: trang không còn dùng công cụ phân tích lượt truy cập này, vốn lưu cookie của bên thứ ba.
- **Mã bốc thăm công khai**: hướng dẫn, trợ giúp và câu hỏi thường gặp nay khuyên dùng tính ngẫu nhiên công khai của drand thay cho xổ số.
- **Trang hiện nhanh hơn:** phần đầu trang hiện trong chưa đầy một giây, kể cả khi mạng chậm, và trang không còn nhảy khi đang tải.
- **Ứng dụng đã cài:** mở thẳng trình tạo bằng ngôn ngữ đã chọn và chạy không cần mạng ngay sau lần truy cập đầu.
- **Menu "Tạo" hiện rõ trên laptop:** ở đầu trang, ngôn ngữ thành biểu tượng quả địa cầu kèm mã.
- **Máy tính:** kết quả được làm nổi bật, hiểu các giá trị như "1.500" hay "2 €" và báo khi không hiểu.
- **Áp phích:** khổ A3 và A2 có cùng bố cục như A4, chữ lớn, tiêu đề dài được chia thành hai dòng.
- **Nhắc trước khi dùng mẫu:** thư viện và áp phích hỏi lại trước khi đi tiếp với văn bản mẫu khi chưa nhập gì.
- **API công khai:** hạn mức trong ngày được trả lại khi một lô thất bại, và tài liệu cho phép tải tệp lên, giải thích các lỗi.
- **Hướng dẫn cho trường học và hội nhóm:** nêu giới hạn 30.000 số, bản cho trường học mở đầu bằng tóm tắt các bước.
- **Bốc thăm dễ hiểu hơn:** “hạt giống” nay gọi là “mã bốc thăm công khai”, và lấy mã từ drand là bước đầu tiên.
- **Hỏi trước khi xóa:** “Làm lại từ đầu” và “Xóa tất cả” yêu cầu xác nhận khi có công việc có thể bị mất.
- **Tải xuống:** các nút cho thấy tệp đang được chuẩn bị và không tải trùng.
- **Chia sẻ:** nút ở đầu trang gửi trang bạn đang xem, và liên kết mở bằng ngôn ngữ của bạn.
- **Hướng dẫn liên kết với công cụ:** các bước dẫn đến trang bốc thăm, trình chỉnh sửa, máy tính và các trang khác.
- **Giấy phép tại Bồ Đào Nha:** mục câu hỏi thường gặp cho biết phải xin chính quyền thành phố (câmara municipal), kèm liên kết đến văn bản quy định.
- **Lỗi ngay cạnh ô nhập:** trong "Tạo", lời giải thích hiện bên dưới chỗ cần sửa, và bấm "Tạo PDF" khi chưa có tên sẽ đưa thẳng đến ô đó.
- **Kết quả ngay trước mắt:** tiến trình và các tệp đã xong nằm ngay dưới "Tạo PDF", và màn hình đưa bạn đến đó.
- **In đúng kích thước:** khi tải xuống, chúng tôi nhắc bạn chọn “Kích thước thực” hoặc 100%.
- **Phiếu đặt hàng cho nhà in:** ghi rõ số thứ tự đã có sẵn trong PDF và có chỗ cho đường răng cưa và cuốn vé.
- **Chính sách quyền riêng tư:** cho biết mỗi thứ được lưu bao lâu, những gì còn trong bản sao lưu và khi nào việc bốc thăm kết nối đến dịch vụ bên ngoài.
- **Lỗi trên trình duyệt của bạn:** trang web chỉ biết một trang bị lỗi qua ba mã, không có gì nhận dạng bạn.
- **Giải thích việc bốc thăm:** trang cho biết cách bốc thăm, vì sao kết quả có thể kiểm tra được và cách loại ra những vé chưa bán.
- **Công cụ liên kết với nhau:** từ bảng giá, áp phích, lịch và máy tính đều đến được trình tạo, và máy tính mang theo số lượng vé.
- **Thanh trình duyệt:** trên điện thoại, thanh này lấy màu của chủ đề đã chọn.
- **“Modelo” thay cho “template”:** trong bản tiếng Bồ Đào Nha, tệp Canva nay có cùng một tên trên mọi trang.
- **Thông báo lỗi:** cho biết cần làm gì tiếp theo, với tên các nút của Canva bằng ngôn ngữ của bạn.
- **Trang chủ, “Giới thiệu” và câu hỏi thường gặp:** đều ghi 23 ngôn ngữ và giải thích rõ hơn điều gì xảy ra với mẫu của bạn.
- **Phiếu kiểm soát bán vé:** tên đợt bốc thăm và tiêu đề cột đọc được bằng tiếng Nga, Hy Lạp, Ba Lan, Séc, Trung, Nhật và Hàn.
- **Máy tính:** khi vượt giới hạn số trong mỗi yêu cầu, máy cho biết cần chia thành mấy yêu cầu và chuẩn bị yêu cầu đầu tiên.
- **Kết quả tìm kiếm:** mô tả trang đầy đủ hơn bằng nhiều ngôn ngữ.
- **Logo và QR đúng chỗ:** với vị trí «Tự động», chúng nằm trong khoảng trống của vé. Nếu che một số, bản xem trước sẽ cảnh báo.
- **Cách ghi giá:** giá vé và máy tính nhận diện thêm nhiều tiền tệ, như «kr. 5» hoặc «50.000đ». Giá ghi sai bị từ chối thay vì bị đoán.
- **Phiếu ăn theo kích cỡ:** với bảng giá có hai kích cỡ, mỗi kích cỡ sẽ có một phiếu ăn kèm giá riêng.
- **Bốc thăm và giấy phép:** hướng dẫn và câu hỏi thường gặp giải thích drand, và nhắc rằng ở Bồ Đào Nha cần thống nhất phương pháp với chính quyền thành phố trước khi bán.
- **Thẻ người thắng:** nhận mã định danh của đợt bốc thăm, và chú thích dễ đọc ở mọi ngôn ngữ.
- **Bảng điều khiển chủ sở hữu:** các mục tiêu đang soạn không còn bị mất, và một lần gián đoạn ngắn của cơ sở dữ liệu không để lại khoảng trống trong thống kê.
- **Tạo vé đơn giản hơn:** chỉ hiện phần cần thiết; phần còn lại nằm trong «Thêm tùy chọn» và «Danh sách và chia sẻ», tự mở khi cần. Mỗi bước hoàn tất có dấu tích, trang cho biết còn thiếu gì để tạo và sau khi tải về sẽ gợi ý bảng đối soát và bốc thăm.
- **Phần đầu trang gọn hơn:** bình luận và báo lỗi chuyển vào menu, chân trang có liên kết giấy phép.
- Trang chủ nay cho thấy trong bốn thẻ bạn làm được gì, liệt kê riêng các ưu điểm và mô tả từng công cụ.
- Tiêu đề và mô tả trên công cụ tìm kiếm nay nói trước về trình tạo vé số và ít nhắc Canva hơn.

### Đã sửa
- **Vé trong thư viện theo ngôn ngữ đã chọn**: "Số", "Tên:", "ĐT:" và văn bản mẫu trước đây luôn bằng tiếng Bồ Đào Nha. Các chữ "Đ", "Ď" và "ď" không còn in thành ô vuông. Hình thu nhỏ trong phần chọn mẫu cũng thay đổi theo ngôn ngữ.
- **Trang web an toàn hơn**: giới hạn mới cho tệp và hình ảnh quá lớn, PDF bị hỏng và quá nhiều yêu cầu. Địa chỉ IP không còn xuất hiện trong nhật ký máy chủ, và trang QR cảnh báo rằng vé sao chép cũng hiển thị cùng mã.
- **Hai đợt bốc thăm cùng lúc:** mỗi thẻ trình duyệt có công việc riêng và các mẫu không còn lẫn vào nhau.
- **Tải lại trang:** tiền tố, các số cần bỏ qua, tên và mọi tùy chọn khác đều được giữ.
- **Mạng rớt giữa chừng:** việc tạo sẽ báo và tự tiếp tục, lỗi không còn làm trang trắng hay xóa nội dung đã nhập.
- **Thông báo khi mất mạng:** công cụ cho biết điều gì thất bại, và bản xem trước trở lại khi có kết nối.
- **Thông báo hết phiên:** chỉ hiện với người bị mất tệp, không bao giờ hiện ở trang không tạo gì.
- **Vé trong thư viện:** tiêu đề dài không còn nằm dưới số, các giải thưởng dùng cùng một kiểu chữ, dễ đọc kể cả khi có 10 giải.
- **Áp phích dễ đọc hơn:** tên hội và các dòng tự do đọc rõ ở mọi mẫu, khi thiếu tiêu đề sẽ cho biết còn thiếu gì.
- **Lịch hoạt động:** mỗi ngày một dòng thẳng hàng, các lựa chọn dùng màu của giao diện.
- **Chữ lớn và điện thoại:** chạm vào ô nhập trên iPhone không còn phóng to trang, chữ gấp đôi cũng không phải kéo ngang.
- **Điều hướng bằng bàn phím:** đường viền tiêu điểm thấy rõ ở đầu trang với mọi giao diện, đầu trang không còn thành hai dòng.
- **Bản sao lưu:** gồm các mã của "Mục đã lưu của tôi" và các mẫu chia sẻ qua liên kết.
- **Liên kết bốc thăm:** luôn dẫn đến kết quả đã hiện trên màn hình, kể cả khi sau đó bạn sửa các ô.
- **Tệp của phiên:** không còn biến mất sau 30 phút khi trang đang được dùng.
- **Đổi mẫu khi máy chủ đang bận:** hoặc đổi toàn bộ, hoặc giữ nguyên như cũ; hai mẫu không còn lẫn vào nhau.
- **“Mục đã lưu của tôi”:** luôn lưu đúng những gì trên màn hình và khôi phục mọi tùy chọn, gồm mã QR, chữ ký và dấu cắt.
- **Bảng giá:** cảnh báo ngay cạnh ô khi giá không hợp lệ, và đổi dịp không còn xóa các món đã có giá hoặc ảnh.
- **Bảng giá hoặc thiết kế được chia sẻ:** mở liên kết không còn xóa thứ bạn đang chuẩn bị; bạn có thể quay lại bản của mình.
- **Thẻ người thắng cuộc:** tên giải và con số dài không còn bị cắt.
- **Trình đọc màn hình và bàn phím:** các số trúng được đọc lên, và ảnh của món trong bảng giá thêm được mà không cần chuột.
- **Trình chỉnh sửa bằng ngôn ngữ khác:** mẫu ban đầu hiện bằng ngôn ngữ của trang web.
- **Ví dụ đã giải:** hướng dẫn nói rõ trường hợp là giả định và các phép tính đúng.
- **Các trang hỗ trợ:** nhật ký thay đổi thu gọn các phiên bản cũ, “Liên hệ” luôn chỉ ra một cách dùng được, và “Không tìm thấy trang” dẫn về trang chủ và các hướng dẫn.
- **Số nằm giữa các chữ khác:** nếu số mẫu nằm cùng hộp văn bản với các chữ khác, các chữ đó giữ nguyên chỗ và số không còn in đè lên.
- **Tệp chữ số khi dùng thiết kế có sẵn:** người dùng thư viện không còn thấy mục này là bắt buộc.
- **Văn bản có "0001":** thư viện giải thích cần sửa gì khi một đoạn chữ dễ lẫn với số vé.
- **Phiếu đặt hàng cho nhà in:** không còn ghi "chỉ đen trắng" khi vé in màu, và đọc được bằng tiếng Nga, Hy Lạp, Trung, Nhật và Hàn.
- **Bản sao lưu:** khi sang năm mới cũng được thay sau 8 tuần.
- **Hướng dẫn:** mọi chủ đề đều nằm trên trang, nên tính năng tìm kiếm của trình duyệt tìm được.
- **Video:** những video trắng xóa trước khi phát nay đã có ảnh bìa.
- **Số ít và số nhiều:** khi chỉ có một vé, nay hiển thị “1 số” và “1 trang”, và dung lượng tệp dùng dấu phẩy hoặc dấu chấm theo ngôn ngữ của bạn.
- **Tiền trong máy tính:** ở Bồ Đào Nha viết là “1500,00 €”, và lợi nhuận hiển thị đúng tỷ lệ phần trăm đã đưa vào phép tính.
- **Lịch hoạt động:** bắt đầu từ ngày hôm nay ở nơi bạn đang ở, và “Thêm ngày” không còn lặp ngày.
- **Tiêu đề áp phích:** đọc được với bất kỳ màu nào bạn chọn.
- **Liên kết và mã:** khi không thể lưu hoặc mở, thông báo nói đúng như vậy, và liên kết không phải của một thiết kế không còn gây lỗi bất ngờ trong trình chỉnh sửa.
- **Không có JavaScript:** thông báo hiện bằng ngôn ngữ của trang, và có cả liên kết đến Điều khoản, Quyền riêng tư và nhật ký thay đổi.
- **Chính sách quyền riêng tư:** cho biết tên đặt cho mục đã lưu cũng được giữ trên máy chủ khi bạn yêu cầu mã.
- **Giấy phép ở Brazil:** trong tiếng Bồ Đào Nha của Brazil, hướng dẫn, câu hỏi thường gặp và thông báo của trình tạo đều dẫn đến Ministério da Fazenda, thay vì chính quyền thành phố.
- **Phiên hết hạn:** trang thông báo và gỡ nút tải xuống không còn hoạt động.
- **Xem trước:** tiêu đề hiển thị các số có trên tờ, kể cả khi có số bị bỏ qua và sê-ri, và khi máy chủ bận thì tự thử lại.
- **Nhiều vé trên một tờ:** khi có hơn 24, «Tạo PDF» luôn yêu cầu xác nhận.
- **Mẫu bị xoay 90 độ hoặc cắt xén:** các số được in đúng, hoặc trang cho biết vì sao PDF không dùng được.
- **Sê-ri giống nhau:** «a-» và «A-» không còn xóa file của nhau, và tiền tố có dấu gạch chéo cũng đã hoạt động.
- **Tên đợt bốc thăm trên QR:** chữ có dấu được giữ lại dưới dạng không dấu, thay vì biến mất.
- **Giá trị không hợp lệ:** một số gây lỗi bất ngờ; giờ thông báo cho biết cần sửa gì.
- **Trình chỉnh sửa vé:** đường viền theo các chữ đã xoay, và «Nhân đôi» tôn trọng giới hạn hình ảnh.
- **Áp phích mẫu:** giữ đúng khổ, màu, logo và nền bạn đã chọn.
- **Bảng giá không mất dữ liệu:** những gì bạn gõ trong lúc ảnh đang được xử lý vẫn được giữ, và tiêu đề cùng combo theo đúng ngôn ngữ.
- **Bốc thăm nhiều giải:** mã drand đi đúng giải, và ô trống không còn được tính là số 0.
- **Chỉ một vé:** số tiền cần gây quỹ hiển thị «1 vé», và thông báo không còn từ có «(s)».
- **Ứng dụng Windows (phiên bản tới):** đổi giao diện hoặc ngôn ngữ không còn đóng bảng giá, áp phích, lịch hay trình chỉnh sửa; thoát khi còn thay đổi chưa lưu sẽ hỏi trước. Các file đã lưu mở lại y như cũ.
- **Chính sách bảo mật:** giải thích điều gì xảy ra khi bạn xem video YouTube trên blog.
- **Sê-ri trên các thiết kế có sẵn:** tiền tố («A-») nằm gọn trong ô số và trên cuống vé, không che chữ «Số».
- **Thông báo phiên:** «sắp hết hạn» không còn hiện khi bạn đang gõ trong trình tạo.
- **Ảnh trong áp phích và trình chỉnh sửa:** thông báo khi ảnh bị từ chối nêu đúng giới hạn, và trình chỉnh sửa không bao giờ vượt quá 5 ảnh.
- **Bảng giá trong ứng dụng Windows (phiên bản tới):** mở file hoặc chọn dịp khác không còn xóa công việc mà không hỏi.
- **Văn bản:** đã sửa tiếng Bồ Đào Nha Brazil, nhãn nhận hàng bằng tiếng Nga, Ba Lan và Ukraina, và phần hướng dẫn nói về tràn lề.
- **Trợ năng và giao diện:** tương phản tốt hơn ở một số chủ đề, các lựa chọn dễ chạm hơn trên điện thoại, hỗ trợ trình đọc màn hình và bàn phím tốt hơn, và trang không còn trượt ngang vì tên dài trong bình luận hay trên Safari.
- **Trình tạo và QR:** thông báo lỗi nêu đúng giới hạn, có cảnh báo khi tên buổi xổ số mất chữ trên trang QR, mã bị sửa không còn trông như đã xác nhận, thư viện mẫu cho biết sẽ có bao nhiêu PDF và bản xem trước được làm lại khi tải lại mẫu.
- **Tệp tải về:** tên theo ngôn ngữ của trang.
- **Bảng giá, lịch và trình sửa:** với hai cỡ không còn gì chồng lên nhau, giờ và nhãn dễ đọc hơn, trang tiếng Hindi mở ra không báo lỗi, hoạt động mới bắt đầu vào ngày được tính, mỗi thẻ giữ bảng giá riêng, liên kết cũ không còn hiện sau khi sửa và có thể gõ chiều rộng, chiều cao, cỡ chữ trong trình sửa.
- **Văn bản:** sửa tên nút trong tiếng Ukraina, Đức và Thụy Điển, tiếng Bồ Đào Nha Brazil không còn sót cách nói của Bồ Đào Nha, tin nhắn tiếng Trung không còn gọi vé là xổ số nhà nước và các hướng dẫn dùng tiền tố mà trình tạo chấp nhận.
- Ứng dụng Windows: trong trình chỉnh sửa, số đo không hợp lệ được sửa ngay thay vì làm đứng bản thiết kế; trong lịch, hoạt động mới bắt đầu từ ngày đầu tiên được tính và nhãn “Không tính” hiện đầy đủ.
- Trong tiếng Hà Lan, Ý, Romania và Catalunya, văn bản nay xưng hô với người đọc thống nhất ở mọi nơi: giao diện, hướng dẫn và trang trợ giúp.

## 3.104.0 — 2026-12-04

### Mới
- **Từ điển lỗi trong bảng quản trị** (tab "Erros"): mỗi dấu hiệu trong sổ lỗi giờ đây có một giải thích bằng ngôn ngữ đơn giản về ý nghĩa thường gặp của nó và liệu chủ sở hữu có thể bỏ qua hay cần kiểm tra mã nguồn, bên cạnh loại, tuyến, lớp và vị trí đã hiển thị. Không có dữ liệu mới: nó chỉ diễn giải những gì bảng đã có.

## 3.103.0 — 2026-12-03

### Cải thiện
- **Thêm tên quốc gia và tên bot trong số liệu thống kê:** báo cáo hàng ngày và bảng quản trị giờ hiển thị tên của mọi quốc gia (trước đây chỉ khoảng 20 quốc gia có tên) và, với lượt truy cập của bot, tên của các bot đã biết (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot hoặc "Bot khác"). User-Agent gốc không bao giờ được lưu: chỉ tên này từ một danh sách đóng mới đến được số liệu thống kê.

## 3.102.0 — 2026-12-03

### Mới
- **Trang mới “Câu hỏi thường gặp”** (`/perguntas-frequentes`, trong menu “Trợ giúp”): 12 câu hỏi và trả lời thực tế về dịch vụ — có miễn phí không, tài khoản, chuyện gì xảy ra với tệp đã tải lên, giới hạn số và kích thước, mã QR trên vé chứng minh điều gì, việc bốc thăm được kiểm chứng ra sao, di động và cài làm ứng dụng, các ngôn ngữ, ứng dụng Windows và giấy phép bốc thăm. Trong cả 23 ngôn ngữ, với dữ liệu có cấu trúc `FAQPage`.

## 3.101.0 — 2026-12-03

### Mới
- **Máy tính lợi nhuận vé số** (`/calculadora-de-rifa`): công cụ lập kế hoạch chỉ chạy trên trình duyệt để tính lợi nhuận trước khi định giá vé — nhập chi phí giải thưởng, chi phí khác, giá vé và số vé dự kiến bán được, rồi xem doanh thu, lợi nhuận và số vé cần bán chỉ để trang trải chi phí.

## 3.100.0 — 2026-12-03

### Mới
- **Bảng thuật ngữ vé số mới** (`/glossario-de-rifas`): một trang tham khảo giải thích đơn giản các thuật ngữ của trang web và trình tạo — sê-ri và tiền tố, cuống vé, in tràn lề, phiếu kiểm soát, bốc thăm có thể kiểm chứng và hạt giống, thư viện mẫu, mẫu, dấu cắt, mã QR xác minh, số cần bỏ qua, tờ giấy và vé, lô trong API, bảng giá, phiếu đổi xu, tệp chữ số, thẻ nhận hàng và trình chỉnh sửa mẫu. Có liên kết từ menu «Trợ giúp» và mục lục «Cách làm».

## 3.98.0 — 2026-11-28

### Cải thiện
- **Hướng dẫn «Cách tổ chức bốc thăm cho hội nhóm» được viết lại**: không còn nhắc tới các đối tượng khác (câu lạc bộ, đội phòng cháy chữa cháy) ngay trong phần mở đầu; giờ nói về ban chấp hành báo cáo với đại hội toàn thể, điều lệ, hội phí và thủ quỹ kiểm tra sổ sách trước đại hội.

## 3.97.0 — 2026-11-27

### Cải thiện
- **Viết lại các hướng dẫn "Cách tổ chức bốc thăm cho trường học" và "…cho đội cứu hỏa"**: không còn dùng chung cấu trúc và câu chữ với các hướng dẫn khác theo từng đối tượng. Hướng dẫn trường học giờ nói về ai quyết định (hội phụ huynh hoặc ban giám hiệu), lịch học (họp phụ huynh, cuối học kỳ), và nhấn mạnh ngay trong nội dung chứ không chỉ trong một mẹo, rằng đừng bao giờ viết tên học sinh hay dữ liệu cá nhân khác lên vé. Hướng dẫn đội cứu hỏa nói về ban lãnh đạo hoặc chỉ huy của đội, một lý do cụ thể (xe, vòi, thiết bị bảo hộ), bán hàng từng nhà trong đồng phục và mã QR xác minh giúp giữ niềm tin của những người năm nào cũng mua.

## 3.96.0 — 2026-11-27

### Đã cải thiện
- **Hướng dẫn cho câu lạc bộ và lễ hội khu phố nay có nội dung riêng**: `/rifas-para-clubes` và `/rifas-para-festas` không còn lặp lại gần như cùng một đoạn văn như các hướng dẫn khác theo đối tượng; giờ đây nói về thực tế riêng của từng nơi — ban chấp hành và màu sắc của câu lạc bộ, nhà tài trợ; ban đại diện cư dân (hay chỉ một nhóm hàng xóm, không có hội đoàn chính thức) và ai chịu trách nhiệm về tiền cho đến lúc bốc thăm.

## 3.95.0 — 2026-11-27

### Đã sửa
- **Tiêu đề trang chủ sau khi tải xong**: chỉ hiện «Gerador de Rifas» thay vì tiêu đề đầy đủ mà máy chủ đã gửi cho người không chạy JavaScript; React giờ đặt lại tiêu đề đúng.
- **Lệch hình ảnh ở phần đầu trang**: việc tính xem vừa được gì bên cạnh tên ứng dụng có thể, trong một khoảnh khắc, làm phần đầu trang chuyển sang hai dòng và đẩy phần còn lại của trang xuống; đã tìm ra nguyên nhân thật (không phải quảng cáo) và sửa xong.

### Đã cải thiện
- **Trang chủ không còn mất phần giải thích và các hướng dẫn sau khi tải xong**: «Cách hoạt động», hướng dẫn sử dụng, video, «Giới thiệu» và các hướng dẫn «Cách làm» giờ cũng có trong nội dung trang, không chỉ trong menu «Trợ giúp».
- **Các ngôn ngữ tải song song**: việc lấy văn bản giao diện không còn phải chờ danh sách ngôn ngữ chỉ để quyết định ngôn ngữ của trang, giúp hiển thị nội dung đầu tiên nhanh hơn trên điện thoại và kết nối chậm.
- **Hướng dẫn «Cách tổ chức bốc thăm cho giáo xứ» có tiếng nói riêng hơn**: quyết định cùng hội đồng giáo xứ, lần bốc thăm có thể kiểm chứng như câu trả lời cho niềm tin của người mua, và không còn nêu tên một cơ quan địa phương cụ thể (tùy theo khu vực).

## 3.94.0 — 2026-11-26

### Đã sửa
- **Chữ nhỏ trong bảng thư viện mẫu, trên điện thoại**: trong bảng "Không có mẫu? Chọn một mẫu từ thư viện", danh sách "Bao nhiêu giải thưởng", định dạng ngày và ô "văn bản trước ngày" hiển thị cỡ chữ 14 px, như ba ô đã được sửa ở phiên bản trước. Giờ đã đạt tối thiểu 16 px.
- **Bước 2 chỉ ghi "(bắt buộc)" khi thực sự còn thiếu**: khi chọn một mẫu từ thư viện (đã có sẵn các chữ số), tiêu đề bước 2 không còn ghi "(bắt buộc)" khi ô đó đã được điền.

### Cải thiện
- **Mô tả trang chủ không còn yêu cầu Canva**: mô tả hiển thị trên công cụ tìm kiếm trước đây chỉ nói về mẫu Canva; giờ cũng nói rằng có thể chọn một mẫu có sẵn từ thư viện mà không cần Canva.

## 3.93.0 — 2026-11-26

### Đã sửa
- **Chữ nhỏ ở ba ô trên điện thoại**: các ô số tối đa mỗi tệp, màu số và tên tệp hiển thị chữ nhỏ hơn 16 px, khiến iOS Safari tự động phóng to khi lấy nét. Giờ chúng có cùng kích thước với các ô bên cạnh.

### Cải thiện
- **"Giới thiệu" nay cho biết ai làm ra Trình tạo vé số**: khi người điều hành dịch vụ được xác định (cùng cài đặt với Điều khoản và Quyền riêng tư), trang "Giới thiệu" nay cho biết ai đã tạo và duy trì nó, và ứng dụng Windows ra đời trước.

## 3.92.0 — 2026-11-26

### Đã sửa
- **Văn bản bước 4 («Nơi lưu») trên trang web**: hướng dẫn và trang chủ ghi «chọn thư mục lưu các tệp PDF», điều này chỉ đúng với ứng dụng Windows — trên trang web, các tệp được trình duyệt tự động tải xuống. Văn bản của trang web không còn nhắc đến thư mục nào nữa.

## 3.91.0 — 2026-11-26

### Cải thiện
- **Thư viện mẫu giờ có cùng mức độ nổi bật như việc tải lên mẫu**: trên trang chủ, việc chọn một mẫu đã có sẵn (không cần Canva) không còn là liên kết phụ ẩn dưới phần tải PDF lên — giờ đây nó có một khung nổi bật tương đương.
- **Nhiều liên kết hơn giữa các trang**: hướng dẫn về bốc thăm và bảng giá giờ liên kết đến công cụ riêng của chúng (`/sorteio`, `/precario`) thay vì đến trình tạo vé số, và trang chủ giờ cũng liên kết đến mục lục hướng dẫn "Cách làm" (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Đã sửa
- **Trang tiếng Bồ Đào Nha không còn tự đổi ngôn ngữ**: khi vào một địa chỉ không có tiền tố (`/`, `/tutorial`, …) mà trình duyệt không báo ngôn ngữ là tiếng Bồ Đào Nha — trường hợp của nhiều trình thu thập dữ liệu tìm kiếm và một số trình duyệt — trang web sẽ tự viết lại URL và toàn bộ nội dung sang tiếng Anh. Địa chỉ không tiền tố giờ luôn có nghĩa là tiếng Bồ Đào Nha, đúng như thiết kế; 21 ngôn ngữ có tiền tố vẫn hoạt động như trước. `robots.txt` cũng không còn chặn hoàn toàn `/api/linguas`, `/api/textos`, `/api/guia(s)` và tài liệu API công khai (`/api/v1/docs`), để các công cụ tìm kiếm có thể hiển thị và lập chỉ mục trang đúng cách.

### Cải thiện
- **Bộ chọn ngôn ngữ nhanh hơn**: tên gốc của các ngôn ngữ trong bộ chọn (như «Tiếng Việt» hay «Čeština») giờ dùng phông chữ hệ thống thay vì phông chữ thương hiệu, nên trang không còn phải tải thêm glyph chỉ để hiển thị chúng — điều trước đây làm chậm văn bản chính và đôi khi làm nó xô lệch.

## 3.89.0 — 2026-11-26

### Cải thiện
- **Thêm ba thư viện hình viền nữa trong bảng giá: Tabler Icons, Lucide và Material Symbols** (không yêu cầu ghi công): hơn 100 mặt hàng có thêm lựa chọn thay thế từ các thư viện này, được chọn từng cái một để thể hiện đúng mặt hàng (khác với các thư viện trước, không có cách nào tự động tìm ra chúng). Khác với hình ảnh màu, các hình này được tô theo màu chữ hiện tại — của trang web, ứng dụng Windows, hoặc giấy đã chọn trong PDF — để không bao giờ trở nên vô hình trên giao diện tối hoặc giấy tối màu.

## 3.88.0 — 2026-11-21

### Cải thiện
- **Thêm hai thư viện hình ảnh trong bảng giá: Twemoji và OpenMoji**: chúng gia nhập cùng Noto Emoji và Fluent Emoji 3D, không thay thế bất kỳ hình ảnh nào đã có — bộ chọn giờ đây nhóm các hình ảnh theo thư viện, kèm tên của từng thư viện. Twemoji (CC BY 4.0) và OpenMoji (CC BY-SA 4.0) yêu cầu ghi công tác giả, xuất hiện trong Chính sách quyền riêng tư và, chỉ khi thực sự dùng một trong các hình đó, ở chân trang của PDF và nhãn lấy hàng được tạo ra.

## 3.87.0 — 2026-11-21

### Cải thiện
- **Thêm hình ảnh để chọn trong bảng giá, từ Fluent Emoji 3D của Microsoft (giấy phép MIT, không yêu cầu ghi công)**: cả 93 mặt hàng trong danh mục đều có thêm, bên cạnh hình Noto Emoji như trước, một lựa chọn kiểu 3D ở bất cứ đâu có sẵn cho mã đó — không có hình nào trong số hình hiện có bị thay thế.

## 3.86.0 — 2026-11-21

### Cải thiện
- **Khoảng cách giữa các vé và dấu cắt giữa mỗi vé**: bật dấu cắt giờ đây biến khoảng trống trước kia chỉ làm lề to ra thành khoảng cách giữa các vé, và dấu cắt (trước kia chỉ ở lề tờ giấy) giờ cũng xuất hiện giữa mỗi vé.

## 3.85.0 — 2026-11-21

### Đã sửa
- **Trang 404 thật**: liên kết sai hiển thị trình tạo bị ẩn dưới trạng thái 404. Giờ đây trang «Không tìm thấy trang» thật, đã dịch, xuất hiện kèm liên kết quay lại.
- **Biểu tượng dự phòng (favicon.ico)**: cho các công cụ cũ chỉ kiểm tra đường dẫn đó.

## 3.84.0 — 2026-11-21

### Mới
- **Mẫu "Sinh nhật" trong thư viện mẫu và bảng giá**: bóng bay, dây cờ và confetti màu hồng, ngọc lam và vàng — mẫu thứ 25 góp mặt cùng các mẫu hiện có, để tiệc sinh nhật có phong cách riêng trên vé số, bảng giá và phiếu.

## 3.83.0 — 2026-11-21

### Cải thiện
- **Thêm nhiều hình để chọn cho mỗi món trong bảng giá**: mỗi món trong danh mục giờ có thể có tới 8 hình (trước là 5) — cả 93 món đều có thêm ít nhất một lựa chọn mới phù hợp (nước có thêm sóng biển, cà phê có thêm mate, bánh có thêm giấy confetti…).

## 3.82.0 — 2026-11-20

### Đã sửa
- **Lề không đều khi lấp đầy tờ giấy với ít vé hơn mức tối đa**: yêu cầu ít vé mỗi tờ hơn mức tối đa khiến chúng dồn lên góc trên trái, toàn bộ khoảng trống dồn xuống dưới phải — đường cắt thẳng bằng máy cắt giấy không còn thẳng hàng. Giờ chúng luôn được căn giữa, với lề bằng nhau ở cả bốn phía.

## 3.81.0 — 2026-11-20

### Mới
- **Nhãn nhận hàng**: trả tiền ở một chỗ, nhận ở chỗ khác? Ở trang bảng giá, mỗi món thành một nhãn có hình, tên, giá (nếu muốn) và khu vực nhận (quầy bar, bếp…), với số bản bạn chọn, 24 nhãn mỗi tờ A4 kèm đường cắt và một màu cho mỗi khu vực. Một combo cho ra một nhãn cho mỗi món, mỗi nhãn ở khu vực của mục tương ứng (trang web và ứng dụng Windows; kèm hướng dẫn và video).

## 3.80.0 — 2026-11-20

### Mới
- **Combo giữa các mục trong bảng giá**: gộp 2 đến 4 món trong danh mục, kể cả từ các mục khác nhau (ví dụ một bánh mì kẹp và một đồ uống), thành một giá. Combo hiện trong mục mới «Combo và thực đơn», với hình các món cạnh nhau, và có thể đặt tên riêng (trang web và ứng dụng Windows).

## 3.79.0 — 2026-11-20

### Mới
- **Màu sắc và logo trong bảng giá**: bạn có thể đổi màu chính, màu nhấn và màu giấy của thiết kế (giá tự điều chỉnh để luôn đọc được) và đặt logo của hội bạn (PNG hoặc JPG) ở đầu trang, bên trái hoặc bên phải, hay ở chân trang (trang web và ứng dụng Windows). Màu sắc và vị trí được giữ trong tệp bảng giá và liên kết chia sẻ; logo chỉ dùng để vẽ bản xem trước và PDF và không bao giờ được lưu.

## 3.78.0 — 2026-11-20

### Mới
- **Tối đa 5 hình để chọn cho mỗi món**: trong bảng giá, bấm vào hình của một món trong danh mục và chọn hình bạn thích nhất trong tối đa 5 hình (nước có thể là giọt nước, vòi nước, đá hoặc ly…). Lựa chọn hiện trong PDF và được giữ trong tệp bảng giá và liên kết chia sẻ (trang web và ứng dụng Windows).

## 3.77.0 — 2026-11-20

### Cải thiện
- **Danh sách và dòng bảng giá gọn gàng hơn**: mọi danh sách thả xuống trên trang giờ trông giống các ô khác, với mũi tên theo giao diện (sáng và tối). Trong bảng giá, dấu × để bỏ một món và nút ảnh chiếm ít chỗ hơn nhiều, giá không còn nhảy xuống dòng thứ hai và trên điện thoại tên nằm trên, các ô nằm dưới.

## 3.76.0 — 2026-11-20

### Mới
- **Ảnh riêng trong bảng giá**: ở mỗi món, bạn có thể bấm «Ảnh» và đặt hình của mình (PNG hoặc JPG) thay cho biểu tượng (tối đa 20 ảnh mỗi bảng giá; trang web và ứng dụng Windows). Ảnh được thu nhỏ trên máy của bạn và chỉ dùng để vẽ bản xem trước và PDF: không lưu trên máy chủ, trong tệp bảng giá hay trong liên kết chia sẻ.

## 3.75.0 — 2026-11-20

### Mới
- **Chia sẻ bảng giá bằng liên kết** (trên trang web, khi dịch vụ có cơ sở dữ liệu): «Chia sẻ bằng liên kết» ở trang bảng giá tạo một liên kết mà ai cũng mở được để xem và tiếp tục bảng giá của bạn (văn bản, món, giá và thiết kế). Bảng giá được lưu 90 ngày sau lần truy cập cuối, không có gì về người chia sẻ; Chính sách quyền riêng tư đã được cập nhật.

## 3.74.0 — 2026-11-20

### Mới
- **Hai cỡ trong bảng giá**: bật «Hai cỡ (hai giá cho mỗi món)» (trang web và ứng dụng Windows) để ghi hai giá cho mỗi món (ví dụ cỡ nhỏ và cỡ lớn, hoặc món lẻ và suất ăn). Hai cột được căn thẳng hàng, với tên bạn chọn ở phía trên (mặc định «Nhỏ» và «Lớn»), và được lưu trong tệp bảng giá.

## 3.73.0 — 2026-11-20

### Mới
- **Thẻ để bàn**: ở định dạng của bảng giá, chọn «Thẻ để bàn (4 thẻ trên một tờ A4)» (trang web và ứng dụng Windows) và bảng giá được xuất thành thẻ A6, bốn thẻ trên một tờ A4 kèm đường cắt nét đứt, sẵn sàng in và cắt để đặt lên bàn (tối đa 12 món).

## 3.72.0 — 2026-11-20

### Mới
- **Bảng giá «bảng đen»**: một thiết kế mới trong danh sách «Dịp và chủ đề» (và trong ứng dụng Windows): nền xanh lá đậm của bảng đen trường học, khung gỗ và chữ phấn (trắng và vàng), rất hợp cho quầy hàng, hiên quán hay lớp học.

## 3.71.0 — 2026-11-20

### Mới
- **Phiếu xu có số** (trong bảng giá, với tiền tệ tự đặt; và «Extras → Bảng giá… → Phiếu có số…» trong ứng dụng Windows): chọn mỗi phiếu trị giá bao nhiêu xu, tiêu đề và ghi chú, xem phiếu theo thiết kế của bảng giá rồi tạo. Tiếp tục ở trình tạo vé số, nơi đánh số phiếu với sê-ri, mã QR xác minh và tờ in sẵn sàng.

## 3.70.0 — 2026-11-20

### Mới
- **Trình tạo bảng giá cho sự kiện** (`/precario`, và «Extras → Bảng giá…» trong ứng dụng Windows): chọn dịp (dịp hợp thời điểm được gợi ý) và các món từ danh mục có hình, nhập giá bằng tiền tệ nước bạn hoặc tiền tệ tự đặt (xu…), rồi tải PDF (hoặc hình ảnh) sẵn sàng để in, khổ A5, A4 hoặc A3 và với 24 thiết kế của thư viện. Cũng có hướng dẫn mới: «Cách làm bảng giá cho sự kiện».

## 3.69.0 — 2026-11-19

### Mới
- **Tiếng Bồ Đào Nha của Brazil** (`/pt-br`): trang web, các hướng dẫn và trang pháp lý nay cũng có bằng tiếng Bồ Đào Nha của Brazil, với từ vựng riêng, Chính sách quyền riêng tư điều chỉnh theo LGPD của Brazil và tự chọn ngôn ngữ khi trình duyệt đặt pt-BR. Tiếng Bồ Đào Nha của Bồ Đào Nha giữ nguyên, địa chỉ không có tiền tố.

## 3.68.0 — 2026-11-19

### Mới
- **Ba hướng dẫn mới, theo chủ đề** (không theo đối tượng): cách đánh số vé, cách bốc thăm có thể kiểm chứng (dẫn tới trang «Bốc thăm») và nên làm bao nhiêu vé, giá bao nhiêu. Có trong «Tất cả hướng dẫn» (`/como-fazer`), bằng 22 ngôn ngữ.

## 3.67.0 — 2026-11-19

### Mới
- **Mục lục hướng dẫn «Cách làm»** (`/como-fazer`): một trang liệt kê mọi hướng dẫn kèm tóm tắt; mỗi hướng dẫn kết thúc bằng liên kết tới các hướng dẫn khác. Cũng có trong menu «Trợ giúp» («Tất cả hướng dẫn»).
- Các hướng dẫn và mục lục cho Google biết đường dẫn của chúng (Trang chủ › Cách làm › hướng dẫn) để có thể hiển thị trong kết quả.

## 3.66.0 — 2026-11-19

### Mới
- **Lời mời để lại bình luận:** sau khi tải vé rút thăm, một thông báo kín đáo hiện ra (mỗi thiết bị một lần) mời bạn để lại bình luận, ẩn danh nếu muốn. Bạn có thể đóng bằng “Để sau”.

## 3.65.0 — 2026-11-19

### Cải thiện
- **Trang nhẹ hơn và an toàn hơn:** nếu bạn chỉ tạo vé rút thăm, bạn tải về ít hơn 24 % mã (bảng quản trị, trình soạn mẫu và trang rút thăm chỉ tải khi bạn mở). Trang giờ cũng gửi tiêu đề bảo mật và phản hồi trình kiểm tra liên kết và bản xem trước khi chia sẻ.

## 3.64.0 — 2026-11-19

### Mới
- **Sao lưu hằng tuần dữ liệu bảng quản trị:** mỗi thứ Hai dịch vụ lưu, trong kho lưu trữ của cùng nhà cung cấp với cơ sở dữ liệu, một bản sao của lịch sử, mục tiêu, nhật ký thao tác, bình luận và văn bản SEO (8 tuần gần nhất), kèm script để khôi phục.

## 3.63.0 — 2026-11-19

### Mới
- **Hiệu năng thực của trang trong thống kê:** bảng quản trị hiển thị theo ngày trang mất bao lâu để hiện ra, nội dung dịch chuyển bao nhiêu và mất bao lâu để phản hồi một cú nhấp, đo trong trình duyệt của khách truy cập (điện thoại và máy tính). Chỉ ba con số ẩn danh mỗi lượt; Chính sách quyền riêng tư đã được cập nhật.

## 3.62.0 — 2026-11-19

### Mới
- **Nguồn lượt truy cập trong thống kê:** bảng quản trị giờ hiển thị lượt truy cập đến từ đâu, theo các nhóm chung (tìm kiếm, mạng xã hội, email, trang khác hoặc trực tiếp) và theo chiến dịch (utm_source), để đo hiệu quả một đợt quảng bá. Địa chỉ trang nguồn và IP không bao giờ được lưu; Chính sách quyền riêng tư đã được cập nhật.

## 3.61.0 — 2026-11-19

### Mới
- **Nhật ký thao tác trong bảng quản trị:** ai đã làm gì và khi nào trong bảng được lưu 400 ngày (đăng nhập, bình luận bị xóa hoặc ẩn, khóa API, văn bản SEO, mục tiêu), không có dữ liệu khách truy cập hay mật khẩu.

## 3.60.0 — 2026-11-19

### Mới
- **Mục tiêu hằng ngày trong bảng quản trị:** người phụ trách đặt mục tiêu cho mỗi ngày (phiên, lượt tạo, số đã tạo, lượt tải…) và xem ngày gần nhất có đạt không, mức trung bình 7 ngày và đạt trong bao nhiêu ngày; báo cáo email hằng ngày có cùng phần này.

## 3.59.0 — 2026-11-19

### Mới
- **Trạng thái bình luận trong bảng quản trị:** người phụ trách có thể đánh dấu từng bình luận là đã đọc, yêu thích hoặc ẩn (bình luận bị ẩn biến mất khỏi trang công khai nhưng không bị mất), lọc theo trạng thái và xem còn bao nhiêu chưa đọc.

## 3.58.0 — 2026-11-19

### Mới
- **Hạn mức lưu trữ miễn phí trong bảng quản trị:** hiển thị dịch vụ đã dùng bao nhiêu trong 750 giờ Render mỗi tháng (kèm dự báo đến cuối tháng) và cơ sở dữ liệu chiếm bao nhiêu dung lượng trong gói miễn phí của Neon, có cảnh báo trong báo cáo email hằng ngày trước khi hạn mức hết.

## 3.57.0 — 2026-11-19

### Mới
- **Dấu phiên bản trên biểu đồ bảng quản trị:** mỗi biểu đồ theo ngày đánh dấu ngày một phiên bản mới của ứng dụng xuất hiện (và báo cáo hằng ngày nói rõ phiên bản nào), để gắn mức tăng lỗi hoặc thời gian phản hồi với bản cập nhật gây ra nó.

## 3.56.0 — 2026-11-19

### Mới
- **Tóm tắt hằng tuần và hằng tháng qua email cho người phụ trách trang:** thứ Hai nhận tóm tắt của tuần và ngày 1 nhận tóm tắt của tháng, với tổng số so với kỳ trước và hình thu nhỏ của từng ngày. Chúng đọc từ lịch sử vĩnh viễn. Chỉ có số đếm.

## 3.55.0 — 2026-11-19

### Mới
- **Cảnh báo email tức thì cho người phụ trách trang:** khi có chuỗi lỗi máy chủ, động cơ khởi động lại, bộ nhớ gần giới hạn hoặc cơ sở dữ liệu không phản hồi, cảnh báo đến ngay (không chờ báo cáo hằng ngày và không lặp lại trong 6 giờ). Chỉ có số đếm.

## 3.54.0 — 2026-11-19

### Mới
- **Lịch sử vĩnh viễn trong bảng quản trị:** sau nửa đêm, bản tóm tắt của mỗi ngày được lưu lại, nên diễn biến theo ngày giờ hiển thị được nhiều tháng và tới 2 năm (trước đây chỉ 90 ngày). Chỉ có số đếm, như phần còn lại của bảng.

## 3.53.0 — 2026-11-19

### Mới
- **Báo cáo hằng ngày qua email cho người phụ trách trang:** mỗi ngày, ngay sau nửa đêm, một email gửi đến với mọi thứ đã ghi nhận trong ngày vừa kết thúc (mức sử dụng, người dùng, lỗi và tài nguyên máy chủ), so với trung bình 7 ngày trước, để theo dõi ứng dụng mà không cần mở bảng quản trị. Chỉ có số đếm: không bao giờ có dữ liệu của khách truy cập.

## 3.52.0 — 2026-11-19

### Cải thiện
- **Bình luận không còn lưu địa chỉ IP:** thay cho IP, chỉ lưu quốc gia nơi bình luận được gửi (chỉ người phụ trách trang xem được). Địa chỉ IP không còn được lưu: IP của các bình luận trước đã bị xóa và Chính sách quyền riêng tư đã được cập nhật.

## 3.51.0 — 2026-11-19

### Mới
- **Bình luận:** trang «Bình luận» nơi mọi người xem người khác nghĩ gì về trình tạo, và trang để để lại bình luận của bạn: có thể ẩn danh hoặc hiện tên (không có tên sẽ hiện «Khách số …»). Địa chỉ IP chỉ được lưu cho người phụ trách trang, để chặn lạm dụng, không bao giờ hiển thị và bị xóa sau 90 ngày.
- **Báo cáo sự cố:** trang mới để mô tả lỗi; khi bấm «Mở», lỗi được tạo trực tiếp trên GitHub của dự án, không cần tài khoản (IP của bạn không được gửi và thông tin kỹ thuật của trình duyệt chỉ gửi nếu bạn đính kèm).
- Hai trang và các nút «Bình luận» và «Báo cáo sự cố» hiển thị rõ ở đầu trang, menu và chân trang; Chính sách quyền riêng tư (22 ngôn ngữ) giải thích những gì được lưu.

## 3.50.0 — 2026-11-18

### Cải thiện
- **Đầu trang tự thích ứng với màn hình:** mọi tùy chọn nằm sát phải trên một hàng, không có khoảng trống, và khi màn hình thu nhỏ chúng lần lượt chuyển vào menu «hamburger» (trước hết là chế độ sáng/tối và giao diện, cuối cùng là ủng hộ). Trên điện thoại chỉ còn tên ứng dụng và nút menu, mở ra các trang, trợ giúp, chia sẻ và cài đặt.

## 3.49.0 — 2026-11-18

### Mới
- **Bảng điều khiển với diễn biến từng ngày:** chế độ xem mới «Diễn biến theo ngày» hiển thị, tối đa 90 ngày, mọi thứ máy chủ lưu trong cơ sở dữ liệu (phiên, lượt tạo, số đã tạo, ngôn ngữ, quốc gia, giao diện, thư viện, trình chỉnh sửa, API, yêu cầu, thời gian phản hồi, CPU và bộ nhớ…), kèm xu hướng của từng chỉ số và tải tất cả về dạng CSV. Đây là tính năng của bảng điều khiển chủ sở hữu: khách truy cập không thấy khác biệt.

## 3.48.0 — 2026-11-18

### Cải thiện
- **Menu «Trợ giúp» ở đầu trang:** hướng dẫn, video và các bài «Hướng dẫn làm» nay gộp vào một thẻ duy nhất, «Trợ giúp». Đầu trang ngắn hơn và tên ứng dụng luôn hiện đầy đủ trên một dòng, ở mọi ngôn ngữ và kích thước màn hình.

## 3.47.0 — 2026-11-15

### Cải thiện
- **Thư viện mẫu:** danh sách thiết kế không còn bị cắt hay đặt sai chỗ ở một số giao diện; mỗi giải thưởng có số riêng; mọi ô văn bản đều hiện giới hạn ký tự (ví dụ 12/50); và nút «Dùng mẫu này» không còn dính sát vào ô cuối.
- **Ngày bốc thăm có lịch riêng:** thay cho ô của trình duyệt (hiện «dd/mm/yyyy» và bộ chọn bằng ngôn ngữ khác với trang), nay có một lịch trong 22 ngôn ngữ, với tháng và thứ bằng ngôn ngữ đã chọn, ngày viết theo cách ngôn ngữ đó viết, ngày đầu tuần đúng và các nút «Hôm nay» và «Xóa». Dùng được bằng bàn phím (phím mũi tên, Page Up/Down, Home/End, Enter và Esc).
- **Phần «Giới thiệu» đầy đủ hơn:** nội dung được viết lại bằng 22 ngôn ngữ, giải thích trình tạo dành cho ai, làm được gì, làm gì sau khi in, bảo vệ quyền riêng tư thế nào và dùng ở đâu.

## 3.46.0 — 2026-11-15

### Cải thiện
- **Nút ủng hộ dễ thấy hơn:** khi dịch vụ có liên kết ủng hộ, nút nay hiện ở đầu trang (cạnh «Chia sẻ») và, sau khi tạo tệp, kèm một lời mời ngắn. Nút vẫn còn ở chân trang.

## 3.45.0 — 2026-11-14

### Cải thiện
- **Thư viện mẫu trên một dòng:** 24 thiết kế nay được chọn trong một ô một dòng, mỗi lựa chọn hiển thị hình thu nhỏ của mẫu, thay cho một danh sách nút dài. Dùng được bằng chuột, cảm ứng và bàn phím (phím mũi tên, Home/End, một chữ cái, Enter và Esc).

## 3.44.0 — 2026-11-14

### Cải thiện
- **Quyền riêng tư:** các số liệu sử dụng nay có thêm quốc gia của lượt truy cập (chỉ mã, do mạng của nhà cung cấp lưu trữ suy ra; địa chỉ IP vẫn không được lưu). Chính sách quyền riêng tư giải thích điều này bằng 22 ngôn ngữ.

## 3.43.1 — 2026-11-14

### Cải thiện
- **Chân trang gọn hơn:** các bài «Hướng dẫn» nay chỉ nằm trong nhóm ở đầu trang; không còn lặp lại ở cuối trang.

## 3.43.0 — 2026-11-14

### Cải thiện
- **Ngày quay thưởng trên lịch:** trong thư viện mẫu, bạn chọn ngày trên lịch rồi chọn cách hiển thị trên vé (31/12/2026, 31 thg 12, 2026, 31 tháng 12, 2026 hoặc kèm thứ), theo ngôn ngữ của trang. Vẫn có thể tự gõ, nay tối đa 60 ký tự.
- **Văn bản rộng hơn:** các trang văn bản (hướng dẫn, tutorial, điều khoản…) nay dùng toàn bộ chiều rộng trang, ít dòng và đoạn hơn.

## 3.42.0 — 2026-11-14

### Cải thiện
- **Đầu trang:** nhóm mới «Hướng dẫn», cạnh phần hướng dẫn sử dụng, gom các bài hướng dẫn (trường học, hiệp hội, câu lạc bộ, lính cứu hỏa, lễ hội khu phố và giáo xứ). Nút «Chia sẻ» chuyển từ chân trang lên đầu trang, nổi bật, và danh sách có biểu tượng WhatsApp, Telegram, Facebook, e-mail và «Sao chép liên kết».

## 3.41.0 — 2026-11-14

### Cải thiện
- **Xem trước tự động:** khi bạn đổi mẫu, chữ số, logo hoặc bất kỳ ô nào làm thay đổi trang cuối (số, chữ số, tờ giấy, sê-ri, màu, QR…), bản xem trước với số thật tự làm mới mà không cần bấm “Xem trước”. Nếu có lỗi, lý do hiện cạnh khung xem, không có cửa sổ bật lên.

## 3.40.0 — 2026-11-14

### Mới
- **Từ 3 đến 10 giải thưởng trong thư viện:** ở cả 24 thiết kế của thư viện, bạn chọn vé có bao nhiêu giải thưởng (từ 3 đến 10; trước đây tối đa 3). Từ 6 giải trở lên sẽ chia thành hai cột. Cũng có trong ứng dụng Windows.

## 3.39.0 — 2026-11-13

### Mới
- **Ứng dụng Windows 2.7:** thư viện và trình chỉnh sửa mẫu giờ nhận Latin mở rộng, tiếng Việt, Hy Lạp, Kirin, Trung, Nhật và Hàn, giống trang web từ bản 3.37 (tiếng Hindi, Ả Rập và Do Thái vẫn chưa có). Tải về từ trang Changelog.

## 3.38.0 — 2026-11-13

### Mới
- **Nút «Chia sẻ»:** ở chân trang và, sau khi tạo tệp, trên thẻ giao tệp. Nút mở một danh sách ngắn (chia sẻ của điện thoại hoặc máy tính, WhatsApp, Telegram, Facebook, email và «Sao chép liên kết») để các hội nhóm, trường học và ban tổ chức lễ hội khác biết đến trình tạo này. Liên kết chỉ chứa địa chỉ trang web theo ngôn ngữ bạn đang dùng: không theo dõi và không lưu gì cả. Có chủ đề trong hướng dẫn và video.

## 3.37.0 — 2026-11-13

### Mới
- **Thêm nhiều chữ trong thư viện và trình chỉnh sửa mẫu:** văn bản giờ có thể dùng Latin mở rộng (Ba Lan, Séc, Romania, Thổ Nhĩ Kỳ…), **tiếng Việt, Hy Lạp, Kirin (Nga, Ukraina)**, và **Trung, Nhật, Hàn**. Tiếng Hindi, Ả Rập và Do Thái vẫn chưa có (cần công nghệ chữ viết mà bộ tạo PDF không có) và sẽ hiện cảnh báo thay vì một hình ảnh bị hỏng. Trong PDF chỉ phần văn bản bạn nhập thay đổi; những gì vốn đã giống nhau vẫn giữ nguyên.

## 3.36.0 — 2026-11-13

### Mới
- **Hướng dẫn «Cách làm» cho giáo xứ:** «Cho giáo xứ» (liên kết ở chân trang), hướng dẫn từng bước tổ chức bốc thăm giáo xứ: lễ bổn mạng, hội chợ, sửa chữa, quà Giáng sinh và lớp giáo lý. Có đủ 22 ngôn ngữ và nhắc hỏi chính quyền địa phương xem có cần giấy phép không.

## 3.35.0 — 2026-11-13

### Mới
- **Ứng dụng Windows 2.6:** menu «Extras» có thêm «Lưu yêu cầu…» và «Mở yêu cầu…» (tệp .rifas chứa các số, tên, sê-ri, màu sắc và dấu cắt, không có mẫu và đường dẫn), trình chỉnh sửa mẫu có thể thêm hình ảnh (PNG hoặc JPG), và «Xem → Giao diện» tăng từ 2 lên 14 chủ đề của trang web (chỉ màu sắc). Cũng gồm những gì có từ bản 2.4: trình chỉnh sửa, 24 mẫu trong thư viện và 22 ngôn ngữ.

## 3.34.0 — 2026-11-13

### Mới
- **Ba hướng dẫn «Cách làm» mới:** «Cho câu lạc bộ», «Cho đội cứu hỏa» và «Cho lễ hội khu phố» (liên kết ở chân trang), hướng dẫn từng bước tổ chức bốc thăm trong mỗi trường hợp. Có đủ 22 ngôn ngữ và nhắc hỏi chính quyền địa phương xem có cần giấy phép không.

## 3.33.0 — 2026-11-13

### Mới
- **API công khai cho xử lý hàng loạt** (`/api/v1`, Swagger tại `/api/v1/docs`): cho phép chương trình khác tạo nhiều yêu cầu vé số từ một mẫu duy nhất, có khóa, hạn mức hằng ngày và giới hạn. Người dùng trang web luôn được ưu tiên.
- **Bốn ngôn ngữ mới:** Catalan, Ukraina, Indonesia và Việt. Trang web và ứng dụng Windows giờ có 22 ngôn ngữ, kèm hướng dẫn, điều khoản, quyền riêng tư, hướng dẫn cách làm và ảnh chụp màn hình.
- **Văn bản cho công cụ tìm kiếm chỉnh sửa được theo ngôn ngữ:** chủ dịch vụ chỉnh sửa tiêu đề, mô tả và hướng dẫn của từng ngôn ngữ trong bảng quản trị, lưu trong cơ sở dữ liệu và không cần triển khai lại.

## 3.32.0 — 2026-11-13

### Mới
- **20 mẫu mới trong thư viện (tổng cộng 24):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Tất cả được vẽ từ đầu cho dự án này, có cuống vé, trên trang web và trong ứng dụng Windows (nơi thư viện trở thành danh sách thả xuống).

## 3.31.0 — 2026-11-13

### Mới
- **Trình chỉnh sửa mẫu v2:** hoàn tác và làm lại (Ctrl+Z, Ctrl+Y), nhân đôi (Ctrl+D), đổi thứ tự vẽ, thêm logo của bạn (PNG hoặc JPG) và **chia sẻ thiết kế bằng liên kết**: được giữ 90 ngày sau lần truy cập cuối, không kèm hình ảnh và không có dữ liệu về người chia sẻ (chỉ xuất hiện khi dịch vụ có cơ sở dữ liệu). Chính sách quyền riêng tư có nêu rõ.
- **Ứng dụng Windows 2.5:** có trình chỉnh sửa mẫu (menu Tiện ích) và chuyển sang Python 3.15.

### Cải thiện
- Changelog có liên kết để tải ứng dụng Windows.

## 3.30.0 — 2026-11-12

### Mới
- **Các trang «cách làm»:** hai hướng dẫn viết sẵn, «Cho trường học» và «Cho hội nhóm» (liên kết ở chân trang), với từng bước tổ chức một cuộc bốc thăm: thiết kế vé, mỗi lớp hoặc người bán một sê-ri, in có dấu cắt, theo dõi doanh số và tổ chức bốc thăm có thể kiểm chứng. Có đủ 18 ngôn ngữ và nhắc bạn hỏi chính quyền địa phương xem cuộc bốc thăm có cần giấy phép không.

## 3.29.0 — 2026-11-12

### Cải thiện
- **Quảng cáo hai bên:** khi quảng cáo được bật (hiện chưa), trên màn hình rộng chúng xuất hiện ở hai bên nội dung, mỗi bên một khối, cố định và không làm xê dịch trang; trên màn hình khác chỉ có một khối ở cuối trang. Chúng vẫn không bao giờ xuất hiện trong trình chỉnh sửa, trong các tệp đã tạo hay trong ứng dụng Windows.

## 3.28.0 — 2026-11-12

### Mới
- **Quảng cáo Google (đã chuẩn bị, đang tắt):** trang web có thể hiển thị một khối quảng cáo Google (AdSense) ở cuối trang chủ, hướng dẫn, «Giới thiệu», bốc thăm và changelog. Chúng không bao giờ xuất hiện trong trình chỉnh sửa, trong các tệp đã tạo, trong xác minh vé, trong bảng điều khiển hay trong ứng dụng Windows, và ở Khu vực Kinh tế châu Âu và Vương quốc Anh chỉ sau khi bạn lựa chọn trong thông báo đồng ý của Google. Chính sách quyền riêng tư nêu điều này, bằng 18 ngôn ngữ, khi quảng cáo được bật; hiện tại chúng đang tắt cho đến khi chủ dịch vụ cấu hình.

## 3.27.0 — 2026-11-12

### Mới
- **Trình chỉnh sửa mẫu:** thay vì dùng mẫu Canva, hãy thiết kế vé ngay trên trang web (trang «Trình chỉnh sửa mẫu», có liên kết từ bước 1): thêm văn bản, hình chữ nhật, đường kẻ và số 0001 (một lần, hoặc hai lần nếu có cuống), kéo từng thành phần vào vị trí bằng chuột hoặc phím mũi tên, đổi màu, kích thước và nền, rồi bấm «Dùng mẫu này». Màn hình dùng phông Vera, giống PDF, nên thấy gì được nấy; bản nháp chỉ nằm trong trình duyệt. Văn bản không được chứa chuỗi như 0123 mà chương trình sẽ nhầm với số của vé (màn hình và máy chủ sẽ cảnh báo bạn).

## 3.26.0 — 2026-11-12

### Mới
- **Năm giao diện mới:** Halloween, Bãi biển, Báo cũ, Terminal xanh và Áp phích xiếc, mỗi giao diện có bản sáng và tối. Trang web giờ có 14 giao diện; bố cục giống nhau ở tất cả (chỉ màu sắc và kiểu dáng thay đổi).

## 3.25.0 — 2026-11-08

### Mới
- **Một địa chỉ cho mỗi ngôn ngữ dành cho công cụ tìm kiếm:** mỗi ngôn ngữ có địa chỉ riêng (/en, /ja/tutorial…) với tiêu đề, mô tả và nội dung bằng ngôn ngữ đó, và trang web cho Google biết các phiên bản nào tương đương (hreflang). Tiếng Bồ Đào Nha vẫn ở /. Ngôn ngữ đã chọn giờ hiển thị trên thanh địa chỉ.

## 3.24.1 — 2026-11-08

### Cải thiện
- **Ô chọn được căn thẳng hàng:** «Mỗi sê-ri một màu» và các ô chọn khác giờ nằm cạnh chữ của chúng thay vì ở tận cuối thẻ.

## 3.24.0 — 2026-11-08

### Cải thiện
- **Hướng dẫn có ảnh chụp trang web:** các chủ đề hướng dẫn cơ bản giờ hiển thị chính trang web, bằng cả 18 ngôn ngữ, thay vì ứng dụng Windows.

## 3.23.0 — 2026-11-08

### Mới
- **Hướng dẫn và video cho mỗi tính năng:** hướng dẫn có thêm một chủ đề cho mỗi tính năng (sê-ri, danh sách và phiếu kiểm soát, dấu cắt, thư viện, thương hiệu của bạn, QR, bốc thăm, lưu và chia sẻ, cài như ứng dụng, giao diện), mỗi chủ đề kèm một video ngắn quay ngay trên giao diện, bằng tiếng Bồ Đào Nha và tiếng Anh.
- **Changelog, Điều khoản, Quyền riêng tư và Liên hệ bằng 18 ngôn ngữ:** nội dung hiển thị bằng ngôn ngữ đã chọn. Changelog có bản tóm tắt đã dịch của từng phiên bản (bản đầy đủ bằng tiếng Bồ Đào Nha); các văn bản pháp lý là bản dịch chưa được người bản ngữ kiểm tra và nếu có khác biệt thì bản tiếng Bồ Đào Nha được ưu tiên.
- **Ứng dụng Windows 2.4** với những gì trang web có thêm từ bản 3.10: menu «Tiện ích» gồm sê-ri, tiền tố và màu theo sê-ri, các số bị bỏ qua, màu của số, logo, dấu cắt, thư viện mẫu, bốc thăm có thể kiểm chứng và xuất danh sách (CSV) cùng phiếu kiểm soát; thêm giao diện Giáng sinh tự động vào tháng 12. Mã QR xác minh và cài đặt như ứng dụng chỉ có trên trang web.

## 3.22.0 — 2026-11-08

### Cải thiện
- **Độ tương phản của 9 giao diện được đo thật:** một bài kiểm tra trên trình duyệt đo chữ so với các điểm ảnh nền thực tế, ở bản sáng và tối (WCAG AA), và những chỗ chưa đạt đã được sửa.
- Các số bước trang trí lớn không còn được trình đọc màn hình đọc lên.

## 3.21.0 — 2026-11-08

### Mới
- **Bốc thăm có thể kiểm chứng** (trang «Bốc thăm»): bốc các số trong một khoảng (có thể bỏ qua một số số) để bất kỳ ai cũng có thể lặp lại và nhận cùng kết quả, dùng một hạt giống công khai. Chạy trong trình duyệt của bạn và «Sao chép liên kết» chia sẻ đúng lần bốc đó.
- Phương pháp được ghi tài liệu từng bước, kèm một bản triển khai tham chiếu cho ra cùng các số với trang web.

## 3.20.0 — 2026-11-08

### Mới
- **Mã QR trên mỗi vé:** một mã QR xác minh ở góc mỗi vé (mẫu một vé), có tùy chọn góc và kích thước. Quét mã sẽ mở một trang xác nhận rằng dịch vụ này đã phát hành mã đó cho vé đó. Mã được ký bằng khóa chỉ máy chủ có; không lưu gì trong cơ sở dữ liệu. Nó không chứng minh việc thanh toán hay trúng thưởng.
- Chỉ xuất hiện khi chủ dịch vụ đặt khóa. Các yêu cầu có QR bị giới hạn 10.000 số.

## 3.19.0 — 2026-11-08

### Mới
- **Thương hiệu của bạn:** màu của các số (mọi mẫu; màu sê-ri được ưu tiên) và **logo** của hội nhóm bạn trên mỗi vé (PNG hoặc JPG tối đa 2 MB, mẫu một vé), với góc và kích thước (10 đến 40 %). PNG giữ nguyên độ trong suốt.
- Logo chỉ nằm trong phiên (bị xóa cùng phiên và với «Xóa tất cả») và hiện trong phần xem trước.

## 3.18.0 — 2026-11-08

### Mới
- **Thư viện mẫu:** chọn một trong bốn thiết kế (Bosque, Quermesse, Natal và Gala), nhập tiêu đề, tổ chức, tối đa ba giải thưởng và ngày, xem trước rồi bấm «Dùng mẫu này»: mẫu và chữ số đã sẵn sàng. Mỗi thiết kế là một vé có cuống.
- Các thiết kế là nguyên bản của dự án này, dùng phông tự do Vera. Phông chỉ có bảng chữ cái Latin: các chữ khác sẽ hiện cảnh báo.

## 3.17.0 — 2026-11-08

### Mới
- **Dấu cắt:** một ô chọn trong bảng tờ giấy (mẫu một vé) vẽ các đường ngắn ở lề, kéo dài từng đường cắt. Cần lề ít nhất 3 mm.
- **Cuống vé** (số hai lần trên mỗi vé) vốn đã hoạt động: giờ đã được kiểm thử và ghi tài liệu.
- **Phần tràn lề (bleed)** vốn đã được tôn trọng: nếu PDF Canva có TrimBox nhỏ hơn trang, vé chỉ là phần nằm bên trong.

## 3.16.0 — 2026-11-08

### Mới
- **Xuất danh sách vé (CSV):** một tệp cho Excel hoặc Calc, mỗi vé một dòng (sê-ri, số và các cột Tên, Liên hệ, Đã thanh toán để trống), tôn trọng tiền tố, sê-ri và các số bị bỏ qua.
- **Phiếu kiểm soát bán vé (PDF):** một bảng A4 để in và điền tay (36 vé mỗi trang, có ô «đã thanh toán»). Với các ngôn ngữ mà PDF không viết được chữ, phần tiêu đề hiện bằng tiếng Anh.
- Không lưu gì trên máy chủ: danh sách chỉ lấy từ biểu mẫu.

## 3.15.0 — 2026-11-08

### Mới
- **Sê-ri và tiền tố:** chữ đứng trước các chữ số (A- cho ra A-0001). Với nhiều sê-ri ngăn cách bằng dấu phẩy, mỗi sê-ri lặp lại khoảng số và có các PDF riêng. Tiền tố nhận chữ cái, dấu cách, dấu chấm, dấu gạch ngang và dấu gạch chéo (tối đa 6 ký tự, không có chữ số).
- **Bỏ qua các số:** 13, 100-110 loại các số đó khỏi dãy (phần tóm tắt, các tệp và việc kiểm tra chỉ tính những gì được in).
- **Mỗi sê-ri một màu.**
- Tất cả những điều này cũng nằm trong «Sao chép liên kết» và trong phần xem trước.

## 3.14.0 — 2026-11-08

### Mới
- **Cài đặt như một ứng dụng (PWA):** cài trang web lên điện thoại hoặc máy tính; khung ứng dụng mở được cả khi ngoại tuyến (việc tạo vé vẫn cần máy chủ). Một service worker đơn giản chỉ lưu trang, các tệp của ứng dụng và văn bản giao diện, và không bao giờ chạm vào tệp của bạn hay các yêu cầu tạo vé.

## 3.13.0 — 2026-11-08

### Mới
- **Nhớ tệp chữ số:** ai quay lại vào năm sau không phải làm lại. Tệp chỉ nằm trong trình duyệt của bạn (không bao giờ trên máy chủ) và được dùng lại với mẫu mới; chọn tệp khác sẽ thay thế nó và «Xóa tất cả» sẽ xóa nó.
- **Sao chép liên kết:** một nút sao chép liên kết chứa các giá trị của biểu mẫu (từ, đến, chế độ, tối đa mỗi tệp, giấy, lề và tên). Ai mở nó cũng thấy các giá trị giống nhau; tệp không bao giờ nằm trong liên kết.

## 3.12.0 — 2026-11-08

### Mới
- Các trang **Điều khoản sử dụng**, **Chính sách quyền riêng tư** và **Liên hệ**, có liên kết ở chân trang. Đây là các phiên bản tạm thời, cần được xem xét lại với sự hỗ trợ pháp lý trước khi dịch vụ thu bất kỳ khoản phí nào.
- **Nút ủng hộ** ở chân trang: chỉ xuất hiện khi chủ dịch vụ đặt liên kết. Email liên hệ và tên người chịu trách nhiệm cũng đến từ cấu hình máy chủ, không bao giờ từ mã.

## 3.11.0 — 2026-11-08

### Mới
- **Phễu sử dụng** trong bảng quản trị: có bao nhiêu sự kiện ở mỗi giai đoạn (phiên, mẫu, chữ số, xem trước, tạo, tải về) và bao nhiêu phần của giai đoạn trước đã sang giai đoạn sau. Nó cho thấy mọi người bỏ cuộc ở đâu. Nó đếm sự kiện, không đếm người.

## 3.10.0 — 2026-11-08

### Mới
- Trang này: **Changelog**, với mọi thay đổi, từng phiên bản.
- Vào **tháng 12**, giao diện tự động là **Giáng sinh** (cho ai chưa từng chọn). Việc chọn giao diện khác vẫn được ghi nhớ.

### Cải thiện
- Bớt một phụ thuộc trên máy chủ (`python-multipart` không còn được dùng: tệp đến dưới dạng nội dung thô).

## 3.9.0 — 2026-11-08

### Mới
- Bố cục được thiết kế cho **màn hình lớn** (4K, siêu rộng) và **điện thoại đời mới**: phần đầu trang gọn và nút 44 px.
- Phần xem trước hiển thị ảnh khi trình duyệt không thể hiển thị PDF ngay trong trang (Chrome trên Android).
- Bảng quản trị ghi lại **loại màn hình** (nhóm, kích thước, dòng máy) mà không lưu gì cá nhân.
- Dịch vụ tự gọi chính nó mỗi 10 phút để không bị ngủ.

## 3.8.0 — 2026-11-08

### Mới
- **Bảng quản trị** (chỉ dành cho chủ dịch vụ, có mật khẩu) với biểu đồ và giải thích về hệ thống và việc sử dụng: chỉ số tổng hợp, không bao giờ là dữ liệu cá nhân.

## 3.7.0 — 2026-11-08

### Mới
- **SEO**: tiêu đề, mô tả và nội dung cho từng trang, `robots.txt`, `sitemap.xml` và một trang 404 thật cho các trang không tồn tại.

## 3.6.0 — 2026-11-08

### Cải thiện
- Trang web chỉ phát **một tệp JavaScript duy nhất**, đã làm rối mã và nén sẵn: dung lượng truyền đi nhỏ hơn nhiều so với trước.

## 3.5.0 — 2026-11-08

### Mới
- Giao diện **Matrix Gamer**: các ký tự xanh rơi xuống và ánh sáng neon.

## 3.4.0 — 2026-11-08

### Cải thiện
- Kiểu dáng chuyển sang **Sass** và được phát dưới dạng **một CSS duy nhất**. Cấu trúc trang giống nhau ở mọi giao diện: một giao diện chỉ đổi màu sắc và định dạng.

## 3.3.0 — 2026-11-07

### Mới
- **Giao diện hình ảnh**: Premiado (diện mạo mặc định mới) và bảy giao diện khác (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala và Natal), mỗi giao diện có bản sáng và tối.
- Biểu tượng ứng dụng mới.
