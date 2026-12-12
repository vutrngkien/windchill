# Hướng dẫn: lấy tài liệu một khóa/cert trên PTC Learning Connector, dịch và làm ghi chú

Dành cho agent (và người dùng). Agent đọc hết file này rồi làm theo từng bước. Quy trình này đã chạy thành công cho learning path "Install, Maintain, and Administer a Windchill Environment" (ID 489, 5 khóa). Các script nằm trong `tools/`.

## 0. Quy tắc an toàn (bắt buộc)
- **Chỉ dùng cho việc học cá nhân của người dùng.** Nội dung là tài liệu có bản quyền của PTC. Không đăng công khai, không deploy công khai, không chia sẻ cho người khác. Nếu người dùng muốn deploy (ví dụ lên Vercel) thì phải bật bảo vệ truy cập và nhắc họ về bản quyền.
- **Đăng nhập và thông tin xác thực là việc của người dùng.** Không nhập mật khẩu, không đọc token/cookie từ hồ sơ trình duyệt hay kho lưu trữ của trình duyệt. Chỉ dùng token khi chính người dùng dán vào chat và yêu cầu dùng. Lưu token tạm trong thư mục scratchpad (quyền 600), không in lại ra, và **xóa khi xong**.
- **Không thay đổi tài khoản của người dùng** nếu chưa được hỏi: không tự ghi danh (enroll), không đánh dấu hoàn thành, không nộp quiz, không thi. Cần ghi danh thì nhờ người dùng tự bấm.
- **Không giải mã đáp án quiz.** Gói khóa học chứa `answerKey` bị mã hóa, chỉ hệ thống PTC hiện đáp án sau khi nộp bài. Bộ công cụ chỉ lấy câu hỏi và lựa chọn. Đáp án trong ghi chú chỉ được ghi là "suy từ nội dung bài".
- **Không sửa nội dung gốc.** Bản dịch phải trung thực, không thêm, không bớt. Luôn giữ bản tiếng Anh nguyên văn cạnh bản dịch.
- Mọi tải về chỉ lấy từ các địa chỉ công khai bên dưới. Báo người dùng trước khi tải lượng lớn nếu có nghi ngờ về dung lượng.

## 1. Chuẩn bị
Cần: `python3`, `curl`, `node` (chỉ để kiểm tra cú pháp). Đặt biến môi trường (thư mục làm việc tạm nên nằm trong scratchpad của phiên):
```bash
export WORK=<thư mục làm việc tạm>      # chứa course/, build/, learning_path.json
export OUT=<thư mục dự án đầu ra>        # nơi đặt file HTML, images/ và notes/
export TOOLS=<đường dẫn tới thư mục tools/>
export SLUG=<tên ngắn không dấu của cert, ví dụ windchill-admin>   # khóa lưu tiến độ trong localStorage
mkdir -p $WORK/build
```
Nhớ chạy script Python bằng `python3 -I`, và chạy từ một thư mục không chứa file tải về.

## 2. Tìm ID của learning path
Trang có dạng `https://learningconnector.ptc.com/learningpath/<ID>/<slug>`. Số `<ID>` chính là learning path ID. (Khóa lẻ có dạng `/course/<slug>`; xem mục 9.)

## 3. Lấy dữ liệu khóa học (công khai, không cần đăng nhập)
Trang là Angular SPA nên fetch HTML không có nội dung. Dùng API công khai đã dò được:
- Learning path: `https://tc-gateway.ptcu.com/lrn/api/v1/public/learning-path/<ID>` (có danh sách `learningItems`, mục tiêu, prerequisites, chứng chỉ liên quan).
- Course: `.../public/course/<courseId>` và `.../public/eLearning/<courseId>`. Trong `eLearning` có `contentLinks` với `contentUid` của từng ngôn ngữ (loại `SCORM`).
- File tĩnh của SCORM: `https://scorm-player-prod.ptcu.com/scorm/<contentUid>/<đường dẫn file>`. `imsmanifest.xml` liệt kê toàn bộ file. Các file này truy cập được không cần token (đã kiểm tra với path 489).

Chạy script (mặc định lấy ngôn ngữ ENGLISH):
```bash
python3 -I $TOOLS/fetch_course.py <ID> [ENGLISH]
```
Script ghi `$WORK/learning_path.json` và tải từng khóa vào `$WORK/course/<courseId>/`. Cuối mỗi dòng phải là `ok`. Nếu dòng nào báo `NO SCORM link` thì xem mục 8.

## 4. Tách văn bản
```bash
python3 -I $TOOLS/extract.py     # -> $WORK/build/extracted.json
python3 -I $TOOLS/prep.py        # -> $WORK/build/tr_in/cNN.json (các lô dịch), tagmap.json
python3 -I $TOOLS/export_source.py   # -> $OUT/notes/source/<n>-<slug>.txt (văn bản thuần tiếng Anh)
```
Cấu trúc gói khóa (kiểu "LEAi SCORM"): `app/init-course.js` chứa `window.courseInfo` với danh sách section (`module`, `lesson`, `quiz`), mỗi lesson là một mảnh HTML trong `app/course/*.html`, ảnh ở `app/course/images/`. Quiz nằm trong `courseInfo.sections[].quiz.questions`. Video là iframe Brightcove (không tải được). `extract.py` báo `uncovered files 0` là đúng; nếu khác 0 thì có văn bản nằm ngoài khối block, cần xem lại `BLOCK` trong `extract.py`.

Nếu gói không phải kiểu này (không có `app/init-course.js`): xem mục 8.

## 5. Dịch sang tiếng Việt bằng agent song song
`prep.py` chia văn bản thành các lô ~38.000 ký tự (`tr_in/c00.json`, `c01.json`...). Thẻ HTML có thuộc tính được nén thành `<span#3>` để giảm token và phải được giữ nguyên.
1. Sao `translate_prompt.txt` vào `$WORK/build/PROMPT.txt` và thay `{DOMAIN}` bằng chủ đề cert (ví dụ "quản trị hệ thống PTC Windchill"), đồng thời thay `$WORK` bằng đường dẫn thật.
2. Với mỗi lô, tạo một agent chạy nền, prompt: "Đọc `<WORK>/build/PROMPT.txt` và làm đúng hướng dẫn, với `{N}` = cNN." Chạy tất cả song song, mỗi agent ghi `tr_out/cNN.json`.
3. Khi đủ file, kiểm tra: mỗi `id` có bản dịch, và tập thẻ `<xxx#n>` giống hệt giữa `tr_in` và `tr_out`. Có thể dùng đoạn kiểm tra trong `build.py` (nó báo `missing segs`). Lô nào lỗi thì giao lại agent đó.
4. Kỳ vọng thực tế: 5 khóa (~380.000 ký tự) mất khoảng 11 lô và vài phút. Lưu ý dấu `&rsquo;` thừa sau bản dịch được `build.py` tự gỡ.

## 6. Dựng file HTML
```bash
python3 -I $TOOLS/build.py
```
Kết quả: `$OUT/course-vi.html` cùng `$OUT/images/<courseId>/...`. Đổi tên file cho dễ nhớ nếu cần (ví dụ `windchill-admin-vi.html`). Tính năng: mục lục theo khóa, chuyển Tiếng Việt / English, quiz không kèm đáp án, theo dõi tiến độ (lưu localStorage theo `SLUG`, nút tiếp tục, xuất/nhập tiến độ). Kiểm tra cú pháp script:
```bash
python3 -I -c "import re,sys;h=open(sys.argv[1],encoding='utf8').read();print(re.search(r'<script>(.*)</script>',h,re.S).group(1))" $OUT/course-vi.html > /tmp/chk.js && node --check /tmp/chk.js
```
(Dùng thư mục scratchpad thay cho `/tmp` nếu phiên yêu cầu.) Nên mở file trong trình duyệt để xem thử.

## 7. Ghi chú học tập để agent trả lời câu hỏi sau này
1. Giao mỗi khóa một agent. Prompt mẫu (điền tên file và đường dẫn):
   > Đọc TOÀN BỘ file nguồn `<OUT>/notes/source/<n>-<slug>.txt` rồi viết ghi chú bằng tiếng Việt vào `<OUT>/notes/<n>-<slug>.md`: theo từng bài kèm mã `[n]` và tiêu đề gốc; ý chính, định nghĩa, quy trình từng bước, lý do "tại sao"; giữ nguyên văn tiếng Anh cho lệnh, đường dẫn, tên property, tên nút, tên sản phẩm; giữ chính xác mọi con số; không bịa; quiz ghi câu hỏi + lựa chọn và "đáp án suy từ nội dung bài" hoặc "chưa chắc"; cuối file có Bảng thuật ngữ Anh–Việt, Lệnh/đường dẫn/property quan trọng, Những điểm dễ nhầm.
2. Sau khi đủ file, đọc các mục "Những điểm dễ nhầm" và viết `<OUT>/notes/00-tong-quan.md`: bảng 5 khóa, bản đồ vòng đời, chủ đề xuyên suốt, cách dùng ghi chú, giới hạn của nguồn (quiz không có đáp án, video/hình không có trong văn bản, chỗ nguồn tự mâu thuẫn).
3. Lưu một memory dạng `project` chỉ tới thư mục `notes/` và cách trả lời (tra ghi chú → mở `source/` khi cần đúng từng chữ → nêu khóa và số bài → nói rõ khi khóa không đề cập).

## 8. Khi bị chặn hoặc cấu trúc khác
- **`NO SCORM link` hoặc `contentLinks` rỗng:** khóa có thể không phải eLearning SCORM. Xem trường `deliveryMethod` và `contentLinks[].contentType` trong `.../public/eLearning/<id>`. Các loại khác gặp trong code: `PDF`, `HTML`, `VIDEO`, `WORD`, `ASMT`, `SURVEY`. Với PDF/HTML/Word, tìm URL nội dung trong `contentLinks` và thử tải; đánh giá lại từng loại trước khi xây công cụ mới.
- **Khóa tự học "new experience" (SG) chạy ở `class.ptcu.com/nx/class?course-uid=...`:** nội dung vẫn là SCORM ở trên, nên bước 3 áp dụng được. Các API cần đăng nhập (ví dụ `.../user/class/course/<uid>` trên `tc-gateway.ptcu.com/cls/...`) chỉ cần khi muốn biết trạng thái ghi danh của người dùng, không cần để lấy nội dung.
- **File tĩnh trả 401/403:** chỉ khi đó mới xin người dùng token (người dùng tự lấy và dán vào chat; không đọc từ trình duyệt). Gọi `https://tc-gateway.ptcu.com/...` với header `Authorization: <token>`. Lỗi `ENROLLMENT_NOT_FOUND` nghĩa là tài khoản chưa ghi danh: nhờ người dùng tự ghi danh, đừng ghi danh hộ.
- **Cấu trúc gói khác (không có `init-course.js`):** đọc `imsmanifest.xml` để thấy tài nguyên đầu vào, mở trang vào (`resources/resource@href`) và xem tập JS; viết bộ tách riêng, vẫn theo nguyên tắc ở mục 0.
- **Trang thuộc site khác (không phải PTC Learning Connector):** cách dò chung: tải HTML, nếu là SPA thì tải các file `main-*.js` và chunk, tìm chuỗi đường dẫn API (`/api/`, `apiGatewayBaseUrl`, `learningPathById`), thử gọi các endpoint công khai bằng `curl`. Đừng dùng trình duyệt hay token của người dùng trừ khi họ cho phép rõ ràng.
- **Cert chỉ là kỳ thi:** trang chứng chỉ thường không có nội dung học; học theo các learning path/khóa được liệt kê trong `relatedCertifications` và `prerequisites` của learning path.

## 9. Khóa lẻ (không nằm trong learning path)
Với `https://learningconnector.ptc.com/course/<slug>`: lấy `courseId` từ API tìm kiếm hoặc từ trang (xem `fetchCourse`/`courseById` trong bundle JS), rồi gọi `.../public/eLearning/<courseId>`. Có thể sửa `fetch_course.py` để nhận trực tiếp danh sách `courseId` thay vì learning path ID.

## 10. Dọn dẹp và báo cáo
- Xóa token tạm và file trung gian nếu có thông tin nhạy cảm; không lưu token vào dự án hay bộ nhớ.
- Báo người dùng: đã lấy được gì, quiz không có đáp án, video không tải được, chỗ nào nguồn tự mâu thuẫn, và nhắc không chia sẻ công khai.
 