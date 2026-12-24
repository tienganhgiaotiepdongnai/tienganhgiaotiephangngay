"""Structured curriculum map for the public learning site.
Content is authored locally; the map is a syllabus/checklist, not a claim that every unit has a full lesson yet.
"""
from html import escape

VOCAB = [
("Nền tảng cá nhân", "Bảng chữ cái và đánh vần; số đếm, số thứ tự; ngày, tháng, giờ; màu sắc; quốc gia và quốc tịch."),
("Con người", "Gia đình và quan hệ; ngoại hình; tính cách; cảm xúc; cơ thể; quần áo và phụ kiện."),
("Sinh hoạt", "Nhà cửa và đồ đạc; phòng và vị trí; thói quen; việc nhà; thời gian rảnh; sở thích."),
("Ăn uống", "Thực phẩm; rau củ và trái cây; đồ uống; bữa ăn; gọi món; khẩu vị; chế độ ăn và dị ứng."),
("Sức khỏe", "Triệu chứng; bộ phận cơ thể; khám bệnh; thuốc thông dụng; vận động; giấc ngủ và sức khỏe tinh thần."),
("Học tập", "Trường lớp; môn học; đồ dùng học tập; kỳ thi; kỹ năng học; khóa học và đào tạo."),
("Công việc", "Nghề nghiệp; nơi làm việc; nhiệm vụ; ca làm; công cụ; quy trình; an toàn lao động."),
("Văn phòng", "Email; lịch họp; lịch làm việc; tài liệu; báo cáo; thuyết trình; phản hồi và phối hợp nhóm."),
("Giao tiếp xã hội", "Chào hỏi; giới thiệu; làm quen; mời; cảm ơn; xin lỗi; đồng ý và từ chối lịch sự."),
("Địa điểm", "Trong thành phố; tòa nhà; cửa hàng; cơ sở công cộng; chỉ đường; vị trí và khoảng cách."),
("Di chuyển", "Phương tiện; vé; lịch trình; giao thông; hỏi đường; thuê xe; sự cố và an toàn."),
("Du lịch", "Đặt chuyến; sân bay; nhà ga; khách sạn; hành lý; tham quan; hải quan và tình huống khẩn cấp."),
("Mua sắm", "Kích cỡ; chất liệu; giá cả; giảm giá; đổi trả; thanh toán; mua sắm trực tuyến."),
("Dịch vụ", "Ngân hàng; bưu điện; sửa chữa; giao hàng; chăm sóc khách hàng; khiếu nại và hoàn tiền."),
("Tài chính", "Thu nhập; chi tiêu; ngân sách; tiết kiệm; hóa đơn; thanh toán; lãi suất và đầu tư cơ bản."),
("Công nghệ", "Thiết bị; phần mềm; Internet; dữ liệu; bảo mật; trí tuệ nhân tạo; lỗi kỹ thuật và hỗ trợ."),
("Môi trường", "Thời tiết; khí hậu; năng lượng; rác thải; tái chế; ô nhiễm; đa dạng sinh học."),
("Văn hóa", "Phong tục; lễ hội; nghệ thuật; âm nhạc; phim ảnh; sách; truyền thông và khác biệt văn hóa."),
("Thể thao", "Môn thể thao; luật chơi; luyện tập; thể lực; thi đấu; kết quả và cổ vũ."),
("Quan hệ", "Bạn bè; đồng nghiệp; giao tiếp gia đình; xây dựng lòng tin; xung đột và hòa giải."),
("Nhà ở", "Tìm nhà; thuê nhà; hợp đồng; tiện nghi; hàng xóm; sửa chữa; chuyển nhà."),
("Pháp lý và quy định", "Giấy tờ; điều khoản; quyền và nghĩa vụ; quy trình; tuân thủ; bảo hiểm."),
("Kinh doanh", "Khách hàng; sản phẩm; thị trường; bán hàng; dịch vụ; doanh thu; mô hình kinh doanh."),
("Quản trị", "Mục tiêu; chiến lược; lãnh đạo; quản lý thay đổi; hiệu suất; rủi ro và nguồn lực."),
("Tư duy và lập luận", "Nguyên nhân; kết quả; giả định; bằng chứng; so sánh; đánh giá; mức độ chắc chắn."),
("Cảm xúc và sắc thái", "Đồng cảm; thất vọng; hào hứng; dè dặt; ngoại giao; nhấn mạnh và giảm nhẹ."),
("Từ vựng học thuật", "Tiền tố; hậu tố; gốc từ; danh hóa; từ ghép; thuật ngữ; văn phong học thuật."),
("Cụm từ kết hợp", "Collocations theo động từ, danh từ, tính từ; cụm giới từ; mẫu câu cố định."),
("Phrasal verbs", "Động từ hai/thành phần; nghĩa đen và nghĩa bóng; tách được/không tách được; ngữ cảnh."),
("Thành ngữ", "Thành ngữ thường gặp; cách dùng tự nhiên; mức độ trang trọng; tránh dịch từng từ."),
("Từ đồng nghĩa", "Phân biệt sắc thái; mức độ trang trọng; từ trái nghĩa; từ gần âm dễ nhầm."),
("Miêu tả", "Hình dáng; kích thước; chất lượng; vị trí; xu hướng; số liệu và biểu đồ."),
("Thời gian và tần suất", "Mốc thời gian; thời lượng; tần suất; trình tự; hạn chót; lịch hẹn."),
("Số lượng và đo lường", "Đơn vị; trọng lượng; kích thước; tỷ lệ; phân số; số liệu và xấp xỉ."),
("An toàn", "Cảnh báo; biển báo; quy tắc; tai nạn; sơ cứu cơ bản; yêu cầu trợ giúp."),
("Truyền thông", "Tin tức; mạng xã hội; quảng cáo; thông điệp; phỏng vấn; thông tin sai lệch."),
("Phát triển cá nhân", "Mục tiêu; thói quen; điểm mạnh; điểm cần cải thiện; phản tư; quản lý thời gian."),
("Sự kiện", "Sinh nhật; đám cưới; hội nghị; buổi gặp mặt; lời chúc; xác nhận tham dự."),
("Dịch vụ công", "Cơ quan; thủ tục; biểu mẫu; lịch hẹn; yêu cầu hỗ trợ; giải thích quy định."),
("Giao tiếp đa văn hóa", "Cách xưng hô; phép lịch sự; khoảng cách giao tiếp; hàm ý; tránh hiểu lầm."),
]

GRAMMAR = [
("Từ loại và cấu tạo từ", "Danh từ, động từ, tính từ, trạng từ, đại từ, giới từ, liên từ, mạo từ; tiền tố và hậu tố.", "She speaks clearly. / Her explanation is clear."),
("Trật tự câu cơ bản", "Chủ ngữ – động từ – tân ngữ; vị trí trạng từ; bổ ngữ; câu khẳng định, phủ định.", "They usually finish work at six."),
("Hiện tại đơn và hiện tại tiếp diễn", "Thói quen, sự thật, lịch trình; hành động đang diễn ra và tình huống tạm thời.", "He works here. / He is working now."),
("Quá khứ đơn và quá khứ tiếp diễn", "Sự kiện đã kết thúc; hành động đang diễn ra tại một thời điểm quá khứ; when/while.", "I was cooking when she called."),
("Hiện tại hoàn thành", "Trải nghiệm, kết quả hiện tại, khoảng thời gian chưa kết thúc; for/since/already/yet.", "I have worked here for three years."),
("Các thì hoàn thành và tương lai", "Quá khứ hoàn thành; tương lai đơn/tiếp diễn/hoàn thành; mốc thời gian và trình tự.", "By Friday, we will have finished the report."),
("Câu hỏi và câu hỏi gián tiếp", "Yes/No, Wh-, câu hỏi đuôi, câu hỏi lịch sự, trật tự từ trong câu hỏi gián tiếp.", "Could you tell me where the station is?"),
("Mạo từ và từ hạn định", "A/an/the/zero article; this/that; some/any; much/many; each/every; few/little.", "Could I have some water?"),
("Danh từ đếm được và không đếm được", "Số ít/số nhiều; lượng từ; danh từ tập hợp; danh từ ghép.", "There is some information on the website."),
("Đại từ và sở hữu", "Đại từ chủ ngữ/tân ngữ; tính từ và đại từ sở hữu; phản thân; đại từ bất định.", "The manager spoke to us herself."),
("Giới từ", "Thời gian, địa điểm, phương hướng; giới từ đi với tính từ/động từ; cụm giới từ.", "The meeting starts at nine on Monday."),
("Động từ khuyết thiếu", "Can/could, may/might, must, have to, should, ought to, needn't; khả năng và nghĩa vụ.", "You should check the figures again."),
("So sánh", "So sánh hơn/nhất; as…as; less/fewer; cấu trúc tăng tiến và so sánh kép.", "This route is much faster than the old one."),
("Động từ nguyên mẫu và V-ing", "Gerund/infinitive; động từ theo sau; thay đổi nghĩa; mục đích.", "We decided to postpone the meeting."),
("Câu điều kiện", "Zero, first, second, third và mixed conditionals; unless; provided that; wish/if only.", "If we had left earlier, we would have arrived on time."),
("Câu bị động", "Bị động theo thì; by-agent; get-passive; bị động với động từ tường thuật.", "The documents were sent yesterday."),
("Câu tường thuật", "Lùi thì; đổi đại từ/trạng từ thời gian; tường thuật câu hỏi, yêu cầu và mệnh lệnh.", "She said that she would call the following day."),
("Mệnh đề quan hệ", "Defining/non-defining; who/which/that/whose/where; rút gọn mệnh đề quan hệ.", "The colleague who joined yesterday is from Hue."),
("Liên từ và mệnh đề trạng ngữ", "Nguyên nhân, kết quả, nhượng bộ, mục đích, thời gian và điều kiện.", "Although it was late, we continued the discussion."),
("Cấu trúc nhấn mạnh và đảo ngữ", "Cleft sentences; fronting; inversion với never, rarely, not until; do-emphasis.", "Rarely have we seen such a clear result."),
("Phrasal verbs và giới từ đi kèm", "Nghĩa, tân ngữ, khả năng tách; verb + preposition; ghi nhớ theo cụm.", "Please look into the issue and get back to me."),
("Mệnh đề phân từ và rút gọn", "Present/past participle clauses; reduced clauses; tránh dangling modifiers.", "Having reviewed the data, we changed the plan."),
("Câu giả định và văn phong trang trọng", "Subjunctive; suggest/recommend/insist; cấu trúc trang trọng trong email và đề xuất.", "We recommend that he be informed immediately."),
("Liên kết và mạch lạc văn bản", "Tham chiếu; từ nối; phép lặp có kiểm soát; song song; dấu câu và cấu trúc đoạn.", "First, define the issue; nevertheless, consider the cost."),
]

PRON = [
("Bảng chữ cái và tên chữ", "Tên 26 chữ cái; đánh vần tên riêng, email, địa chỉ và mã số.", "A /eɪ/, E /iː/, I /aɪ/"),
("Nguyên âm ngắn và dài", "Phân biệt độ dài và chất lượng nguyên âm; nghe cặp tối thiểu.", "ship / sheep; full / fool"),
("Nguyên âm đơn", "Các nguyên âm đơn phổ biến trong giọng Anh-Mỹ và Anh-Anh; vị trí lưỡi và môi.", "/ɪ/, /e/, /æ/, /ʌ/, /ɑː/, /ɒ/, /ʊ/, /uː/"),
("Nguyên âm đôi", "Di chuyển khẩu hình giữa hai thành phần nguyên âm; luyện nghe và nói.", "/eɪ/, /aɪ/, /ɔɪ/, /aʊ/, /əʊ/"),
("Phụ âm hữu thanh và vô thanh", "Cảm nhận rung thanh quản; phân biệt các cặp phụ âm.", "/s/–/z/, /f/–/v/, /t/–/d/"),
("Âm /θ/ và /ð/", "Đặt đầu lưỡi đúng vị trí; phân biệt âm trong từ chức năng và từ nội dung.", "think / this / mother"),
("Âm cuối", "Không bỏ âm cuối; phân biệt phụ âm cuối ảnh hưởng nghĩa và số nhiều.", "rice / rise; cap / cab"),
("Cụm phụ âm", "Luyện cụm đầu/cuối từ; tránh thêm nguyên âm không cần thiết.", "street, asked, texts"),
("Đuôi -s và -es", "Ba cách đọc /s/, /z/, /ɪz/; liên hệ âm cuối của từ gốc.", "books / bags / watches"),
("Đuôi -ed", "Ba cách đọc /t/, /d/, /ɪd/; nhận diện âm trước hậu tố.", "worked / played / needed"),
("Trọng âm từ", "Xác định âm tiết mạnh; trọng âm danh từ/động từ; hậu tố ảnh hưởng trọng âm.", "PREsent / preSENT; phoTOgraph"),
("Trọng âm câu", "Nhấn từ mang thông tin mới; thay đổi trọng âm làm đổi ý đối lập.", "I wanted the BLUE one, not the black one."),
("Nhịp điệu", "Nhịp tiếng Anh dựa trên trọng âm; giảm âm tiết không nhấn.", "I NEED to GO to WORK."),
("Nối âm", "Phụ âm nối nguyên âm; phụ âm giống nhau; nối âm trong cụm từ.", "pick_it_up; turn_off"),
("Dạng yếu", "Schwa và dạng yếu của từ chức năng trong lời nói tự nhiên.", "to /tə/, and /ən/, can /kən/"),
("Lược âm và đồng hóa", "Nhận diện biến đổi âm trong hội thoại nhanh; luyện nghe trước khi bắt chước.", "next day; would you"),
("Ngữ điệu", "Ngữ điệu xuống/lên; câu hỏi; xác nhận; ngạc nhiên; lịch sự và chưa kết thúc.", "You're ready. / Are you ready?"),
("Schwa /ə/", "Âm trung tính trong âm tiết không nhấn; vai trò trong nhịp điệu.", "about, support, teacher"),
("Cặp từ dễ nhầm", "Luyện phân biệt âm gần nhau bằng ngữ cảnh và cặp tối thiểu.", "live / leave; bad / bed"),
("Đọc phiên âm IPA", "Nhận diện ký hiệu IPA; tra từ điển; phân biệt biến thể Anh-Anh/Anh-Mỹ.", "Đọc phiên âm trước khi nghe mẫu."),
("Shadowing", "Nghe câu ngắn, nhại theo nhịp và ngữ điệu; tăng dần tốc độ.", "Nghe – dừng – nhại – ghi âm – so sánh."),
("Độ rõ và tính dễ hiểu", "Ưu tiên âm cuối, trọng âm từ/câu và nhịp; không đồng nhất accent với độ chính xác.", "Ghi âm 30 giây và tự đánh giá mức dễ hiểu."),
]

SKILLS = {
"listening": ("Nghe", [
("Nhận diện âm và chữ", "Nghe tên chữ, đánh vần, cặp âm gần nhau."), ("Số và thông tin cá nhân", "Nghe số điện thoại, tuổi, địa chỉ, email."), ("Giờ và ngày tháng", "Nghe giờ hẹn, ngày, tháng, lịch trình."), ("Từ khóa và ý chính", "Dự đoán chủ đề, bắt từ khóa và ý tổng quát."), ("Hội thoại chào hỏi", "Nhận diện người nói, quan hệ và mục đích."), ("Gia đình và thói quen", "Nghe chi tiết về người, hoạt động và tần suất."), ("Mua sắm và giá cả", "Nghe giá, số lượng, kích cỡ và lựa chọn."), ("Nhà hàng và dịch vụ", "Nghe yêu cầu, món ăn, xác nhận và thanh toán."), ("Chỉ đường và phương tiện", "Theo dõi địa điểm, hướng đi và điểm dừng."), ("Thông báo công cộng", "Nghe thông báo ở nhà ga, sân bay và nơi công cộng."), ("Tin nhắn thoại", "Xác định người gọi, lý do và việc cần làm."), ("Hội thoại công việc", "Nghe nhiệm vụ, người phụ trách và thời hạn."), ("Cuộc họp", "Ghi ý chính, quyết định và đầu việc."), ("Phỏng vấn", "Nghe câu hỏi, năng lực và ví dụ minh họa."), ("Bài trình bày", "Theo dõi cấu trúc, luận điểm và ví dụ."), ("Quan điểm và thái độ", "Nhận ra đồng tình, dè dặt, phản đối và mỉa mai."), ("Hàm ý", "Suy luận điều người nói không nói trực tiếp."), ("Số liệu và biểu đồ", "Nghe xu hướng, tỷ lệ, so sánh và thay đổi."), ("Giọng nói và accent", "Làm quen các giọng phổ biến, không lệ thuộc một accent."), ("Connected speech", "Nhận diện nối âm, dạng yếu và lược âm."), ("Nghe không phụ đề", "Nghe lần đầu không nhìn transcript; ghi ý chính."), ("Nghe điền thông tin", "Điền tên, số, mốc thời gian và từ khóa."), ("Nghe chọn đáp án", "Dựa vào bằng chứng nghe được, tránh đoán theo từ đơn."), ("Nghe và tóm tắt", "Tóm tắt nội dung bằng 3–5 câu."), ("Nghe và suy luận", "Kết hợp ngữ cảnh, ngữ điệu và thông tin hàm ẩn."), ("Nghe tốc độ tự nhiên", "Tăng dần tốc độ và độ dài đoạn nghe."), ("Phân biệt người nói", "Nhận diện lượt lời, mục đích và thái độ của từng người."), ("Nghe hướng dẫn", "Thực hiện đúng chuỗi chỉ dẫn nhiều bước."), ("Nghe tin tức", "Tách sự kiện, con số, nguồn tin và bình luận."), ("Đánh giá độ tin cậy", "Phân biệt dữ kiện, suy đoán và ý kiến người nói.")]),
"speaking": ("Nói", [
("Chào hỏi và đáp lời", "Dùng lời chào phù hợp quan hệ và thời điểm."), ("Giới thiệu bản thân", "Nói tên, quê quán, nghề nghiệp và mục tiêu."), ("Nói về gia đình", "Miêu tả thành viên và mối quan hệ."), ("Nói về thói quen", "Mô tả ngày thường và tần suất."), ("Hỏi và trả lời thông tin", "Đặt câu hỏi rõ, trả lời trực tiếp."), ("Phát âm câu ngắn", "Nói rõ âm cuối, trọng âm và nhịp."), ("Mô tả người và vật", "Dùng tính từ, vị trí và chi tiết cụ thể."), ("Gọi món và mua sắm", "Yêu cầu, xác nhận, hỏi giá và thanh toán."), ("Hỏi đường", "Hỏi lại, xác nhận hướng và cảm ơn."), ("Đặt lịch hẹn", "Đề xuất thời gian, xác nhận và đổi lịch."), ("Kể chuyện quá khứ", "Kể theo trình tự và dùng mốc thời gian."), ("Nói về kế hoạch", "Diễn đạt dự định, dự đoán và điều kiện."), ("Đưa ra ý kiến", "Nêu quan điểm và lý do."), ("Đồng ý và phản đối", "Phản hồi lịch sự và giải thích khác biệt."), ("Đưa lời khuyên", "Dùng should, could, might và điều kiện."), ("Giải quyết vấn đề", "Mô tả vấn đề, đề xuất và xác nhận giải pháp."), ("Điện thoại", "Mở đầu, xác minh, chuyển lời và kết thúc cuộc gọi."), ("Phỏng vấn", "Trả lời bằng ví dụ cụ thể theo cấu trúc STAR."), ("Thuyết trình", "Mở bài, chuyển ý, dẫn chứng và kết luận."), ("Thảo luận nhóm", "Mời ý kiến, ngắt lời lịch sự và tóm tắt."), ("Đàm phán", "Nêu lợi ích, nhượng bộ và thống nhất điều khoản."), ("Kể chuyện có điểm nhấn", "Tạo bối cảnh, diễn biến, kết quả và bài học."), ("So sánh và đánh giá", "So sánh lựa chọn theo tiêu chí."), ("Diễn giải lại", "Paraphrase khi thiếu từ hoặc cần làm rõ."), ("Phản hồi bất ngờ", "Tổ chức ý nhanh và trả lời đúng trọng tâm."), ("Ngôn ngữ ngoại giao", "Bất đồng mà không công kích cá nhân."), ("Điều phối cuộc họp", "Giữ chủ đề, phân bổ lượt nói và chốt quyết định."), ("Tranh luận", "Đưa luận điểm, bằng chứng và phản biện."), ("Nói theo thời gian", "Trình bày 30 giây, 1 phút và 3 phút."), ("Tự đánh giá", "Ghi âm và đánh giá độ rõ, trôi chảy, chính xác, tương tác.")]),
"reading": ("Đọc", [
("Âm – chữ – từ", "Nhận diện cách viết và từ quen thuộc."), ("Cụm từ và câu", "Đọc cụm từ, câu đơn và dấu câu."), ("Biển báo", "Hiểu chỉ dẫn, cảnh báo và quy định."), ("Thực đơn và bảng giá", "Tìm món, giá, thành phần và lựa chọn."), ("Lịch trình", "Đọc giờ, ngày, tuyến và thay đổi."), ("Tin nhắn", "Xác định người gửi, mục đích và hành động."), ("Email cá nhân", "Nhận diện lời chào, nội dung và lời kết."), ("Email công việc", "Tách yêu cầu, thời hạn và trách nhiệm."), ("Biểu mẫu", "Điền và hiểu trường thông tin."), ("Thông báo", "Tìm đối tượng, thời gian và điều kiện."), ("Hướng dẫn", "Theo dõi trình tự và cảnh báo."), ("Mô tả sản phẩm", "Tìm đặc tính, lợi ích và giới hạn."), ("Đánh giá và nhận xét", "Phân biệt trải nghiệm cá nhân và bằng chứng."), ("Bài báo ngắn", "Xác định ai, việc gì, ở đâu, khi nào, vì sao."), ("Skimming", "Đọc lướt để nắm chủ đề và cấu trúc."), ("Scanning", "Tìm nhanh tên, số, ngày và từ khóa."), ("Đọc chi tiết", "Đối chiếu câu hỏi với bằng chứng trong văn bản."), ("Đoán nghĩa theo ngữ cảnh", "Dùng từ xung quanh, tiền tố và hậu tố."), ("Tham chiếu", "Xác định đại từ thay thế cho đối tượng nào."), ("Liên kết đoạn", "Theo dõi từ nối và mạch lập luận."), ("Suy luận", "Rút ra kết luận hợp lý từ chi tiết."), ("Quan điểm tác giả", "Nhận diện giọng điệu, mục đích và thiên kiến."), ("Bài luận", "Phân tích luận đề, luận cứ và phản biện."), ("Báo cáo", "Tìm kết quả, số liệu và khuyến nghị."), ("Văn bản học thuật", "Theo dõi định nghĩa, phương pháp và kết luận."), ("Đọc biểu đồ", "Kết hợp tiêu đề, đơn vị và xu hướng."), ("Đọc đa nguồn", "So sánh cách đưa tin và độ tin cậy."), ("Đọc phê bình", "Đánh giá bằng chứng và giả định."), ("Tóm tắt", "Chọn ý chính và diễn đạt lại ngắn gọn."), ("Đọc độc lập", "Tạo thói quen đọc và ghi chú từ vựng.")]),
"writing": ("Viết", [
("Viết hoa và dấu câu", "Viết hoa đầu câu/tên riêng; dấu chấm, phẩy, hỏi."), ("Chính tả", "Đánh vần, quy tắc thêm -s/-ed/-ing."), ("Từ và cụm từ", "Chọn từ đúng nghĩa và kết hợp tự nhiên."), ("Câu đơn", "Viết câu đủ chủ ngữ và động từ."), ("Câu phủ định và câu hỏi", "Dùng trợ động từ và trật tự từ."), ("Nối câu", "Dùng and, but, because, so, although."), ("Mô tả bản thân", "Viết đoạn giới thiệu 5–8 câu."), ("Mô tả người và nơi", "Sắp xếp chi tiết theo trình tự."), ("Đoạn văn", "Viết câu chủ đề, hỗ trợ và câu kết."), ("Tin nhắn", "Viết lời nhắn ngắn đúng mục đích."), ("Lời mời và hồi đáp", "Mời, nhận lời hoặc từ chối lịch sự."), ("Email cá nhân", "Dùng lời chào, nội dung và lời kết phù hợp."), ("Email công việc", "Viết yêu cầu, xác nhận và nhắc việc."), ("Email khiếu nại", "Nêu sự việc, tác động và mong muốn xử lý."), ("Hướng dẫn", "Viết quy trình theo bước rõ ràng."), ("Kể chuyện", "Dùng trình tự thời gian và quá khứ."), ("Tường thuật sự kiện", "Chọn thông tin chính xác, không thêm suy đoán."), ("Tóm tắt", "Giữ ý chính và viết lại bằng lời của mình."), ("So sánh", "Dùng tiêu chí nhất quán và kết luận."), ("Nêu quan điểm", "Nêu ý kiến, lý do, ví dụ và kết luận."), ("Báo cáo", "Trình bày bối cảnh, kết quả và đề xuất."), ("CV và thư ứng tuyển", "Nêu thành tựu cụ thể và phù hợp vị trí."), ("Biên bản họp", "Ghi quyết định, người phụ trách và thời hạn."), ("Đề xuất", "Mô tả vấn đề, phương án, chi phí và lợi ích."), ("Bài luận", "Tổ chức mở bài, thân bài và kết luận."), ("Lập luận phản biện", "Đưa luận điểm, dẫn chứng và giới hạn."), ("Văn phong", "Điều chỉnh trang trọng, trung tính và thân mật."), ("Mạch lạc", "Dùng tham chiếu, từ nối và cấu trúc song song."), ("Biên tập", "Sửa ngữ pháp, từ vựng, logic và dấu câu."), ("Tự đánh giá", "Dùng checklist và viết lại sau phản hồi.")])
}

SCENARIOS = ["Giới thiệu bản thân", "Gặp gỡ bạn bè", "Gia đình và người thân", "Thói quen hằng ngày", "Gọi điện và nhắn tin", "Quán cà phê", "Nhà hàng và gọi món", "Đi chợ và siêu thị", "Mua quần áo", "Đổi trả hàng", "Hỏi đường", "Xe buýt và phương tiện công cộng", "Taxi và gọi xe", "Sân bay và nhà ga", "Đặt phòng khách sạn", "Du lịch và tham quan", "Khám bệnh", "Nhà thuốc", "Trường học và lớp học", "Phỏng vấn xin việc", "Ngày đầu đi làm", "Công ty và nhà máy", "Họp nhóm", "Xin nghỉ và đổi ca", "Ngân hàng và thanh toán", "Bưu điện và giao hàng", "Thuê nhà và hàng xóm", "Sự kiện và lời mời", "Thể thao và giải trí", "Thời tiết và kế hoạch", "Sự cố và yêu cầu trợ giúp", "Khiếu nại dịch vụ", "Chăm sóc khách hàng", "Thuyết trình", "Đàm phán", "Tranh luận", "Giao tiếp đa văn hóa", "Lập kế hoạch dự án", "Phản hồi và giải quyết xung đột", "Giao tiếp trực tuyến"]


def _cards(items, kind):
    out=[]
    for i, item in enumerate(items, 1):
        if kind == 'vocab': title, desc = item
        elif kind == 'grammar': title, desc, ex = item
        elif kind == 'pron': title, desc, ex = item
        else: title, desc = item
        extra = f'<p class="curriculum-example"><b>Ví dụ / luyện tập:</b> {escape(ex)}</p>' if kind in ('grammar','pron') else ''
        out.append(f'<article class="curriculum-card"><span class="curriculum-no">{i:02d}</span><div><h4>{escape(title)}</h4><p>{escape(desc)}</p>{extra}</div></article>')
    return ''.join(out)


def render_curriculum():
    blocks=[]
    blocks.append(f'<details class="curriculum-group" open><summary>📚 40 nhóm từ vựng theo chủ đề</summary><p class="curriculum-intro">Danh mục chủ đề để mở rộng ngân hàng từ. Mỗi mục từ hoàn chỉnh cần có nghĩa, IPA đã đối chiếu, ví dụ tự nhiên, bản dịch, kết hợp từ và bài ôn.</p><div class="curriculum-grid">{_cards(VOCAB,"vocab")}</div></details>')
    blocks.append(f'<details class="curriculum-group"><summary>📐 24 đơn vị ngữ pháp</summary><p class="curriculum-intro">Đi từ cấu trúc câu cơ bản đến cấu trúc nâng cao; mỗi bài nên có giải thích, ví dụ đối chiếu, lỗi thường gặp và bài tập có đáp án.</p><div class="curriculum-grid">{_cards(GRAMMAR,"grammar")}</div></details>')
    blocks.append(f'<details class="curriculum-group"><summary>🔊 22 đơn vị phát âm và IPA</summary><p class="curriculum-intro">Ưu tiên độ dễ hiểu, âm cuối, trọng âm và nhịp điệu. IPA hiện có trong ngân hàng từ là dữ liệu tham khảo tự động, cần biên tập/đối chiếu từ điển trước khi xem là chuẩn.</p><div class="curriculum-grid">{_cards(PRON,"pron")}</div></details>')
    for key,(label,units) in SKILLS.items():
        blocks.append(f'<details class="curriculum-group"><summary>{label}: 30 đơn vị học tập</summary><p class="curriculum-intro">Mỗi đơn vị cần phát triển thành bài học có mục tiêu, học liệu đầu vào, hoạt động thực hành, tiêu chí hoàn thành và phần tự đánh giá.</p><div class="curriculum-grid">{_cards(units,"skill")}</div></details>')
    blocks.append(f'<details class="curriculum-group"><summary>🗣️ 40 tình huống giao tiếp thực tế</summary><p class="curriculum-intro">Dùng làm chủ đề cho hội thoại nhiều lượt, đóng vai, thay thông tin cá nhân và phản xạ không nhìn mẫu.</p><div class="curriculum-grid">{_cards([(x,"Mục tiêu: hiểu tình huống, mở đầu phù hợp, trao đổi thông tin, xử lý phát sinh và kết thúc tự nhiên.") for x in SCENARIOS],"skill")}</div></details>')
    return '<section class="section curriculum-section" id="curriculum"><div class="section-heading"><div><span class="eyebrow">BẢN ĐỒ KIẾN THỨC</span><h2>Danh mục kiến thức cần học từ A1 đến C2</h2><p>Danh mục kiểm kê chi tiết để người học và giáo viên theo dõi phạm vi chương trình. Đây là bản đồ chương trình; không đồng nghĩa mọi mục đã có bài giảng và bài chấm tự động hoàn chỉnh.</p></div></div>'+''.join(blocks)+'</section>'
