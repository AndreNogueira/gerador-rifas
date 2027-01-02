ARTIGOS = {
    "passos": {
        "titulo": "Vé bốc thăm có số, làm trong 4 bước",
        "resumo": "Hướng dẫn đầy đủ về trình tạo vé: tải mẫu lên, chọn số, tạo PDF, theo dõi việc bán vé và bốc thăm chọn người thắng. Không cần tạo tài khoản.",
        "seccoes": [
            {"titulo": "Trước khi bắt đầu", "paragrafos": [
                "Một buổi bốc thăm gồm ba việc: làm vé, biết mỗi số thuộc về ai, và bốc thăm chọn người thắng mà không gây tranh cãi. Bài này đi theo đúng thứ tự đó, với một ví dụ bạn có thể làm theo: một câu lạc bộ cần 1.000 vé cho hội chợ mùa hè.",
                "Bạn cần một máy tính hoặc điện thoại có trình duyệt. Không cần tài khoản. Nhiều nơi yêu cầu giấy phép hoặc đăng ký trước khi bán vé bốc thăm, và quy định khác nhau giữa các nơi. Hãy hỏi cơ quan địa phương trước khi bán vé đầu tiên.",
                "Nếu dùng mẫu của riêng bạn, hãy chuẩn bị hai tệp: mẫu vé dạng PDF, và một tệp thứ hai chứa các chữ số từ 0 đến 9 với cùng một kiểu chữ. Nếu bạn không có mẫu nào, trang web có sẵn {desenhos} mẫu.",
            ]},
            {"titulo": "Bước 1: mẫu vé", "paragrafos": [
                "Mở trang {criar:Tạo vé số của tôi}. Trong Canva hoặc một chương trình thiết kế khác, ghi số mẫu 0001 vào cả cuống vé và phần chính của vé, rồi tải về dạng PDF. Số phải là chữ, không phải hình ảnh. Chỉ trang đầu tiên được sử dụng.",
                "Bạn có thể tải lên một vé lẻ, hoặc một tờ đã sắp sẵn 0001, 0002, 0003 và tiếp tục như vậy. Khi mẫu chỉ có một vé, trình tạo sẽ lấp đầy tờ giấy bằng nhiều bản sao nhất có thể và hiển thị các trường {t:lay_papel}, {t:lay_margem} và {t:lay_por_folha}. Nếu có hơn 24 vé trên một tờ, nó sẽ cảnh báo rằng các vé sẽ nhỏ và khó cắt.",
                "Nếu chưa có thiết kế, ở cùng bước này có hai lựa chọn: thư viện {modelos:mẫu có sẵn} hoặc {editor}. Cả hai đều tự chuẩn bị các chữ số, nên bạn có thể bỏ qua bước 2.",
            ]},
            {"titulo": "Bước 2: kiểu chữ của các số", "paragrafos": [
                "Trình tạo viết số bằng cùng kiểu chữ có trong thiết kế của bạn, nên nó cần thấy đủ mười chữ số. Cách tốt nhất là một tệp PDF có chữ 0123456789 với cùng kiểu chữ và độ đậm, vì kết quả sẽ sắc nét ở mọi kích thước. Cũng chấp nhận PNG hoặc JPG, với các chữ số nằm trên một hàng và có khoảng trống nhỏ giữa chúng. Mỗi tệp tối đa {upload_mb} MB.",
                "Sau khi tải cả hai tệp lên, phần phân tích cho biết mỗi trang có bao nhiêu vé và đọc được những số mẫu nào. Nếu không tìm thấy 0001, hãy quay lại thiết kế và kiểm tra xem số đã là chữ chưa.",
            ]},
            {"titulo": "Bước 3: các số", "paragrafos": [
                "Trong ví dụ của câu lạc bộ, nhập 1 vào {t:de} và 1000 vào {t:ate}. Trường {t:algarismos} quyết định số chữ số: với 4, vé đầu tiên là 0001. Nếu muốn bán các quyển vé riêng, nhập tiền tố vào {t:web_prefixos}: nhập A- sẽ thành A-0001. Với A- và B-, mỗi sê-ri lặp lại cùng khoảng số và có các tệp PDF riêng. Dùng {t:web_saltar} để bỏ bớt số, ví dụ 13, 100-110.",
                "Nếu bạn định cắt bằng máy cắt giấy, hãy bật {t:web_marcas}. Nếu nhập giá vé vào {t:web_preco_cada}, trang web sẽ cho biết đợt bốc thăm thu được bao nhiêu nếu bán hết. 1.000 vé với giá 20.000 đ thì trước khi trừ chi phí là 20.000.000 đ.",
                "Có hai cách nhận kết quả. {t:modo_varios} chia công việc thành các tệp có số lượng số tối đa, và con số này phải là bội số của số vé trên mỗi tờ. {t:modo_unico} gộp tất cả vào một tệp.",
            ]},
            {"titulo": "Bước 4: tạo và in", "paragrafos": [
                "Điền {t:nome_ficheiros}, đây là mục bắt buộc. Nhấn {t:previa} để xem tờ đầu tiên với số thật và kiểm tra kiểu chữ, kích thước và vị trí. Sau đó nhấn {t:gerar}. Mỗi tệp PDF được kiểm tra lại khi hoàn tất: số trang và số vé.",
                "Nếu chỉ có một tệp, bạn tải về một PDF. Nếu có nhiều tệp, bạn tải về một tệp ZIP chứa tất cả. Tên tệp theo đúng những gì bạn đã viết kèm khoảng số, ví dụ “Hội chợ mùa hè - 0001 - 0300.pdf”. Khi in, hãy chọn “Kích thước thực” hoặc 100%, tuyệt đối không chọn “Vừa trang”, nếu không vé sẽ đổi kích thước.",
            ]},
            {"titulo": "Theo dõi việc bán vé", "paragrafos": [
                "Đánh số mới chỉ là một nửa công việc. {t:web_exportar_csv} cho bạn một tệp mở được trong Excel hoặc Calc, mỗi vé một dòng, với các cột trống cho tên, liên hệ và thanh toán. {t:web_folha_controlo} cho cùng nội dung dưới dạng PDF, để in và điền bằng bút ở một quầy không có máy tính.",
                "{t:web_copiar_ligacao} sao chép một địa chỉ chứa các số và tùy chọn bạn đã chọn. Địa chỉ này không mang theo mẫu hay các chữ số của bạn: người mở phải tự tải tệp lên. Nó hữu ích để gửi thiết lập cho đồng nghiệp hoặc để khỏi nhập lại.",
            ]},
            {"titulo": "Bốc thăm và các công cụ khác", "paragrafos": [
                "Sau khi bán xong, hãy dùng trang {sorteio:bốc thăm}. Nhập số đầu tiên và số cuối cùng, loại bỏ các số chưa bán và dùng một mã công khai mà không ai kiểm soát được. Bất kỳ ai cũng có thể lặp lại phép tính và xác nhận kết quả.",
                "Quanh việc bốc thăm còn có các công cụ khác: {calculadora} để chọn giá, {cartaz} để thông báo, {precario} cho quầy đồ ăn và {calendario}. Trang web có {n_linguas} ngôn ngữ. Nếu bạn học tốt hơn bằng hình ảnh, hãy xem {tutorial:hướng dẫn từng bước}.",
            ]},
            {"titulo": "Danh sách cho ngày in", "paragrafos": ["Trước khi gửi mọi thứ đến máy in, hãy dành năm phút cho việc này:"], "lista": [
                "Giấy phép hoặc thông báo đã được xác nhận, nếu cần.",
                "Ngày bốc thăm, giải thưởng và liên hệ hiển thị trên vé.",
                "Đã xem bản xem trước, các số đúng kiểu chữ.",
                "Đã in một tờ thử ở 100% và đo bằng thước.",
                "Đã tải danh sách CSV hoặc phiếu kiểm soát.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Thiết kế vé bốc thăm mà không cần phần mềm",
        "resumo": "Không có phần mềm thiết kế? Vẽ vé trong trình chỉnh sửa của trang web với chữ, hình, cuống vé và số. Bắt đầu từ trang trắng hoặc một mẫu có sẵn, rồi tạo PDF.",
        "seccoes": [
            {"titulo": "Khi nào trình chỉnh sửa là lựa chọn tốt nhất", "paragrafos": [
                "{editor} dành cho những ai cần vé trong vài ngày và không muốn học phần mềm thiết kế. Bạn làm việc trên trình duyệt bằng chuột hoặc ngón tay, và kết quả đi thẳng vào trình tạo như mẫu của bạn.",
                "Nếu bạn đã có một thiết kế Canva ưng ý, bạn không cần trình chỉnh sửa: hãy xuất PDF và tải lên. Nếu bạn chỉ muốn ghi tiêu đề và giải thưởng vào một bố cục đã có sẵn, {modelos:mẫu có sẵn} sẽ nhanh hơn. Trình chỉnh sửa nằm giữa hai cách: bạn đặt mỗi thứ ở nơi mình muốn, không cần cài đặt gì.",
            ]},
            {"titulo": "Bắt đầu từ trang trắng hoặc từ một mẫu", "paragrafos": [
                "{t:web_editor_modelo} đặt lên màn hình một vé hoàn chỉnh: tên và địa điểm của tổ chức, tiêu đề, hai giải thưởng, ngày bốc thăm, số ở đúng vị trí và một cuống vé cho người bán. Nội dung chữ chỉ là mẫu để thay thế. Với đa số đợt bốc thăm, sửa mẫu này dễ hơn là bắt đầu từ con số không.",
                "Nếu bạn thích bắt đầu từ trang trắng, chỉ cần vài thành phần là đủ:",
            ], "lista": [
                "{t:web_editor_texto}, với cỡ chữ, màu, đậm và căn lề.",
                "{t:web_editor_retangulo}, dùng cho khung và dải màu.",
                "{t:web_editor_linha}, ví dụ để đánh dấu chỗ cuống vé được xé ra.",
                "{t:web_editor_numero}, số mẫu mà trình tạo sẽ thay thế.",
                "{t:web_editor_imagem}, dùng cho logo, dạng PNG hoặc JPG tối đa 1 MB.",
            ]},
            {"titulo": "Số và cuống vé", "paragrafos": [
                "Có một quy tắc cần nhớ. Số 0001 xuất hiện một lần, hoặc hai lần nếu vé có cuống. Với cuống, cùng một số được in ở cả hai mặt: một phần ở lại với người bán và phần kia đi theo người mua. Trong ngày bốc thăm, đây chính là thứ giải quyết các thắc mắc.",
                "Các đoạn chữ khác không được chứa dãy như 0123, vì trình tạo sẽ nhầm chúng với số vé. Ngày tháng thì không sao. Trong số điện thoại, một nhóm riêng bắt đầu bằng số 0, ví dụ 000 trong “090 000 1234”, sẽ bị từ chối: hãy viết số không có khoảng trắng.",
            ]},
            {"titulo": "Sắp xếp các thành phần", "paragrafos": [
                "Kéo từng phần tử vào đúng chỗ. Nếu có thứ gì bị giấu sau một hình chữ nhật, hãy dùng {t:web_editor_frente}. Để lặp lại một dòng giải thưởng, nhấn {t:web_editor_duplicar} và chỉ đổi chữ. Nếu làm sai, có {t:web_editor_desfazer} và {t:web_editor_refazer}. Bạn cũng có thể chọn màu nền, xoay chữ 90 độ (hữu ích trên cuống vé hẹp) và đổi kích thước vé.",
                "Một gợi ý thực tế: ít màu và chữ to. Vé bốc thăm thường được đọc trên tay và trong lúc vội. Hãy làm nổi bật giải chính, để ngày bốc thăm dễ thấy và chừa khoảng trống quanh số.",
            ]},
            {"titulo": "Chuyển sang trình tạo", "paragrafos": [
                "Khi đã ưng ý, nhấn {t:web_galeria_usar}. Bố cục trở thành mẫu của bạn, các chữ số đã sẵn sàng, và việc còn lại chỉ là {criar:chọn các số}. Từ đó, mọi thứ giống như bất kỳ đợt bốc thăm nào khác: khoảng số, tiền tố nếu muốn, dấu cắt, xem trước và PDF.",
                "Ví dụ, một lớp cần 200 vé. Bạn thiết kế một vé có cuống, chọn từ 1 đến 200, kiểm tra tờ trong phần xem trước rồi tạo. Nếu một tờ có 5 vé, bạn in 40 tờ. Nếu có 8 vé, bạn in 25 tờ.",
                "Trước khi in tất cả, hãy in tờ đầu tiên ở 100%, cắt một vé và xem kích thước có vừa không và chữ nhỏ có đọc được không. Đó là lúc nên quay lại trình chỉnh sửa, chứ không phải sau khi đã cắt hết 40 tờ.",
            ]},
            {"titulo": "Nên viết gì trên vé", "paragrafos": [
                "Trình chỉnh sửa không bắt buộc bạn điều gì, vì vậy hãy có sẵn một danh sách khi thiết kế. Ở phần người mua giữ, hãy ghi tên người tổ chức, tiêu đề bốc thăm, giá, giải thưởng, ngày, giờ và địa điểm bốc thăm, và số. Nếu có số giấy phép, hãy in cả số đó; hỏi cơ quan cấp phép xem vé phải thể hiện những gì.",
                "Ở cuống vé, quan trọng nhất là số và chỗ trống để viết tên và liên hệ của người mua bằng tay. Hãy kẻ hai đường dài cho việc đó. Chừa khoảng cách giữa chữ và mép vé, để một đường cắt hơi lệch không làm mất chữ.",
            ]},
            {"titulo": "Lưu thiết kế để dùng sau", "paragrafos": [
                "Khi dịch vụ cho phép, {t:web_editor_partilhar} sao chép một liên kết đến thiết kế. Liên kết được giữ 90 ngày, không kèm hình ảnh, và bất kỳ ai có liên kết đều có thể mở, vì vậy đừng để thông tin cá nhân trong đó. Đây là cách tốt để nhờ đồng nghiệp đọc lại nội dung.",
                "Nếu số lượng in lớn, hãy đọc thêm {graficas:hướng dẫn cho xưởng in}: vài điểm kiểm tra về lề và cắt có thể giúp bạn tránh phải in lại.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Mẫu vé bốc thăm sẵn có, không cần Canva",
        "resumo": "Trình tạo có {desenhos} thiết kế vé bốc thăm có cuống. Chọn một mẫu, nhập tiêu đề, giải thưởng và ngày, bạn sẽ có một tệp PDF đã đánh số, sẵn sàng in.",
        "seccoes": [
            {"titulo": "Một thiết kế có sẵn, không cần xuất gì cả", "paragrafos": [
                "Tự làm vé từ đầu rất mất thời gian, và căn cho đúng cuống còn lâu hơn. Vì vậy trình tạo có sẵn {desenhos} thiết kế gốc, mỗi cái đã có cuống và số ở đúng chỗ. Bạn không cần Canva, không cần xuất PDF, cũng không cần tệp chữ số: thư viện lo tất cả.",
                "Có thiết kế cho Giáng sinh, Phục sinh, lễ hội hóa trang, hội hè và mùa gặt, có thiết kế cho trường học, đội cứu hỏa và bóng đá, và có những mẫu trung tính hơn như Gala hoặc Minimalista. Bạn có thể xem tất cả ở trang {modelos:mẫu vé bốc thăm}.",
            ]},
            {"titulo": "Mở thư viện và chọn", "paragrafos": [
                "Trong trang {criar:Tạo vé số của tôi}, nhấn {t:web_galeria}. Xem qua các thiết kế và chọn cái hợp với dịp. Cũng nên nghĩ đến máy in: nền sáng tốn ít mực hơn, và nếu in đen trắng thì thiết kế có độ tương phản cao sẽ rõ hơn.",
            ]},
            {"titulo": "Điền thông tin của bạn", "paragrafos": ["Mỗi thiết kế chỉ cần vài thông tin:"], "lista": [
                "{t:web_galeria_titulo}: ví dụ, “Bốc thăm Giáng sinh”.",
                "{t:web_galeria_organizacao}: câu lạc bộ, lớp học hoặc giáo xứ.",
                "{t:web_galeria_premios}: từ 3 đến 10 ô, tùy theo lựa chọn ở {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: chọn từ lịch hoặc gõ tay.",
                "Giá vé và số giấy phép, nếu bạn muốn in ra.",
            ]},
            {"titulo": "Ngày, giải thưởng và kiểu chữ", "paragrafos": [
                "Ngày có thể hiển thị theo định dạng ngôn ngữ của bạn, kèm một cụm từ phía trước như “Bốc thăm ngày”. Tất cả giải thưởng dùng chung một cỡ chữ, cỡ này sẽ nhỏ lại khi có nhiều hoặc dài, vì vậy hãy viết ngắn: “Giỏ quà Giáng sinh” dễ đọc hơn một câu đầy đủ. Chữ có thể viết bằng bảng chữ cái Latinh, Hy Lạp hoặc Kirin, và cũng có thể viết bằng tiếng Trung, Nhật hoặc Hàn. Với tiếng Hindi, Ả Rập hay Do Thái, trang sẽ hiện cảnh báo vì các thiết kế không có những chữ đó.",
                "Số giấy phép là tùy chọn và được in nhỏ. Trang web không kiểm tra số đó: hãy hỏi người cấp giấy phép xem vé phải ghi những gì.",
            ]},
            {"titulo": "Số vé trên mỗi tờ", "paragrafos": [
                "{t:web_galeria_tamanho} có ba lựa chọn. Với 5 vé trên một tờ A4, mỗi vé khoảng 189 x 54 mm, đủ thoải mái để viết tên và số điện thoại lên vé. Với 8 vé, khoảng 98 x 70 mm, và với 10 vé, khoảng 98 x 56 mm, giúp tiết kiệm giấy hơn.",
                "Tính cho 500 vé: 5 vé mỗi tờ thì 100 tờ, 8 vé thì 63 tờ, và 10 vé thì 50 tờ. Với đợt bốc thăm nhỏ, chênh lệch không đáng kể; với đợt lớn, bạn nên cân nhắc.",
                "Một chi tiết khi chọn 8 vé mỗi tờ: số tối đa trong mỗi tệp phải là bội số của 8, còn giá trị thường dùng là 300 thì không phải. Trang web sẽ cảnh báo và gợi ý 296.",
            ]},
            {"titulo": "Từ thiết kế đến PDF", "paragrafos": [
                "Xem phần xem trước và khi đã đúng, nhấn {t:web_galeria_usar}. Thiết kế trở thành mẫu của bạn, giống hệt như khi bạn tải lên một PDF của riêng mình. Sau đó chọn {t:de} và {t:ate}, thêm tiền tố nếu bán theo quyển, {t:web_marcas} nếu sẽ cắt bằng tay, tên tệp, rồi nhấn {t:gerar}.",
                "Nếu để trống các ô chữ, trang web sẽ hỏi bạn có muốn dùng nội dung mẫu không. Hãy đọc kỹ câu hỏi này: không ai muốn in 500 vé với giải thưởng bịa đặt.",
                "Khi in, chọn “Kích thước thực” hoặc 100%. Với vé sẽ được bỏ vào túi, giấy 160 g/m² bền hơn giấy thường; hãy kiểm tra máy in của bạn có nhận loại giấy này không.",
            ]},
            {"titulo": "Một ví dụ từ đầu đến cuối", "paragrafos": [
                "Ban tổ chức một lễ hội khu phố muốn bán 400 vé với giá 10.000 đ, và giải thưởng gồm một giỏ quà, một hộp bánh kẹo và một chai trà. Họ mở thư viện, chọn Arraial, nhập tiêu đề và tên ban tổ chức, ba giải thưởng, ngày của đêm cuối và giá. Họ giữ 5 vé trên mỗi tờ.",
                "Sau khi nhấn nút dùng thiết kế, họ được hỏi các số từ 1 đến 400, bật dấu cắt và đặt tên tệp là “Arraial”. Kết quả là 80 tờ, chia thành hai PDF: tệp đầu có 300 số, tệp sau có 100 số, nằm trong một tệp ZIP. Họ in, cắt từng tờ một và phát cho mỗi người bán một quyển 20 vé, rồi ghi trên phiếu kiểm soát ai giữ quyển nào.",
            ]},
            {"titulo": "Khi thư viện chưa đủ", "paragrafos": [
                "Các thiết kế có sẵn cho phép đổi chữ, màu số và thêm logo, nhưng không cho di chuyển các phần tử. Nếu cần điều đó, hãy dùng {editor} để tự vẽ vé của bạn, hoặc thiết kế trong chương trình yêu thích và tải PDF lên.",
                "Khi vé đã xong, một {cartaz} với cùng giải thưởng và ngày sẽ giúp bán vé.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Đánh số 5.000 vé bốc thăm mà không phải sao chép trang",
        "resumo": "Cách đánh số 5.000 vé bốc thăm trở lên: chia tệp, tính số tờ, sê-ri cho người bán, cắt, theo dõi bán vé và gửi xưởng in.",
        "seccoes": [
            {"titulo": "Vấn đề của những đợt bốc thăm lớn", "paragrafos": [
                "Với năm chục vé, việc viết số bằng tay vẫn làm được. Với 5.000 vé, nhân đôi trang trong phần mềm thiết kế rồi sửa từng số mất hàng giờ, và chỉ cần lơ đễnh một chút là có hai vé giống nhau. Trong ngày bốc thăm, hai người cùng giữ một số là điều tồi tệ nhất có thể xảy ra.",
                "Trình tạo làm ngược lại: vẽ vé một lần rồi ghi từng số vào đúng chỗ. Nó nhận tối đa {max_numeros} số trong một yêu cầu.",
            ]},
            {"titulo": "Chuẩn bị yêu cầu", "paragrafos": [
                "Trong trang {criar:Tạo vé số của tôi}, tải mẫu dạng PDF và tệp chữ số lên, hoặc chọn một thiết kế trong thư viện. Sau đó nhập 1 vào {t:de} và 5000 vào {t:ate}. Kiểm tra {t:algarismos}: với 4, vé đầu tiên là 0001 và vé cuối là 5000. Nếu muốn mọi vé đều có năm chữ số, nhập 5.",
                "Phần tóm tắt bên dưới các trường cho biết sẽ có bao nhiêu số, bao nhiêu PDF và bao nhiêu tờ. Đây là chỗ tốt nhất để phát hiện một số 0 thừa.",
            ]},
            {"titulo": "Bao nhiêu tờ và bao nhiêu tệp", "paragrafos": [
                "Số tờ phụ thuộc vào số vé vừa trên mỗi tờ. Với 5.000 vé:",
            ], "lista": [
                "5 vé mỗi tờ: 1.000 tờ.",
                "8 vé mỗi tờ: 625 tờ.",
                "10 vé mỗi tờ: 500 tờ.",
            ]},
            {"titulo": "Vì sao có nhiều tệp PDF", "paragrafos": [
                "Mặc định là {t:modo_varios}, với tối đa 300 số trong mỗi tệp. Với 5.000 vé và 5 vé mỗi tờ, bạn sẽ có 17 tệp: mười sáu tệp với 300 số và tệp cuối với 200 số còn lại, từ 4801 đến 5000. Việc đánh số tiếp tục từ tệp này sang tệp kia, và tất cả được tải về trong một tệp ZIP.",
                "Các tệp nhỏ rất tiện: bạn có thể giao mỗi tình nguyện viên một tệp, chỉ in lại đúng tệp bị kẹt máy in, và mở bất kỳ tệp nào mà không phải chờ. Nếu xưởng in muốn một tài liệu duy nhất, hãy chọn {t:modo_unico}. Số tối đa cho mỗi tệp phải là bội số của số vé trên mỗi tờ; nếu không, trang web sẽ báo và gợi ý một giá trị.",
                "Về thời gian: theo số đo của chúng tôi trên máy chủ hiện tại, 5.000 số đã sẵn sàng trong khoảng mười giây. Thời gian có thể lâu hơn vì máy chủ chỉ làm một việc mỗi lần, và có thể có người đang chờ trước bạn.",
            ]},
            {"titulo": "Sê-ri cho nhiều người bán", "paragrafos": [
                "Trong {t:web_prefixos}, nhập ví dụ A-, B-, C-. Mỗi sê-ri lặp lại khoảng số và có các tệp PDF riêng: A-0001, B-0001, C-0001. Hãy chú ý phép tính: ba sê-ri từ 1 đến 1000 là 3.000 vé. Tiền tố có thể gồm chữ, khoảng trắng, dấu chấm, dấu gạch ngang và dấu gạch chéo, tối đa 6 ký tự, không có chữ số.",
                "Nếu muốn đánh số liên tục, bạn không cần tiền tố và chỉ chia khoảng số: một người từ 1 đến 100, người tiếp theo từ 101 đến 200. Sau này việc bốc thăm cũng dễ hơn.",
            ]},
            {"titulo": "Cắt mà không bị lẫn", "paragrafos": [
                "Bật {t:web_marcas} nếu mẫu là một vé đơn: trình tạo sẽ giãn các vé ra và vẽ các vạch ngắn ở lề để cắt bằng máy. Cần lề rộng ít nhất 3 mm.",
                "Các số đi theo thứ tự đọc của từng tờ: tờ đầu có 0001 đến 0005, tờ thứ hai có 0006 đến 0010. Nếu bạn cắt cả chồng một lần, mỗi xấp sẽ có các số theo nhóm năm. Muốn có các quyển liền mạch, hãy cắt từng tờ một, hoặc dành thời gian sắp các xấp lại theo thứ tự.",
            ]},
            {"titulo": "Một tờ thử tiết kiệm được cả ram giấy", "paragrafos": [
                "Trước khi in hàng trăm tờ, hãy in tờ đầu tiên và tờ cuối cùng. Đo một vé, cắt ra, đọc số ở cả cuống và phần chính, và xem máy in có cắt mất gì gần mép không. Cũng kiểm tra tệp cuối cùng có kết thúc đúng số bạn yêu cầu không.",
                "Giữ tệp ZIP đến ngày bốc thăm. Nếu một xấp bị ướt hoặc thất lạc, bạn chỉ cần in lại tệp của khoảng số đó, không phải tạo lại tất cả và không tạo số trùng.",
            ]},
            {"titulo": "Theo dõi và gửi xưởng in", "paragrafos": [
                "Tải danh sách bằng {t:web_exportar_csv} và {t:web_folha_controlo}, trong đó mỗi trang có 36 vé. Các sê-ri và số đã bỏ qua đều có trong cả hai.",
                "Nếu gửi cho xưởng in, {t:web_ficha_descarregar} tạo một bản tóm tắt đơn hàng để điền và gửi kèm các PDF. Việc đánh số đã được tính sẵn: hãy báo họ đừng đánh số lại. Yêu cầu một bản in thử và kiểm tra họ in ở 100%.",
                "Nếu bạn tạo nhiều bộ từ chương trình riêng, có thể dùng {api:API công khai}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Logo và màu của câu lạc bộ trên mọi vé bốc thăm",
        "resumo": "Đặt logo lên từng vé bốc thăm, đổi màu số và phân biệt các sê-ri bằng màu. Hoạt động với thiết kế từ Canva, thư viện hoặc trình chỉnh sửa.",
        "seccoes": [
            {"titulo": "Vì sao đáng làm", "paragrafos": [
                "Ở một thị trấn nhỏ, có thể có ba đợt bốc thăm đang lưu hành trong cùng một tuần. Một vé có huy hiệu câu lạc bộ và màu sắc của nhà tài trợ được nhận ra trước khi ai đọc số, và khiến người mua tin tưởng hơn.",
                "Bạn không cần vẽ lại thiết kế. Trình tạo đặt màu và logo lên trên mẫu bạn đã có, mà không làm thay đổi vị trí các số. Mẫu có thể đến từ Canva, từ thư viện hoặc từ {editor}.",
            ]},
            {"titulo": "Màu của các số", "paragrafos": [
                "Ở bước các số có trường {t:web_cor_numeros}. Chọn một màu, và mọi số sẽ được in bằng màu đó thay vì màu gốc. Trường này hoạt động với mọi mẫu, kể cả các tờ đã sắp sẵn.",
                "Hãy chọn màu đậm. Màu vàng hoặc cam nhạt trên nền trắng khó đọc, nhất là trong buổi tối. Nếu màu của câu lạc bộ là màu nhạt, hãy dùng nó trong thiết kế và giữ số ở màu đậm.",
            ]},
            {"titulo": "Logo", "paragrafos": [
                "Trường {t:web_logotipo} xuất hiện khi mẫu là một vé đơn được lặp lại trên tờ giấy. Đây là trường hợp của các thiết kế trong thư viện, của trình chỉnh sửa và của nhiều tệp Canva. Trường này nhận PNG hoặc JPG tối đa 2 MB, và PNG giữ được độ trong suốt, vì vậy huy hiệu không có nền sẽ đẹp hơn.",
                "Trong {t:web_logo_posicao}, tùy chọn {t:web_precario_auto} sẽ tìm vị trí mà huy hiệu không che số; hoặc bạn có thể chọn một góc. Đặt kích thước trong {t:web_logo_tamanho}, từ 10% đến 40% chiều cao vé. Logo được in trên mọi vé, không chỉ trên vé đầu tiên.",
                "Nếu tệp PDF của bạn đã có nhiều vé trên một trang, trường này sẽ không hiện. Khi đó, hãy đưa huy hiệu vào thiết kế trước khi xuất, hoặc chỉ xuất một vé và để trình tạo ghép thành tờ.",
            ]},
            {"titulo": "Màu cho từng sê-ri", "paragrafos": [
                "Nếu bạn bán các quyển khác nhau, hãy nhập tiền tố vào {t:web_prefixos}, ví dụ A- và B-, rồi bật {t:web_cor_serie}. Mỗi sê-ri có màu riêng cho tiền tố và các chữ số. Khi đó, màu của sê-ri được ưu tiên hơn màu của số.",
                "Điều này giúp tách vé người lớn và vé trẻ em, hai nhóm trong câu lạc bộ, hoặc hai đợt bốc thăm trong cùng một ngày. Người ở quầy có thể thấy ngay cuống trong tay thuộc sê-ri nào.",
            ]},
            {"titulo": "Xem trước khi in", "paragrafos": [
                "Nhấn {t:previa} sau mỗi thay đổi. Đảm bảo huy hiệu không che số, giá hoặc ngày. Nếu nó che một số, trang web sẽ cảnh báo; hãy đổi góc hoặc giảm kích thước. Một hình nhỏ bị kéo giãn sẽ bị mờ trên giấy, vì vậy hãy dùng tệp gốc chứ không dùng ảnh chụp màn hình từ mạng xã hội.",
                "Nếu in đen trắng, hãy hình dung kết quả: hai màu khác nhau có thể thành cùng một màu xám. Khi đó, hãy dựa vào tiền tố chứ không dựa vào màu để phân biệt sê-ri.",
            ]},
            {"titulo": "Ba ví dụ", "paragrafos": [
                "Một câu lạc bộ bóng đá có áo màu xanh dương chọn một thiết kế sáng màu trong thư viện, số màu xanh đậm và huy hiệu ở góc trên bên phải. Đó là 800 vé, 160 tờ với 5 vé mỗi tờ, tất cả đều có cùng một diện mạo.",
                "Một trường học bán vé cho hội chợ và cho chuyến đi của học sinh tốt nghiệp. Trường dùng cùng một thiết kế, tiền tố F- và P-, một màu cho mỗi sê-ri, và logo của hội phụ huynh. Không ai bị lẫn quyển ở quầy, và tiền của mỗi bên được đếm riêng.",
                "Một giáo xứ đã có thiết kế trên Canva với ô kính màu của nhà thờ. Họ không muốn thay đổi gì trong thiết kế: chỉ chọn một màu đỏ đậm cho các số, khớp với tiêu đề, rồi tạo.",
            ]},
            {"titulo": "Những gì được lưu lại", "paragrafos": [
                "Logo chỉ được dùng để tạo tệp và tuân theo các quy tắc như những tệp khác của phiên làm việc: nó rời khỏi máy chủ khi bạn nhấn {t:limpar} hoặc sau {min} phút không hoạt động. Liên kết đã sao chép có màu bạn đã chọn, nhưng không bao giờ có logo.",
                "Còn một ô tùy chọn {t:web_assinatura}, mặc định là tắt. Nếu bạn chỉ muốn vé hiển thị tên câu lạc bộ, hãy để tắt.",
                "Để thông báo đợt bốc thăm với cùng diện mạo, hãy làm một {cartaz} và dùng huy hiệu ở đó, để mọi người nhận ra ngay. Sau đó, {criar:tạo vé của bạn}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Vé bốc thăm nên có giá bao nhiêu? Tính trước đã",
        "resumo": "Tính doanh thu, lợi nhuận và số vé cần bán để đủ chi phí trước khi in, kèm ví dụ và phần dự trù cho vé không bán được.",
        "seccoes": [
            {"titulo": "Câu hỏi hay bị bỏ qua", "paragrafos": [
                "Người ta chọn một giải thưởng, nói “bán 20.000 đ một vé” rồi in vé. Chỉ đến cuối mới thấy phải bán gần hết mới đủ tiền trả giải. {calculadora} trả lời trước: bạn phải bán bao nhiêu vé để không lỗ, và còn lại bao nhiêu nếu mọi việc suôn sẻ.",
                "Mọi thứ được tính trong trình duyệt của bạn. Không con số nào được gửi lên máy chủ, và bạn có thể chọn tiền tệ.",
            ]},
            {"titulo": "Cần điền những gì", "paragrafos": [
                "Có năm trường:",
            ], "lista": [
                "{t:web_calc_custo_premios}: số tiền bạn trả cho giải thưởng. Giải thưởng được tặng thì tính bằng không.",
                "{t:web_calc_outros_custos}: in ấn, giấy, giấy phép, tiền thuê quầy.",
                "{t:web_calc_preco_bilhete}: giá vé bạn đang nghĩ đến.",
                "{t:web_calc_n_bilhetes}: số vé bạn sẽ đưa ra bán.",
                "{t:web_calc_percentagem}: tỷ lệ bạn kỳ vọng bán được.",
            ]},
            {"titulo": "Một ví dụ có tính toán", "paragrafos": [
                "Một câu lạc bộ chi 2.500.000 đ cho giải thưởng và 500.000 đ cho in ấn và giấy phép. Họ dự kiến bán 500 vé với giá 20.000 đ. Chi phí là 3.000.000 đ. Nếu bán hết, doanh thu là 10.000.000 đ và lợi nhuận 7.000.000 đ. Chỉ cần bán 150 vé là đủ bù chi phí.",
                "Bây giờ là phiên bản thận trọng. Nếu bán được 70%, tức 350 vé, doanh thu là 7.000.000 đ và lợi nhuận 4.000.000 đ. Hãy dùng con số này khi bạn hứa điều gì đó, như đồng phục mới hay một chuyến đi. Phần vượt quá là niềm vui thêm.",
            ]},
            {"titulo": "Khi các con số không khớp", "paragrafos": [
                "Một ý tưởng khác: giải thưởng 6.000.000 đ, chi phí khác 500.000 đ và 500 vé giá 10.000 đ. Bán hết thì thu được 5.000.000 đ và tốn 6.500.000 đ. Máy tính sẽ cảnh báo rằng đây là lỗ, thay vì để một con số âm lọt qua mắt bạn. Để bù chi phí cần 650 vé, nhiều hơn số vé thực có.",
                "Có ba cách thoát: tăng giá lên 20.000 đ (chỉ cần 325 vé), giảm chi phí giải thưởng, hoặc nhờ các cửa hàng địa phương tặng giải. Hãy thử từng cách; kết quả thay đổi khi bạn gõ.",
            ]},
            {"titulo": "Chọn giá", "paragrafos": [
                "Giá đúng là mức mà người ở nơi đó sẵn sàng trả mà không cần suy nghĩ nhiều. 10.000 đ bán nhanh nhưng cần nhiều người mua. 50.000 đ đòi hỏi một giải thưởng mà người ta thấy rõ giá trị. Cũng nghĩ đến tiền thối: giá tròn giúp tránh lộn xộn ở quầy.",
                "Về số vé, hãy tính số người bán và thời gian. Mười người, mỗi người bán 40 vé, là 400 vé, không phải 2.000. In quá nhiều vừa tốn giấy và mực, vừa tạo thêm những số không có chủ trong buổi bốc thăm.",
            ]},
            {"titulo": "Những chi phí hay bị quên", "paragrafos": [
                "Phép tính thường sai ở phía thiếu. Ngoài giải thưởng, hãy nghĩ đến giấy và mực hoặc hóa đơn của xưởng in, giấy phép hoặc thông báo khi cần, và mọi khoản phí thanh toán bạn phải trả. Cộng tất cả vào {t:web_calc_outros_custos}.",
                "Giải thưởng được tặng không tốn tiền, nhưng hãy thống nhất ai giao và giao khi nào. Nếu khoản tặng bị hủy, câu lạc bộ phải tự mua, vì vậy hãy làm một phép tính thứ hai có tính thêm số tiền đó.",
                "Hãy so sánh vài kịch bản trước khi quyết định. Với chi phí 3.000.000 đ trong ví dụ, 500 vé giá 10.000 đ bán được 70% sẽ còn lại 500.000 đ. Cùng tỷ lệ đó với giá 20.000 đ thì còn lại 4.000.000 đ. Nếu bạn nghĩ chỉ bán được một nửa ở giá 20.000 đ, bạn vẫn còn 2.000.000 đ, gấp bốn lần.",
            ]},
            {"titulo": "Sau khi bán: đối chiếu tiền", "paragrafos": [
                "Trên cùng trang, mục {t:web_reconciliar_titulo} so sánh số tiền đã nộp với số tiền dự kiến. Nhập giá, số vé người bán đã bán và số tiền họ đưa. Nếu họ bán 40 vé với giá 20.000 đ, bạn kỳ vọng 800.000 đ; nếu họ nộp 760.000 đ, thiếu 40.000 đ.",
                "Làm việc này từng người bán, ngay khi họ nộp tiền, để khỏi phải tìm chênh lệch vào cuối khi không ai còn nhớ nữa.",
            ]},
            {"titulo": "Từ máy tính đến vé", "paragrafos": [
                "Khi các con số đã hợp lý, nút tạo vé sẽ đưa bạn đến {criar:trình tạo} với khoảng số đã điền sẵn. Ở đó, nếu điền {t:web_preco_cada}, bạn sẽ thấy lại đợt bốc thăm thu được bao nhiêu.",
                "Máy tính không tính thuế và không biết quy định địa phương của bạn. Với một đợt bốc thăm lớn, hãy trao đổi với người lo sổ sách của câu lạc bộ và kiểm tra giấy phép.",
                "Hãy ghi các con số bạn đã dùng trên giấy, cùng với biên bản họp hoặc sổ sách. Năm sau, bạn sẽ biết mình đã chi bao nhiêu, đưa bao nhiêu vé ra bán và thực sự bán được bao nhiêu, và tỷ lệ không còn là đoán mò nữa. Nếu năm đầu bạn bán được 310 trên 500, hãy bắt đầu năm thứ hai với 60%.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Mã QR xác minh trên mỗi vé bốc thăm",
        "resumo": "Mã QR của trình tạo xác nhận gì khi được quét, không xác nhận gì, cách bật nó, và cách tránh tranh cãi ở cửa và trong buổi bốc thăm.",
        "seccoes": [
            {"titulo": "Mã QR là gì", "paragrafos": [
                "Trình tạo có thể đặt một mã QR ở một góc của mỗi vé. Mỗi mã khác nhau và được ký: nó kết hợp đợt bốc thăm, sê-ri và số. Khi quét bằng camera điện thoại, một trang đơn giản sẽ mở ra, cho biết vé thuộc đợt bốc thăm nào, số nào, và mã có hợp lệ hay không.",
                "Nếu ai đó bịa ra một số hoặc sửa nội dung của mã, chữ ký sẽ không khớp, và trang sẽ báo mã không hợp lệ hoặc đã bị sửa đổi. Không cần ứng dụng hay thiết bị đặc biệt nào.",
            ]},
            {"titulo": "Những gì nó không xác nhận", "paragrafos": [
                "Hãy nói rõ với mọi người. Trang này không cho biết vé đã được thanh toán hay đã trúng giải: điều đó vẫn thuộc trách nhiệm của người tổ chức. Một vé bị người khác sao chép hoặc làm lại sẽ hiện cùng mã, nên riêng mã QR không thể quyết định ai đúng.",
                "Khi nghi ngờ, điều quyết định là cuống vé và sổ bán vé: số đó do ai nhận, lúc nào và đã trả cho ai. Mã QR giúp xác nhận thông tin trên vé; nó không thay thế được sổ đó.",
            ]},
            {"titulo": "Cách bật", "paragrafos": [
                "Trong trang {criar:Tạo vé số của tôi}, chọn mẫu và số như bình thường. Nếu mẫu là một vé đơn được lặp lại trên tờ, hộp {t:web_qr} sẽ xuất hiện trong các tùy chọn. Đánh dấu vào. Trong {t:web_qr_posicao}, tùy chọn {t:web_precario_auto} sẽ tránh các số; bạn cũng có thể chọn một góc và thay đổi {t:web_qr_tamanho}. Luôn xem phần xem trước để đảm bảo mã không che thứ quan trọng.",
                "Mã QR có giới hạn riêng: tối đa {max_qr} số cho mỗi yêu cầu khi có QR, ít hơn mức {max_numeros} khi không có. Nếu không thấy hộp, hoặc mẫu của bạn đã có nhiều vé trên một trang, hoặc dịch vụ chưa bật tùy chọn này.",
            ]},
            {"titulo": "Mã nhận dạng đợt bốc thăm", "paragrafos": [
                "Khi bật QR, trường {t:web_qr_id} được điền tám ký tự. Mã này hiện trên trang mà mã QR mở ra, và giúp phân biệt đợt bốc thăm của bạn với các đợt khác cùng tên: có rất nhiều đợt “Bốc thăm Giáng sinh”.",
                "Hãy đăng nó trên áp phích hoặc trang mạng xã hội của hội để người mua có thể đối chiếu. Trùng khớp chỉ cho thấy đó là cùng một đợt bốc thăm, không cho thấy vé là thật. Cũng hãy giữ lại cho riêng mình: để in lại cùng một đợt, bạn phải dùng cùng mã nhận dạng.",
            ]},
            {"titulo": "Thử trước khi in tất cả", "paragrafos": [
                "In một tờ ở 100% và quét hai ba mã bằng những điện thoại khác nhau. Nếu đọc chậm, hãy phóng to mã QR hoặc chuyển nó sang vùng nền sáng. Giấy bóng và ánh sáng yếu làm việc quét khó hơn.",
                "Kiểm tra số trên trang có khớp với số in trên vé không. Việc này chỉ mất một phút và có thể phát hiện, ví dụ, một tờ cũ lẫn vào các tờ mới.",
            ]},
            {"titulo": "Dùng trong ngày", "paragrafos": [
                "Ở cửa đông người, chỉ quét những vé gây thắc mắc, không quét tất cả. So sánh ba thứ: tên đợt bốc thăm, mã nhận dạng và số. Sau đó tìm số trên phiếu kiểm soát của bạn.",
                "Khi trao giải, hãy yêu cầu xem vé, đối chiếu cuống tương ứng, rồi mới xem mã QR. Về chính buổi bốc thăm, có {sorteio:trang bốc thăm}. Nếu hai vé trùng số, hãy quyết định theo sổ bán vé, không theo người đưa mã ra trước.",
            ]},
            {"titulo": "In lại mà không lẫn lộn", "paragrafos": [
                "Đôi khi một quyển bị mất, hoặc máy in làm hỏng một tờ. Chỉ cần tạo lại khoảng số còn thiếu, với cùng tên tệp, tiền tố và mã nhận dạng. Như vậy trang ẩn sau mã vẫn nói đúng điều mà các vé đã phát ra nói.",
                "Hãy hủy các tờ bị hỏng. Hai vé giống nhau đang lưu hành chính là cuộc tranh cãi bạn muốn tránh, dù có QR hay không.",
            ]},
            {"titulo": "Bạn có thực sự cần QR không?", "paragrafos": [
                "Với đợt bốc thăm 100 vé của một lớp, bán cho bạn học và người thân, cuống vé là đủ. Mã QR có giá trị khi vé qua nhiều tay, được bán cho người lạ, có giải thưởng giá trị, và khi có người cần kiểm tra vé ở cửa.",
                "Nếu dùng QR, hãy giải thích cho người bán nó làm gì và không làm gì. Một câu là đủ: nó xác nhận thông tin của vé, không xác nhận thanh toán. Như vậy không ai hứa với người mua nhiều hơn mức đó.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Buổi bốc thăm mà ai cũng có thể tự kiểm tra",
        "resumo": "Cách bốc thăm số một cách có thể lặp lại: mã công khai của drand, loại bỏ các số chưa bán, nhiều giải thưởng và liên kết để kiểm tra.",
        "seccoes": [
            {"titulo": "Vì sao có nghi ngờ", "paragrafos": [
                "Ai đó rút một mảnh giấy từ túi, cháu của thủ quỹ trúng giải, và có người không tin. Ngay cả khi mọi thứ đều trung thực, những người không có mặt không có cách nào biết. Giải pháp không phải là đòi lòng tin, mà là tổ chức một buổi bốc thăm có thể lặp lại.",
                "Trang {sorteio} hoạt động theo cách đó. Kết quả chỉ phụ thuộc vào bốn thứ: khoảng số, các số bị loại, số lượng cần bốc và một mã bốc thăm công khai. Với cùng dữ liệu, trên bất kỳ điện thoại nào cũng ra cùng các số. Việc tính toán diễn ra trong trình duyệt của bạn.",
            ]},
            {"titulo": "Mã bốc thăm công khai", "paragrafos": [
                "Nếu ai đó tự chọn mã, họ có thể thử nhiều mã cho đến khi có kết quả ưng ý. Vì vậy, mã chỉ nên được biết sau khi bán xong, và không ai có thể kiểm soát nó.",
                "Chúng tôi đề xuất drand: một nguồn số ngẫu nhiên công khai, công bố giá trị mới theo các khoảng thời gian đều đặn. Nút {t:web_sorteio_drand} sẽ điền vào một chuỗi bắt đầu bằng “drand:”, kèm số vòng và giá trị của vòng đó. Khi nhấn nút này, trình duyệt của bạn kết nối với một dịch vụ bên ngoài, và dịch vụ đó nhận địa chỉ IP của bạn.",
                "Điều quan trọng là thông báo trước: “Buổi bốc thăm sẽ dùng drand vào thứ Bảy lúc 21 giờ, sau khi bán xong.” Nếu bạn gõ tay một mã, mã đó phải là thứ không ai kiểm soát được.",
            ]},
            {"titulo": "Từng bước", "paragrafos": ["Trong ví dụ này, các số từ 1 đến 500 được đưa ra bán, một số không bán được, và có ba giải thưởng."], "lista": [
                "Nhập 1 vào {t:de} và 500 vào {t:ate}.",
                "Trong {t:web_sorteio_quantos}, nhập 3.",
                "Trong {t:web_saltar}, nhập các số chưa bán, ví dụ 13, 100-110.",
                "Cho người tham gia xem danh sách này trước khi lấy mã.",
                "Đến giờ đã thông báo, nhấn {t:web_sorteio_drand}.",
                "Nhấn {t:web_sorteio_sortear} và đọc các số theo thứ tự chúng xuất hiện.",
            ]},
            {"titulo": "Bốc từng giải một", "paragrafos": [
                "Nếu muốn tạo không khí hồi hộp và bốc từng giải vào những thời điểm khác nhau, hãy đánh dấu {t:web_sorteio_premios}. Mỗi giải có mã riêng và có thể kiểm tra riêng. {t:web_sorteio_ler_voz} đọc số thành tiếng, rất hữu ích trong một hội trường ồn ào.",
                "Nếu đợt bốc thăm có các sê-ri như A- và B-, hãy thống nhất trước xem mỗi sê-ri có được bốc riêng không. Trang này bốc số, không bốc chữ.",
            ]},
            {"titulo": "Ví dụ một thông báo", "paragrafos": [
                "Hãy đăng trên áp phích và mạng xã hội một câu như thế này: “Bán vé đến 20 giờ thứ Bảy. Bốc thăm lúc 21 giờ tại trụ sở, dùng mã drand lấy đúng vào thời điểm đó. Các số chưa bán sẽ bị loại và danh sách được dán công khai trước.” Mọi thứ được thống nhất trước khi có người thắng, và đó chính là điều làm cho kết quả có sức thuyết phục.",
            ]},
            {"titulo": "Buổi bốc thăm này không làm được gì", "paragrafos": [
                "Một trang web bốc số không tạo ra hiệu lực pháp lý cho đợt bốc thăm và không thay thế giấy phép. Ở nhiều nơi cần có giấy phép, và cơ quan cấp phép có thể yêu cầu một phương thức khác hoặc có người chứng kiến độc lập. Hãy thống nhất phương thức với cơ quan đó trước khi bán vé.",
                "Trang này cũng không biết ai đã mua gì. Số vào, số ra. Danh sách người đã thanh toán vẫn là của bạn: trên phiếu kiểm soát hoặc trong tệp CSV. Trước khi trao giải, hãy đối chiếu cuống với số.",
            ]},
            {"titulo": "Chia sẻ và kiểm tra", "paragrafos": [
                "Sau khi bốc thăm, sao chép hoặc chia sẻ liên kết bằng {t:web_sorteio_partilhar}. Người mở liên kết sẽ thấy cùng dữ liệu và cùng kết quả, dù họ không có mặt. Cũng hãy công bố khoảng số, danh sách số bị loại và mã.",
                "Ai muốn đi xa hơn có thể xác nhận giá trị của vòng đó trên drand và tính lại bằng phương pháp được mô tả trên trang, mà không cần dựa vào trang web này.",
                "Trong lễ trao giải, bạn cũng có thể tải về một {t:web_cartao_titulo}, hiển thị giải thưởng và số đã trúng.",
            ]},
            {"titulo": "Nên nói gì trong hội trường", "paragrafos": [
                "Trước khi nhấn nút, hãy giải thích buổi bốc thăm trong ba câu: đây là các số đã bán, mã đến từ một nguồn mà không ai trong ban tổ chức kiểm soát, và bất kỳ ai cũng có thể lặp lại buổi bốc thăm ở nhà bằng liên kết. Sau đó chiếu màn hình hoặc cho người gần đó xem điện thoại của bạn.",
                "Đừng bốc lại chỉ vì người trúng giải không có mặt. Kết quả đã ra thì có hiệu lực. Trước khi bán vé, hãy ghi trong thể lệ điều gì xảy ra với giải không ai nhận và trong bao lâu có thể nhận. Chưa có vé? {criar:Tạo vé tại đây}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Trình tạo vé không cần tài khoản: những gì được giữ lại",
        "resumo": "Không đăng ký, không mật khẩu. Tìm hiểu điều gì xảy ra với mẫu, PDF và những gì còn lại trong trình duyệt, và cách xóa tất cả khi bạn hoàn tất.",
        "seccoes": [
            {"titulo": "Không đăng ký", "paragrafos": [
                "Làm vé bốc thăm không nên đòi bạn cung cấp địa chỉ email. Trình tạo không có tài khoản và không có mật khẩu: bạn mở trang, tải tệp lên, chọn số và tải về. Một trường học, một hội hay một xưởng in đều dùng nó theo cách giống nhau.",
                "Không có tài khoản kéo theo một hệ quả cần biết: trang web không lưu trữ hồ sơ của bạn. PDF bạn tải về chính là bản sao của bạn. Hãy giữ nó cẩn thận.",
            ]},
            {"titulo": "Tệp của bạn đi đâu", "paragrafos": [
                "Mẫu và các chữ số của bạn được gửi vào một phiên tạm trên máy chủ, vì các PDF được tạo ở đó. Chúng bị xóa sau {min} phút không hoạt động, hoặc ngay khi bạn nhấn {t:limpar}. Trang web sẽ cảnh báo khi phiên sắp hết hạn và cho phép bạn tiếp tục.",
                "Nếu bạn lỡ đóng trang và quay lại ngay sau đó trên cùng trình duyệt, phiên có thể được tiếp tục. Nếu đã quá thời hạn, hãy tải lại các tệp.",
            ]},
            {"titulo": "Xóa tất cả", "paragrafos": [
                "{t:limpar} xóa mẫu, các chữ số và tệp đã tạo của bạn, và đặt lại các trường. Nó cũng xóa bản sao tệp chữ số được lưu trong trình duyệt. Hãy dùng nó trên máy tính dùng chung, chẳng hạn ở thư viện, trường học hoặc văn phòng hội.",
                "Hãy tải các PDF về trước. Sau khi xóa, chúng không thể khôi phục.",
            ]},
            {"titulo": "Những gì còn lại trong trình duyệt", "paragrafos": [
                "Để bạn khỏi phải làm lại, trình duyệt ghi nhớ ngôn ngữ, giao diện và các giá trị biểu mẫu gần nhất, và có thể giữ tệp chữ số. Không thứ nào trong số đó được gửi đến một tài khoản.",
                "Nếu nhấn {t:web_guardados_guardar}, mẫu, các chữ số và tùy chọn của bạn được lưu dưới một tên trong {t:web_guardados_titulo}, chỉ trên trình duyệt đó. Để chuyển sang thiết bị khác, bạn có thể yêu cầu một mã: chỉ tên và tùy chọn được chuyển đi, không bao giờ có tệp, và mã có hiệu lực 90 ngày.",
                "Có hai loại liên kết cũng lưu một số thứ. {t:web_copiar_ligacao} đưa các số và tùy chọn vào chính địa chỉ. Chia sẻ một thiết kế từ {editor}, khi có sẵn, sẽ giữ thiết kế đó 90 ngày mà không kèm hình ảnh.",
            ]},
            {"titulo": "Trang web đếm những gì", "paragrafos": [
                "Để biết dịch vụ có được dùng hay không, hệ thống ghi lại các con số: lượt truy cập, số lần tạo, số lần tải về, ngôn ngữ, giao diện, loại màn hình và mã quốc gia. Chính sách nói rằng địa chỉ IP, tên tệp và nội dung tệp không được lưu. Địa chỉ IP chỉ được dùng trong bộ nhớ một lúc để giới hạn yêu cầu và ngăn lạm dụng, và nhà cung cấp lưu trữ có thể ghi nhận nó trong nhật ký kỹ thuật của họ.",
                "{privacidade:Chính sách quyền riêng tư} là văn bản có giá trị. Hãy đọc nó, nhất là khi bạn đại diện cho một trường học hoặc một tổ chức có quy định dữ liệu riêng.",
                "Trong các bài viết trên blog này, hình ảnh video đến từ trang web này. Trình phát YouTube chỉ mở sau khi bạn nhấp vào, và từ thời điểm đó trình duyệt của bạn mới giao tiếp với YouTube.",
            ]},
            {"titulo": "Làm việc theo nhóm", "paragrafos": [
                "Không có tài khoản, việc chia sẻ được thực hiện bằng tệp. Người chuẩn bị bốc thăm gửi PDF cho người in, và gửi danh sách CSV cho người ghi nhận bán vé. Để người khác làm lại công việc, hãy gửi mẫu, tệp chữ số và liên kết đã sao chép, trong đó có các số và tùy chọn.",
                "Mỗi thẻ trình duyệt có phiên riêng, vì vậy bạn có thể chuẩn bị hai đợt bốc thăm khác nhau cạnh nhau mà đợt này không ghi đè đợt kia.",
            ]},
            {"titulo": "Giới hạn", "paragrafos": [
                "Miễn phí và không cần tài khoản không có nghĩa là không có giới hạn. Mỗi tệp tối đa {upload_mb} MB, mỗi yêu cầu tối đa {max_numeros} số, có giới hạn số yêu cầu mỗi phút, và máy chủ chỉ xử lý một việc tạo mỗi lần. Với một đợt bốc thăm bình thường, bạn hầu như không nhận thấy.",
                "Nếu bạn lo ngại về thông tin người mua, hãy lưu ý rằng trình tạo không yêu cầu những thông tin đó. Danh sách tên và liên hệ là của bạn: nằm trong tệp CSV hoặc trên giấy. Hãy giữ gìn cẩn thận, chỉ thu thập điều cần thiết, và hủy khi không còn cần.",
                "Khi đã sẵn sàng, {criar:bắt đầu từ đây}. Nếu còn thắc mắc, hãy xem {faq:các câu hỏi thường gặp}.",
            ]},
            {"titulo": "Quy trình cho máy tính dùng chung", "paragrafos": [
                "Ở văn phòng hội, cùng một máy tính phục vụ nhiều người. Một quy trình ngắn giúp công việc của người này không hiện ra cho người sau:",
            ], "lista": [
                "Tạo các PDF và tải tệp ZIP về.",
                "Sao chép các tệp sang USB hoặc gửi cho người sẽ in.",
                "Nhấn {t:limpar}.",
                "Xóa tệp ZIP khỏi thư mục tải xuống; thư mục đó thuộc về máy tính, không thuộc về trang web.",
            ]},
        ],
    },
}
