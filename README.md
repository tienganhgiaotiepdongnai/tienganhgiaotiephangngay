# Tiếng Anh Giao Tiếp Hàng Ngày

Website học tiếng Anh miễn phí, chạy tĩnh (static site), không cần backend, cơ sở dữ liệu, API key hoặc gói dịch vụ trả phí.

## Nội dung học

- 3 cấp độ: Sơ cấp (A1–A2), Trung cấp (B1–B2), Cao cấp (C1–C2).
- Mỗi cấp có 500 bản ghi từ vựng/cụm từ với IPA, nghĩa tiếng Việt, ví dụ song ngữ và nút phát âm. Lưu ý: báo cáo kiểm định đi kèm cho biết số từ gốc khác nhau; một phần bản ghi hiện là biến thể theo ngữ cảnh của cùng từ.
- Mỗi cấp có 500 hội thoại 6 lượt lời, theo tình huống và có chức năng nghe cả đoạn.
- 4 kỹ năng riêng: Listening, Speaking, Reading, Writing; mục tiêu và hoạt động luyện tập phân theo cấp độ.
- Tìm kiếm, lọc chủ đề, phân trang, đánh dấu từ đã học, yêu thích và bài kiểm tra 10 câu.
- Tiến độ và danh sách yêu thích lưu trên trình duyệt bằng localStorage (trên thiết bị/trình duyệt đang dùng).

## Chạy thử

Mở `index.html` bằng trình duyệt hiện đại. Để tránh giới hạn `file://` ở một số trình duyệt, có thể chạy máy chủ tĩnh:

```bash
python -m http.server 8000
```

Sau đó mở `http://localhost:8000`.

## Đưa lên GitHub Pages

1. Giải nén toàn bộ ZIP và đẩy tất cả tệp/thư mục lên nhánh `main`.
2. Vào **Settings → Pages**.
3. Chọn **Deploy from a branch**, nhánh `main`, thư mục `/ (root)`, rồi lưu.
4. Đợi GitHub Pages hoàn tất triển khai và mở URL được cấp.

Các liên kết nội bộ dùng đường dẫn tương đối và trang HTML có đuôi `.html`, để hoạt động cả khi website được đặt trong đường dẫn dự án GitHub Pages. Cloudflare Pages cũng có thể triển khai trực tiếp từ cùng thư mục gốc.

## Build và kiểm thử

```bash
python build.py
python validate_learning_data.py
node --check app.js
```

`build.py` tạo/cập nhật các trang SEO và giữ trang học tương tác làm `index.html`. Workflow GitHub Actions chạy build tự động khi có thay đổi trên `main`.

## Phát âm

Nút loa dùng Web Speech API (`speechSynthesis`) của trình duyệt với giọng tiếng Anh mặc định có sẵn trên thiết bị. Giọng và chất lượng có thể khác nhau tùy hệ điều hành/trình duyệt; đây không phải bản ghi âm người bản ngữ. Cần kết nối internet để tải font Google Fonts; chức năng học cốt lõi không phụ thuộc font ngoài.

## Nguồn tham khảo phương pháp

- British Council LearnEnglish: https://learnenglish.britishcouncil.org/free-resources
- British Council – Listening: https://learnenglish.britishcouncil.org/free-resources/listening
- British Council – Speaking: https://learnenglish.britishcouncil.org/free-resources/speaking
- British Council – Reading: https://learnenglish.britishcouncil.org/free-resources/reading
- BBC Learning English: https://www.bbclearningenglish.org/
- VOA Learning English: https://learningenglish.voanews.com/
- Cambridge Dictionary Pronunciation: https://dictionary.cambridge.org/pronunciation/

Bài học, ví dụ và hội thoại trong website được biên soạn/tạo mới theo chủ đề và mục tiêu học; các nguồn trên dùng để tham khảo phương pháp và phân cấp, không sao chép nguyên nội dung của họ.


## Games & interactive practice (updated)

Each CEFR band (A1–A2, B1–B2, C1–C2) exposes six activity modes, each drawing from all 500 vocabulary rows: flashcards, listen-and-choose, word guessing, missing-letter completion, sentence gap-fill, and multiple-choice review. This is 3,000 activity records per band (9,000 across the three bands), generated locally in the browser. Important: 500 rows are not 500 distinct headwords; some rows are mechanically generated context variants of the same base word. See QUALITY-AUDIT.json for the exact counts. Listening uses the browser's Speech Synthesis voice and therefore depends on the voices available on the learner's device.

### Quality and standards

The activity design is informed by the Council of Europe's CEFR action-oriented approach and its reception, production and interaction activities, and by activity formats published by British Council LearnEnglish and Cambridge English. The A1–A2 / B1–B2 / C1–C2 grouping is a curriculum reference only; this site is not an accredited CEFR assessment.

Automated validation checks the exact count of vocabulary and dialogues per level, required fields, IPA delimiters, dialogue structure, local links and selected known text defects. It does not prove that every IPA transcription, translation, example sentence or dialogue is linguistically perfect. The original bank contains context-label variants rather than 500 distinct headwords, templated examples and repeated dialogue constructions. These should receive a native-speaker/editorial pass and a vocabulary-bank expansion before being advertised as fully quality-assured international-standard material.

Reference frameworks and activity inspiration:
- Council of Europe CEFR: https://www.coe.int/en/web/portfolio/the-common-european-framework-of-reference-for-languages-learning-teaching-assessment-cefr-
- CEFR Companion Volume: https://www.coe.int/en/web/education/newsroom/-/asset_publisher/fkf5o6A9gZZK/content/id/63912058
- British Council vocabulary games: https://learnenglish.britishcouncil.org/free-resources/vocabulary/games
- Cambridge English learner activities: https://www.cambridgeenglish.org/learning-english/activities-for-learners
