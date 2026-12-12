# Tổng quan liên khóa – Install, Maintain, and Administer a Windchill Environment

Learning path gồm 5 khóa. Ghi chú chi tiết từng khóa nằm cùng thư mục này; nguồn tiếng Anh gốc ở `source/`. Mọi ý trong file này lấy từ các ghi chú đó (mã `[n]` là số bài trong khóa tương ứng).

| Khóa | File ghi chú | Nguồn gốc | Nội dung cốt lõi |
|---|---|---|---|
| 1. Install, Deploy, and Configure | `1-install-deploy-configure.md` | `source/1-...txt` | Kiến trúc, sizing, cách triển khai, cài đặt bằng PSI, license, start/stop services |
| 2. Monitor and Manage Properties | `2-monitor-manage-properties.md` | `source/2-...txt` | xconfmanager/site.xconf, JMX/JConsole, log4j và log, cảnh báo DB, thiết lập client |
| 3. Configure File Vaults and Replication | `3-file-vaults-replication.md` | `source/3-...txt` | Vault (cache/main/replica), vaulting rule, revaulting, content replication |
| 4. Understand Maintenance Activities | `4-maintenance-activities.md` | `source/4-...txt` | Việc giám sát/bảo trì hằng ngày, tuần, tháng |
| 5. Create Backups and Tuning | `5-backups-tuning.md` | `source/5-...txt` | Tuning (heap, GC, query limit, WCA), backup/recovery DB, vault, LDAP |

## Bản đồ vòng đời hệ thống
1. **Hiểu và lập kế hoạch** (khóa 1): kiến trúc 3 tầng (Client → Application: web server + application server = Server Manager + Method Server → Database: DB + LDAP), sizing theo weighted active users, chọn kiểu triển khai (monolithic, multi-tier, cluster; on-premise, cloud bên thứ ba, Windchill+).
2. **Cài đặt và cấp phép** (khóa 1): PTC Solution Installer (PSI), file license (Named/ADU; Perpetual/Subscription), start/stop dịch vụ đúng thứ tự.
3. **Cấu hình** (khóa 2): đổi property qua `xconfmanager` hoặc JMX (ghi vào `site.xconf`), bật log có chủ đích, thiết lập client.
4. **Lưu trữ nội dung** (khóa 3): vault và replication cho file nội dung.
5. **Vận hành** (khóa 4): checklist giám sát hằng ngày/tuần/tháng.
6. **Bảo vệ và tối ưu** (khóa 5): backup/recovery đồng bộ mọi primary data store, tuning hiệu năng.

## Chủ đề xuyên suốt (chỗ các khóa nối nhau)
- **Thứ tự khởi động/tắt**: tắt Windchill trước, rồi mới database; khởi động database/LDAP trước rồi `windchill start` (khóa 1 [69], [73], [74]). Cold backup cũng tắt Windchill trước (khóa 5 [36]).
- **Properties và WCA**: khóa 2 giới thiệu `xconfmanager`/`site.xconf` và thứ tự ưu tiên với WCA; khóa 5 dùng lại WCA khi tuning (WCA ghi đè xconfmanager, không đụng tham số database-specific).
- **Vault xuyên 3 khóa**: cấu hình ở khóa 3; theo dõi dung lượng, BLOB chưa vault và file không còn tham chiếu ở khóa 4 [28], [41]–[44]; backup/recovery vault ở khóa 5.
- **Giám sát hiệu năng**: JMX/JConsole và Windchill Performance Advisor (khóa 2, khóa 4 [19]–[22]); tuning bằng heap, GC, query limit (khóa 5).
- **Primary vs secondary data**: primary (Database, LDAP, File Vaults...) phải backup đồng bộ; secondary (Search Engine Indexes, ESI/TIBCO, Replica Vaults) thì khác (khóa 5 [34], [52]).
- **License**: khóa 1 [48]–[59]; theo dõi sử dụng license trong bảo trì hằng tháng ở khóa 4 [65].

## Cách dùng bộ ghi chú này để trả lời câu hỏi
1. Tra ghi chú khóa liên quan, đặc biệt mục "Những điểm dễ nhầm" ở cuối mỗi file.
2. Khi cần chắc chắn từng chữ, số, lệnh: mở `source/` và tìm theo mã bài `[n]`.
3. Luôn nêu nguồn (khóa và số bài). Nếu nguồn không nói, nói rõ là khóa học không đề cập, không tự suy diễn.

## Giới hạn đã biết của nguồn
- Quiz không có đáp án chính thức; các "đáp án suy từ nội dung bài" trong ghi chú chỉ là suy luận.
- Video không có nội dung chữ; hình ảnh (sơ đồ, ảnh chụp giao diện) không nằm trong văn bản ghi chú.
- Nguồn tự mâu thuẫn ở vài chỗ, ví dụ mặc định của `wt.fv.useVaultsForAllContent` (khóa 3: [14] ghi true, [22] ghi false); đường dẫn và chính tả không nhất quán trong khóa 5. Các chỗ này đã được đánh dấu trong ghi chú.
- Khóa 1 và khóa 3 nêu rõ không áp dụng cho Windchill+.
 