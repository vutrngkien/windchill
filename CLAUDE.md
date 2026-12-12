# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Đây là gì

Không phải dự án phần mềm. Đây là kho học tập cá nhân (tiếng Việt) cho learning path PTC "Install, Maintain, and Administer a Windchill Environment" (ID 489, 5 khóa: 126, 207, 142, 199, 208). Người dùng nói tiếng Việt, hãy trả lời bằng tiếng Việt. Không có build/lint/test cho dự án; chỉ có pipeline Python trong `tools/`.

## Cấu trúc

- `windchill-admin-vi.html` + `images/<courseId>/`: bản đọc song ngữ VI/EN (có theo dõi tiến độ trong localStorage). Ảnh là file ngoài, phải để `images/` cạnh file HTML.
- `notes/`: ghi chú tiếng Việt theo khóa (`1-…` đến `5-…`) và `00-tong-quan.md` (bản đồ liên khóa). `notes/source/*.txt` là văn bản gốc tiếng Anh dùng để trích dẫn số bài `[n]`.
- `tools/`: pipeline tái sử dụng cho cert khác. `GUIDE-lay-tai-lieu.md` là hướng dẫn từng bước cho agent: đọc nó trước khi lấy tài liệu cert mới.

## Trả lời câu hỏi về Windchill

Trả lời từ `notes/` (bắt đầu ở `00-tong-quan.md`), nêu rõ khóa và bài `[n]`. Với số liệu, lệnh, tên property, đối chiếu lại `notes/source/*.txt` trước khi khẳng định vì ghi chú do agent viết. Nguồn có điểm không nhất quán (ví dụ `wt.fv.useVaultsForAllContent` mặc định true ở khóa 3 bài [14] nhưng false ở [22]); nói rõ khi gặp.

## Pipeline `tools/` (kiến trúc)

Luồng: `fetch_course.py` → `extract.py` → `prep.py` → dịch bằng agent song song (`translate_prompt.txt`) → `build.py` (+ `template.html`); `export_source.py` xuất văn bản gốc cho ghi chú. Các script đọc biến môi trường `WORK` (thư mục tạm), `OUT`, `TOOLS`, `SLUG`; chạy bằng `python3 -I`.

Điểm cần đọc nhiều file mới hiểu:
- Khóa là gói SCORM 2004 tĩnh, công khai tại `scorm-player-prod.ptcu.com/scorm/<contentUid>/…`; metadata qua `tc-gateway.ptcu.com/lrn/api/v1/public/…`. Không cần token.
- `extract.py` cắt HTML bài học thành khối lá; `prep.py` nén thẻ có thuộc tính thành placeholder `<span#3>` (`tagmap.json`) và chia lô ~38K ký tự; bản dịch phải giữ nguyên bộ placeholder, `build.py` tiêm lại. Lệch placeholder là lỗi.
- `template.html` dùng `__TITLE__` và `__KEY__` (khóa localStorage).
- `build.py` mặc định xuất `course-vi.html`; file thật ở đây tên `windchill-admin-vi.html` (đổi tên khi dựng lại).

## Ràng buộc bắt buộc

- Nội dung PTC có bản quyền: chỉ dùng cá nhân, không deploy công khai (nếu deploy thì phải bảo vệ truy cập).
- Không sửa nội dung gốc; luôn giữ bản EN nguyên văn cạnh bản dịch.
- Không đọc token/cookie từ trình duyệt; chỉ dùng token người dùng tự dán, lưu ở scratchpad và xóa sau khi dùng.
- Không ghi danh, hoàn thành khóa, nộp quiz; không giải mã `answerKey` của quiz (quiz trong HTML không có đáp án).
 