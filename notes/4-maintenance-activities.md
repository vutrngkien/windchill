​# Windchill: Understand Maintenance Activities (PTC Learning Connector course 199)

Nguồn: `notes/source/4-maintenance-activities.txt` (bản tiếng Anh; hình ảnh bị lược bỏ; video là Brightcove, không có transcript). Mã [n] là số bài trong nguồn (số bị thiếu như [4], [11], [38], [49], [66] không có trong nguồn).

---

# MODULE: Introduction

## [1] Windchill: Understand Maintenance Activities
- Trang bản quyền: Copyright © 2026 PTC Inc.; tài liệu thuộc luật bản quyền, không được sao chép khi chưa có phép của PTC. Last revised: October 2026.

## [2] About this course
- Tổng quan khóa: xác định các hoạt động hằng ngày (daily), hằng tuần (weekly), hằng tháng (monthly) cần thiết cho quản trị Windchill thường xuyên, và các công cụ/phương pháp để thực hiện.
- Đối tượng: Windchill System Administrators cần hướng dẫn về tuning và quy trình backup của Windchill.
- Điều kiện tiên quyết: khóa "Windchill: Overview".
- Năng lực (competencies): System Monitoring Overview; Daily System Monitoring Tasks; Weekly System Monitoring Tasks; Monthly System Monitoring Tasks.
- Translation Notice: bản dịch làm bằng AI, có thể có sai sót nhỏ về thuật ngữ/diễn đạt.
- Mỗi bài tập có video demo ngắn ở cuối; nên làm bài tập trước, rồi dùng video để ôn/làm rõ bước.

## [3] Set up the training environment
Task 1: Khởi chạy VM của khóa và start Windchill.
1. Mở tab VM lab, làm theo các bước để cấp phát (provision) VM; VM mất khoảng 10 phút để tạo.
2. Double-click biểu tượng WindchillClient trên desktop; cửa sổ lệnh Windchill Client mở ra.
3. Chờ khoảng 10 phút; Google Chrome tự mở tới trang đăng nhập riêng của PTC training. Sẵn sàng làm bài tập.
- Thông tin thêm: liên kết Windchill trong thanh bookmark của Chrome dẫn tới landing page để sign in. Windchill Client KHÔNG phải sản phẩm chính thức của PTC, chỉ có trong VM của PTC University; nó là một batch script chờ Windchill sẵn sàng nhận kết nối client rồi mở Chrome. Chrome là client dùng trong lớp; Firefox và Edge cũng có trong VM.
- Muốn đăng nhập nhiều user cùng lúc: dùng trình duyệt khác (Firefox/Edge) hoặc cửa sổ incognito (Chrome) / private (Firefox, Edge).

---

# MODULE 1: System Monitoring Overview

## [5] Objectives
Thảo luận thách thức hệ thống; mô tả giải pháp; khám phá tần suất giám sát.

## [6] System Challenges
- Doanh nghiệp dựa vào phần mềm để quản lý hoạt động và lưu dữ liệu trí tuệ; quản trị viên phải bảo trì hệ thống để đạt hiệu quả tối đa.
- Windchill deployment là hệ thống phức tạp: nhiều thành phần, nhiều kho dữ liệu, phân tán nhiều địa điểm vật lý, mô hình hybrid (on-premise + cloud).
- Cần: giám sát hệ thống thường xuyên, cấu hình đúng, duy trì báo cáo và cảnh báo (reports and alerts), giám sát sức khỏe phần cứng, quản lý license.
- Bỏ qua các việc này dẫn tới: ngừng hệ thống bất ngờ (outage), mất dữ liệu, mất năng suất; ảnh hưởng xấu tới trải nghiệm người dùng; nguyên nhân gốc khó xác định vì có quá nhiều dữ liệu phức tạp.

## [7] Solution: Configure notification settings
- Bước quan trọng của mọi Windchill production deployment: cấu hình thông báo (notification alerts) cho admin trong các thành phần hệ thống. Lý do: admin giám sát thụ động qua email và từ xa qua email client trên thiết bị di động. Thông báo gửi tự động khi các thành phần Windchill chạy và khi bị tắt vì bất kỳ lý do nào.
- Các thành phần JVM của Windchill được lập trình sẵn cả cảnh báo theo lỗi (error-based) lẫn cảnh báo theo ngưỡng hiệu năng (performance-based threshold). Để gửi tới email admin: điền danh sách email `JMX-Administrators`.
- Nếu host Windchill (localhost) không phải mail server, phải cấu hình hostname của SMTP server để JMX notifications gửi được. JMX notifications mặc định dùng giá trị property `wt.mail.mailhost` trong `codebase/wt.properties`. Tra cứu: "Setting Up Your JMX Environment" trong Windchill Help Center hoặc Windchill Specialized Administration Guide.
- Oracle và Microsoft SQL Server có cơ chế thông báo tích hợp mà DBA nên cấu hình:
  - Oracle: cấu hình trong Oracle Enterprise Manager; sign in bằng user cấp "sysdba", định nghĩa SMTP server và email.
  - SQL Server Management Studio (SSMS): có alerts cấu hình được, báo qua email/pager; phải cấu hình Database Mail và Operators.
- Windchill Directory Server không còn đi kèm (bundled) với Windchill; nay cần LDAP server bên thứ ba tuân thủ V3 (V3-compliant).

## [8] Solution: Monitor and Maintenance activities
- Thực hiện giám sát/bảo trì theo lịch định kỳ; dùng nhiều công cụ/phương pháp để theo dõi các tham số chính.
- Cảnh báo tự động (threshold violations) không bao phủ mọi vấn đề; ví dụ thành phần không phản hồi hoặc bị treo (hanging) có thể không sinh lỗi. Vì vậy khuyến nghị có giám sát thủ công/chủ động (proactive) để xử lý sự cố.
- PTC khuyến nghị một guideline thiết yếu gồm nhiều tác vụ/kiểm tra thực hiện định kỳ.
- Lợi ích: bảo trì PLM đều đặn + giám sát chủ động đóng góp vào sức khỏe, hiệu năng, tính sẵn sàng (availability) liên tục; vì bảo trì gồm backup nên bảo đảm toàn vẹn dữ liệu theo thời gian; và giúp xử lý sự cố nhanh hơn khi có lỗi.

## [9] Frequency of Monitoring
- Giám sát/bảo trì xem xét theo daily, weekly, monthly. Tần suất phụ thuộc bản chất tổ chức và môi trường triển khai.

## [10] Exercise 1: Sign in to Windchill on your Virtual Machine
Task 1: Sign in as Windchill Site Administrator.
1. Nhấn nút Sign In.
- Ảnh user có sẵn để tiện đăng nhập, nhưng có thể nhấn Sign In và nhập tay. Username thường là chữ cái đầu của tên + họ (vd. `achen` cho Anna Chen). Mọi user có password `ptc`, trừ:
  - Site administrator: `wcadmin` / `wcadmin`.
  - Organization administrator của tổ chức PTC Outdoors: `orgadmin` / `orgadmin`.
2. Sign in với `wcadmin` / `wcadmin`.

---

# MODULE 2: Daily System Monitoring Tasks

## [12] Objectives
Mô tả checklist daily; thực hiện và xác minh scheduled system backup; giám sát sức khỏe qua KPI; qua dashboards; mô tả Server Status page; vận hành system tools; thảo luận Windchill Performance Advisor; khám phá queue monitoring; giám sát file vaults; review logs.

## [13] Daily Administrative Tasks
Checklist hằng ngày:
- Perform and verify scheduled system backup
- Monitor system health
- Monitor system availability
- Monitor queues
- Monitor file vaults status
- Monitor CPU and memory usage
- Check system logs
- Check database schema statistics
- Monitor network health
- Review PTC Technical Support subscription emails

## [14] Perform and Verify Scheduled System backup
Hướng dẫn (guidelines):
- Thực hiện backup toàn hệ thống đầy đủ, lên lịch và tự động hóa quy trình.
- Xác minh backup: xem kích thước file (review the file size); xác minh dữ liệu backup trên test system.
- Oracle: kiểm tra xoay vòng redo log đúng (proper redo log rotation). SQL: kiểm tra transaction log.
- Đây là hoạt động quản trị hằng ngày QUAN TRỌNG NHẤT. Không hệ thống nào được triển khai/phát hành lên production cho tới khi các quy trình backup và recovery cần thiết đã được thiết lập và kiểm chứng (validated).
- Đích backup chính (primary): database server, tất cả master file vaults, directory server. Đích khác có thể gồm: large replica vaults; text-based search indexes; Windchill Business Reporting database; software configuration files; Windchill codebase.
- Xác minh file đầu ra của backup định kỳ; cách xác minh từ đơn giản (kiểm kích thước file) đến khôi phục dữ liệu backup trên test system. Tham khảo: Windchill Backup and Recovery Planning Technical Brief.
- Oracle ở archive log mode: kiểm tra xoay vòng redo log và chức năng backup; thêm redo log groups nếu cần. Lý do: archive log mode cần giám sát để chắc redo logs archive đúng và không làm chậm hệ thống khi Log Writer (LGWR) phải chờ archiving hoàn tất.
- SQL Server: nếu bỏ bê backup maintenance, lỗi "transaction log is full…" xảy ra và dừng hoạt động database. Admin phải backup logs cùng với database.

## [15] Monitor System Health Using Key Performance Indicators
Các KPI phổ biến: Availability; Response time; Failed transaction rate; Search response time; LDAP query response time; Background queues; Java heap utilization; Garbage collection time; Thread count; CPU Utilization; Free Storage Space; I/O Statistics; Latency; Bandwidth; Connection Status; No. of Connections.

## [16] Monitor System Health Using Dashboards
Các tiện ích giám sát:
- Windchill Server Status page
- Tiện ích trạng thái database: Oracle Enterprise Manager (OEM) hoặc Microsoft SQL Server Management Studio (SSMS)
- Tùy chọn khác: JConsole (giám sát JVM); công cụ bên thứ ba như Nagios; công cụ giám sát phần cứng của IBM, HP, Microsoft, Oracle (trước đây là Sun); Windchill Performance Advisor.

## [17] The Server Status Page
- Cung cấp trạng thái tổng thể các tiến trình server: Server Manager, Method Server data, Windchill Directory Server, File Server. Gồm:
  - Memory in use; Available system memory; Number of current active users
  - Database calls: In JDBC calls; In JDBC connection wait; In JNDI calls; In remote cache calls
  - Servlet requests: Active sessions; Completed requests; Average response time; Maximum concurrency; Average concurrency
  - Other statistics: Time in Garbage Collection; CPU used by process
- Truy cập: Site > Utilities.
- Trường chữ đỏ (red text) = giá trị vượt ngưỡng (threshold). Môi trường cluster: thấy trạng thái tiến trình trên mọi máy trong cluster.
- Nhiều giá trị hiển thị dạng link hoạt động (baseline) và có thể vẽ đồ thị theo thời gian; giá trị được lưu (persisted) trong database, để admin xem giá trị đã thay đổi thế nào trong quá khứ chứ không chỉ giá trị hiện tại.
- Link System Configuration Collector: công cụ thu thập file cấu hình và log, gửi cho Technical Support.
- Link Monitoring Tools: trang chứa nhiều báo cáo hữu ích để phân tích sự cố: Server Status page; Performance Feedback Settings; Log Levels; Log File Viewer; Persisted Log Events; Method Context and Servlet Request Samples; Top SQL Sample Intervals; Java Process Information.

## [18] Exercise 2: Monitor Windchill System Performance
Task 1: Dùng Server Status Page.
1. Đảm bảo đã sign in là `wcadmin/wcadmin`.
2. Vào Site > Utilities; nhấn Server Status.
3. Dữ liệu tổ chức theo loại tiến trình. Xem chi tiết Server Manager (CPU usage, memory usage, available system memory) ở khu vực Main Server Manager.
4. Xem chi tiết Method Server (memory in use, time in garbage collection, CPU usage...) ở khu vực Method Server Data. BackgroundMethodServer (nếu có) cũng hiển thị.
5. Nhiều chỉ số có hai giá trị Recent và Baseline:
   - Recent: dữ liệu của khoảng thời gian gần nhất (từ một lúc trước đến hiện tại).
   - Baseline: dữ liệu so sánh dựa trên thống kê kể từ lần baseline reset cuối từ JMX client, hoặc nếu chưa reset thì kể từ lần khởi động cuối của tiến trình. Dùng để có cái nhìn dài hạn về điều bình thường kể từ start-up.
6. Xem heap memory của Method Server: nhấn Heap; đồ thị Heap Memory Usage cho thấy % bộ nhớ theo thời gian từ khi start-up. Đóng cửa sổ đồ thị.
7. Mở lại Server Status. File Server status gồm số active users ở đầu trang. Nhấn Available cạnh trường File Servers để xem chi tiết (cuộn xuống cuối nơi có file servers; nếu đã thấy file servers rồi thì nhấn không có tác dụng).
8. Troubleshooting: nếu Windchill Server vừa start, file server có thể hiện sai là unavailable một lúc. Chờ một phút rồi nhấn F5. Nguyên nhân: dữ liệu cache lỗi thời, giải thích trong PTC Customer Support Article CS415306. Có thể xử lý bằng clear cache nhưng không đáng, lâu hơn chờ.
9. Nhấn Back to top; nhấn Current Active Users xem số user active theo thời gian từ start-up. Đóng cửa sổ.
- Kết quả: giám sát hiệu năng server, tài nguyên, thống kê; phân tích trạng thái, xu hướng bộ nhớ, tính sẵn sàng file server, hoạt động user.

## [19] JMX Clients
- Java Management Extensions (JMX): công nghệ Java cung cấp công cụ quản lý và giám sát ứng dụng Java như Windchill, đối tượng hệ thống, thiết bị (vd. máy in), mạng hướng dịch vụ. Các tài nguyên này được biểu diễn bằng đối tượng gọi là MBeans. Windchill có bộ MBeans riêng; ngoài ra có MBeans Java chuẩn giám sát các mảng hiệu năng chung.
- Mỗi MBean gồm: Attributes (dữ liệu để đọc/ghi); Operations (thực hiện các hành động); Notifications (thông tin thay đổi trạng thái); MBeanInfo (metadata chi tiết về attributes, operations, notifications).
- JMX cho phép admin giám sát/quản lý các khía cạnh chỉ JVM biết. Ví dụ: điều khiển cách gửi notifications; sửa properties; email và xem log; start/stop server manager; quản lý/giám sát garbage collection, memory usage, CPU usage, threading. Cũng xem thread nào còn sống, bao nhiêu bộ nhớ đang dùng.
- Giám sát Windchill MBeans bằng bất kỳ JMX client nào; các client khác nhau về cách thao tác nhưng cùng chức năng; xem tài liệu để chọn client phù hợp.

## [20] Exercise 3: Monitor Windchill Performance Using Jconsole
Task 1:
1. Nhấn biểu tượng Windchill Shell trên Windows Taskbar.
2. Gõ `windchill wt.util.jmx.SMJconsole` rồi Enter để mở JConsole.
3. Nhấn Insecure connection (cần vì VM kết nối không mã hóa).
4. Cửa sổ JConsole hiển thị chi tiết method server theo các tab:
   - Overview: heap memory usage, threads, classes, CPU usage.
   - Memory: cách bộ nhớ đang dùng.
   - Threads: liệt kê mọi thread trong JVM.
   - Classes: số class đã unload và load.
   - VM Summary: chi tiết tham số Java, dữ liệu hệ điều hành... Từ đây xác minh các tham số đã chỉ định qua tiện ích `xconfmanager` được áp dụng đúng và máy không hết bộ nhớ.
   - MBeans: giao diện để đặt logging options, properties, email options, giám sát JVM.
   - Windchill: thông tin về servlet requests và method contexts của method server.
5. Chọn tab MBeans (cây điều hướng + panel chi tiết attributes/operations/notifications). Mở node `com.ptc` xem MBeans riêng của Windchill. Mở Logging MBean; chọn Attributes xem chi tiết.
6. Đóng JConsole và Windchill Shell.
- Thêm: từ kết nối server manager, MBeans của method server ở node com.ptc > MethodServers > MethodServer.<id>.

## [21] Operate the System Tools
- UNIX: `vmstat` (CPU và bộ nhớ) và `top` (hoặc `topaz` trên IBM; hiển thị CPU) có sẵn phổ biến.
- Windows: Windows Task Manager (nổi bật nhất, thấy tài nguyên từng tiến trình, có thể kill tiến trình xấu); Performance Monitor và Resource Monitor cho admin/user có kinh nghiệm; nhiều phần mềm bên thứ ba giám sát CPU/memory cho tiến trình cụ thể hoặc toàn OS.
- Ngưỡng chung: CPU trung bình khoảng 40-60% công suất, đỉnh 80% hoặc thấp hơn khi vận hành bình thường; physical memory đỉnh dưới 80% tổng dung lượng.
- Khi vượt ngưỡng, điều tra: có automated jobs nào có thể dời lịch? Có nhiều active users hơn mức sizing ban đầu? Max size của Java Heap có đủ cho giai đoạn cao điểm? Có phải mọi user dồn check in vào chiều thứ Sáu vì không check in đều trong tuần?
- Thường xuyên vượt ngưỡng thường là dấu hiệu cần tăng tài nguyên OS cho Windchill hoặc làm phân tích hiệu năng đầy đủ.

## [22] Windchill Performance Advisor
- Là dashboard chạy trên ThingWorx, cho khách hàng góc nhìn tổng hợp dữ liệu chẩn đoán từ các ứng dụng Windchill; hỗ trợ điều tra sự cố người dùng cuối và giám sát cài đặt cho bảo trì/nâng cấp. Có gadgets chuyên dụng với drill-down. Mỗi gadget dùng dữ liệu do Windchill Performance Advisor utility thu thập. Dữ liệu gồm thông tin hệ thống và mức sử dụng ứng dụng Windchill, gửi về PTC để cải tiến sản phẩm. Dữ liệu gửi PTC có thể xem lại bất cứ lúc nào vì bản sao lưu ở `<Windchill Loadpoint>\utilities\PerformanceAdvisor\Reports`.
- Các gadget:
  - Connected Windchill Servers: số Windchill server duy nhất gắn với Service Contract Number (SCN).
  - Clients: số user sessions tổng hợp trong 90 ngày, phân loại theo browser, OS, CAD clients.
  - Customization Analysis: mức độ customization dựa trên dữ liệu từ hệ thống đã kết nối.
  - License Usage: chi tiết từng loại license trong 90 ngày gần nhất.
  - Peer Reports: báo cáo database và OS dùng trên mọi khách hàng đã opt in Windchill Performance Advisor.
  - Primary Business Object Growth Rate: số lượng business objects dùng nhiều nhất (CAD documents, parts).
  - Transmitted Data: số dữ liệu chẩn đoán gửi thành công và thất bại nhận từ các hệ thống đã kết nối.
  - Recommendations: tổng số khuyến nghị theo trạng thái chỉ định.
  - Sizing Recommendations: khuyến nghị sizing phần cứng (CPU cores và memory) dựa trên mức dùng Windchill trong 30 ngày gần nhất.
- Có thể thêm gadget qua tùy chọn Add Gadgets.
- Cấu hình Performance Advisor khi cài đặt hoặc sau đó qua Site > Utilities > Performance Advisor for PTC Windchill. Nếu bỏ qua cấu hình trong PSI, phải đặt thủ công property trong `wt.properties` trỏ URL tới Production Data Center:
  `wt.jmx.core.transport.SimpleHttpTransport.instance.QUALITYAGENTSIMPLEHTTP.targetURL=https://apps.ptc.com/qualityagent`
- Lưu ý: để xem dữ liệu trên dashboard cần có global support account với PTC.

## [23] Monitor System Availability
Nếu thành phần chính (web server, servlet engine, database) không khả dụng, kiểm tra bằng các tiện ích/lệnh khác:
- Windchill: trang test kết nối cơ bản `http://ServerName:Port/Windchill/wtcore/test.html`
- Apache: trang test Apache `http://ServerName:Port/`
- Servlet Engine: thực thi một JSP `http://ServerName/Windchill/infoengine/jsp/admin/index.jsp`
- LDAP Server: dùng LDAP Server Control Panel (nếu áp dụng) làm công cụ kết nối cơ bản.
- Database: kiểm tra kết nối bằng Oracle SQLPlus hoặc SQL Server native client.
- Sau khi xác định thành phần có vấn đề, thực hiện bước tiếp theo riêng cho thành phần đó.

## [24] Exercise 4: Verify Windchill System Components Availability
- Task 1: Test Oracle Instance Connection: Windchill Shell > gõ `sqlplus` > kết nối instance Windchill bằng `installpds / installpds` > gõ `exit` (thoát sqlplus) > `exit` (đóng Windchill Shell).
- Task 2: Test LDAP Server Connection: Windows File Explorer > gõ `D:\ptc\Windchill_13.1\WindchillDS\bat` vào address bar > double-click `control-panel.bat` (ổ D:\ có thể bị ẩn; gõ `drive D:\` vào address, nhưng không duyệt được) > Bind DN: `cn=Manager` > Password: `admin` > OK > xem Server Status xác nhận LDAP Server đã started. Chỉ minh họa: mỗi triển khai tự chịu trách nhiệm bật LDAP Server ưa thích, có thể dùng bất kỳ công cụ nào. Đóng control panel và File Explorer.
- Task 3: Test Apache Web Server: trong Chrome gõ `ptc-training.ptc.com:8181` (8181 là port của VM; nếu Windchill ở port 80 hoặc 443 có thể bỏ port) > thấy thông báo "It works!" (một số instance đổi trang này hoặc chặn truy cập).
- Task 4: Test Servlet Engine (Tomcat): gõ `ptc-training.ptc.com:8181/Windchill/infoengine/jsp/admin/index.jsp`; nếu cần nhập `wcadmin` làm Username và Password; xác nhận trang Windchill Info*Engine Property Administration hiển thị thành công.
- Task 5: Test Windchill Server: `ptc-training.ptc.com:8181/Windchill`; xác nhận trang chủ Windchill hiển thị. Đóng browser.

## [25] Monitor Queues Using Queue Manager
- Queues đóng vai trò quan trọng xử lý tác vụ Windchill; admin cần giám sát thường xuyên, nhất là các queue dùng nhiều như Indexing, Visualization, Workflow. Tùy cài đặt có thể phải giám sát queue khác (vd. replication queues).
- Kiểm tra thủ công bằng Queue Manager utility hoặc kiểm tra email.
- Bảo trì: tìm queue đã dừng (stopped queues) và các entries thất bại (failed entries); phân tích failed entries và reset nếu cần.

## [26] Monitor Queues Using JMX Clients
- JMX cấu hình sẵn thông báo khi entry thực thi thất bại và thông báo theo ngưỡng cho tải queue cao và entries xử lý quá lâu. Xem các giá trị `TotalThreshold`, `WaitingReadyThreshold`, `EntryExecutionTimeThresholdSec` từ JMX client (vd. JConsole); chỉnh được cho từng queue.
- `TotalThreshold`: ngưỡng thông báo cho tổng số entries trong queue bất kể trạng thái. Vượt ngưỡng: kiểm tra trạng thái các entries.
- `WaitingReadyThreshold`: ngưỡng cho tổng số entries có trạng thái Ready. Vượt ngưỡng: nguyên nhân có thể do thời gian thực thi mỗi entry dài, hoặc hoạt động bất thường tạo nhiều entries (vd. một workflow lỗi tạo chuỗi tác vụ tầng tầng).
- `EntryExecutionTimeThresholdSec`: ngưỡng thông báo cho số giây tối đa một entry riêng lẻ nên cần để thực thi. Vượt ngưỡng: kiểm tra hiệu năng cơ chế thực thi; vd. kiểm tra CAD worker cho Publishing queue hoặc tiến trình indexing cho Indexing queue.

## [27] Queue and Workflow Health Check Script
- Là SQL script PTC Enterprise Support dùng để chẩn đoán sự cố liên quan workflows và queue entries liên quan.
- Script nhiều câu lệnh (multi-statement); DBA chạy trên Oracle Instance chứa Windchill schema. Script `WorkFlowReport.sql` ở:
  - SQL Server: `Windchill/db/plugins/workflow_sqlserver_report.sql`
  - Oracle: `Windchill/db/sql/plugins/workflow_report.sql`
- Chạy xong sinh file `workflow_report.txt` trong thư mục nơi SQL*Plus được khởi động.
- Cách phân tích báo cáo: `http://ServerName/Windchill/wt/tools/support/WorkflowHealthReport.html`
- Lưu ý: báo cáo workflow cũng có thể sinh từ category Workflow and Queues trong System Configuration Collector.

## [28] Monitor File Vaults
- File vaulting: lưu dữ liệu Windchill trong các container logic gọi là vaults trên file system ngoài. Admin phải đảm bảo vaults luôn active. Các cách giám sát:
  - JMX Client: JMX MBean monitor cho File Servers kiểm tra dung lượng đĩa trong bất kỳ Method Server nào. Attribute `MinDiskFreeSpacePercentage_Threshold` mặc định 15%; đổi bằng JConsole hoặc VisualVM (đặt và lưu).
  - Vault Configuration: trong File Server Administration, tiện ích Vault Configuration kiểm tra vault Enabled, Read Only, hoặc Synchronized (chỉ replication). Khi trạng thái vault đổi bất ngờ, chạy validation tests trong tiện ích. Phân tích thường cần điều tra thêm mức OS về disk space, directory permissions, device mounts.
  - System Configuration Collector: thu thập thông tin file vaulting và content replication. Các báo cáo:
    - Folder Configuration: mọi vaults, folders, mount paths, status.
    - Storage Space Used by Location: tổng dung lượng content, nhóm theo location.
    - Replication Status Report: lịch replication, jobs liên quan, số objects đã replicate, số pending mỗi job, trạng thái job.
    - File Server Configuration: cấu hình host và URL của master và remote file servers.
    - Storage Space Used by Object Type: dung lượng content trong file vaults và database, nhóm theo business object type; có object count mỗi storage data type.
    - Sync History: lịch sử các lần chạy đồng bộ file.
    - Items Pending For Sync: objects trong replica vaults cần đồng bộ.
    - Vault Configuration: chi tiết cấu hình mọi vaults và trạng thái validation.
    - Vaulting Rules: báo cáo mọi vaulting rules theo context.

## [29] Exercise 5: Update the File Vault Storage
Task 1: Cập nhật Minimum Disk Free Space Threshold.
1. Mở Windchill Shell; gõ `windchill wt.util.jmx.SMJconsole`; nhấn Insecure connection; chọn tab MBeans.
2. Duyệt: com.ptc > MethodServers > MethodServer.[xxxx] > com.ptc > Monitors > File Servers > Attributes.
3. Quan sát `MinDiskFreeSpacePercentage_Threshold` hiện là 15%. Chọn giá trị, đặt 20, nhấn Enter.
4. Xem thông báo mặc định: dưới File Servers, mở node Notifications; chọn javax.management.Notification (đường dẫn đầy đủ: com.ptc > MethodServers > MethodServer.[xxxx] > com.ptc > Monitors > File Servers > Notifications > javax.management.Notification).
5. Mở node Main để xem mọi main vaults; mở `defaultuploadvault` (là cache vault mặc định); chọn Attributes (com.ptc > MethodServers > MethodServer.[xxxx] > com.ptc > Monitors > File Servers > main > defaultuploadvault > Attributes).
Task 2: Lưu thay đổi.
1. Mở node Loader (MBean); chọn Operations (com.ptc > MethodServers > MethodServer.[xxxx] > com.ptc > Loader > Operations).
2. Nhấn Save để thay đổi có hiệu lực vĩnh viễn (có thể phải cuộn xuống); nhấn OK ở hộp xác nhận; đóng JConsole.

## [30] Investigate and Respond to Notifications and Alerts
- Windchill được gắn JMX để thông báo admin trong nhiều tình huống: Active Users; Logging; Memory Thresholds; Process CPU Time; Summaries (không giới hạn ở đó). Chi tiết ở topic MBeans trong Windchill Help Center.
- Khi cấu hình đúng, email thông báo tự động báo nhiều vấn đề; các email này nên được lọc và review thường xuyên.

## [31] Review Application Server Logs
- Log ghi exception/error tracebacks và debug tracing. Logging ảnh hưởng hiệu năng nên tắt verbose mode khi không debug. Dùng text editor đầy đủ chức năng như TextPad để phân tích log; hoặc ứng dụng tương thích Log4j như Chainsaw (dùng để lọc file log).
- Mỗi server application (server manager và method server) có log riêng. Servlet và JSP logging nằm trong method server log. Các file ở thư mục `<Windchill_Install_Directory>/logs`:
  - `ServerManager-<pid>-log4j.log`
  - `MethodServer-<pid>-log4j.log`
  - `MethodServer-<pid>-GC.log`

## [32] Review Database Logs
- Oracle alerts và SQL Server Error logs phải giám sát hằng ngày.
- Review Oracle Alert log (tìm lỗi ORA-#####) hoặc SQL Server Error log. Cấu hình thông báo email cho cảnh báo và lỗi khi có thể.
- OEM có mục Alerts trên trang chủ. SSMS có Log File Viewer để lọc và drill down vào thông báo lỗi. SSMS cũng có alerts cấu hình được (email/pager); trước hết phải cấu hình database mail và operators với SMTP server và email admin đúng.

## [33] Review LDAP Logs
- Log LDAP Server ở `<WindchillDS_installation>/logs`: access log giúp với vấn đề hiệu năng, error log cho vấn đề sức khỏe hệ thống.
- Lưu ý: chỉ minh họa; mỗi triển khai có LDAP Server và cấu hình riêng.

## [34] Check Database Schema Statistics
- Oracle và SQL Server dùng schema statistics để tối ưu truy vấn SQL. Windchill sinh nhiều SQL mỗi ngày; đảm bảo database cập nhật schema statistics thành công là then chốt cho hiệu năng.
- Chạy script kiểm tra auto statistics update đã bật:
  `select client_name, status, attributes from dba_autotask_client;`
- Oracle có 3 automated database maintenance tasks:
  - Optimizer Statistics: thu thập statistics cũ (stale) hoặc thiếu của mọi schema objects.
  - Segment Advisor: xác định segments có thể reorganize để tiết kiệm không gian.
  - SQL Tuning Advisor: xác định và cố tune SQL tải cao.
- Các task chạy trong maintenance windows mở qua đêm. Thu thập optimizer statistics tự động giảm nhiều việc thủ công quản lý query optimizer và giảm đáng kể rủi ro execution plan kém do statistics thiếu/cũ.
- Admin phải đảm bảo mọi job thu thập statistics chạy thành công. Nếu job Oracle thất bại, điều tra thông báo lỗi qua My Oracle Support (https://support.oracle.com/CSP/ui/flash.html) bằng tài khoản Oracle đã đăng ký.
- SQL Server: tự động cập nhật statistics cho từng bảng và index dựa trên kích thước bảng và số thay đổi. Nếu hiệu năng một truy vấn chưa tối ưu có thể cập nhật thủ công cho từng bảng liên quan: `update statistics TableName` (TableName là tên bảng).

## [35] Monitor Network Health
- Kích thước (sizing) và sức khỏe mạng ảnh hưởng lớn hiệu năng tương tác client-server của Windchill. Latency và bandwidth có giới hạn lý thuyết do cấu hình phần cứng, nhưng giá trị hiệu dụng thay đổi khi tải nặng. Response time bị ảnh hưởng bởi tắc nghẽn (congestion) và mất gói (packet loss).
- Thường network admin của IT giám sát mạng; nhưng để troubleshooting, Windchill admins nên có quyền truy cập status page/dashboard mạng, hoặc xin được thêm vào danh sách nhận báo cáo mạng định kỳ của IT.
- Nên có baseline "normal use" của các giá trị (latency, bandwidth, utilization, packet loss). Hướng dẫn chung:
  - Utilization (congestion) trung bình dưới 50%, đỉnh dưới 80%.
  - Packet loss dưới 0.1% cho LAN và dưới 0.2% cho WAN.
- Nếu không có công cụ tinh vi hơn, lệnh `ping <hostname>` hữu ích cho node quan trọng.

## [36] Review PTC Technical Support Subscription Emails
- Đăng ký Technical Support Subscription emails cho mọi sản phẩm PTC đã cài; đăng ký tại https://www.ptc.com/appserver/cs/subscriptions/subscriptions.jsp
- Có tùy chọn Daily/Weekly nhưng do khối lượng cảnh báo, review hằng ngày dễ quản lý hơn. Sau khi review, nên lưu các email liên quan triển khai của mình trong email program có tìm kiếm theo chỉ mục (indexed search) để tạo kho tri thức troubleshooting có thể tìm kiếm.

## [37] Knowledge check (QUIZ)
(Nguồn ghi: không có answer key.)
Q1: Which tool can be used to update the threshold values for the high load queues?
- JConsole
- Server Status Page
- OS tools
- File Server
Đáp án suy từ nội dung bài: JConsole, căn cứ [26] (xem/chỉnh TotalThreshold, WaitingReadyThreshold, EntryExecutionTimeThresholdSec từ JMX client như JConsole).

---

# MODULE 3: Weekly System Monitoring tasks

## [39] Objectives
Mô tả checklist weekly; remove unreferenced files khỏi file vaults; đặt automated clean-up cho replica vaults; sinh unreferenced file report; kiểm tra hiệu năng bằng monitoring tools; thực hiện database maintenance.

## [40] Weekly Administrative Tasks
- Identify BLOBs that have not been vaulted
- Remove unreferenced files in file vaults after each backup
- Defragment Windows disks for optimal disk performance
- Utilize monitoring tools to perform system checks
- Perform database maintenance and act on database tool recommendations

## [41] Identify BLOBS That Have Not Been Vaulted
- Nếu đã triển khai file vaulting và mọi content files vault ra ngoài, không được thấy content files trong database. Chạy SQL để tìm đối tượng đang lưu trong bảng StreamData dưới dạng BLOB trong database:
```
col CLASSNAMEKEYROLEAOBJECTREF for a30
col "size" for 999,999,999,999
col rol for a40
compute sum of size on report
select ad.rol ,count(ad.a5) number_of_objects,sum(dbms_lob.getlength(lobloc))"size" from StreamData sd,(select distinct b.ida3a5 a5,c.CLASSNAMEKEYROLEAOBJECTREF rol from applicationdata b,holdertocontent c where b.ida2a2=c.ida3b5) ad where ad.a5=sd.ida2a2 group by ad.rol order by 3;
```
- Nếu content files không nằm trong file vaults: điều tra nguyên nhân bằng cách kiểm tra vaulting rules; sau đó chạy Revaulting Scheduler để revault mọi content files từ database vào vault.
- Lưu ý: dù đã chuyển hết file vào vaults, database KHÔNG tự co lại; phải dùng các câu lệnh SQL để thu hồi không gian.

## [42] Remove Unreferenced Files from File Vaults
- Khi xóa object qua UI, file vault liên quan KHÔNG bị xóa ngay. Revaulting (tự động hoặc theo lịch) copy file từ vault này sang vault khác nhưng không xóa file. Hệ quả: file không còn được tham chiếu trong database tích lũy; mọi vault ở mọi site đều tích lũy theo thời gian; nên dọn định kỳ để giải phóng nhiều dung lượng.
- Option 1: Từ cửa sổ Vault Configuration, nhấn Object > Remove unreferenced files. Cửa sổ thông báo cho phép di chuyển thay vì xóa; nếu chọn, file chuyển vào subfolder `.unreferenced` (nơi content nằm); nếu không chọn, file bị xóa vĩnh viễn. Chạy thường xuyên để kiểm soát tăng trưởng dung lượng vaults trên master server và remote file servers.
- Option 2: công cụ RemoveUnreferencedFiles, chạy từ command line; chỉ administrator chạy được; cách khác để làm cùng chức năng với tùy chọn Remove unreferenced files; hữu ích khi đưa vào cron job hoặc batch script. Chạy từ Windchill Shell: `Windchill wt.fv.tools.RemoveUnreferencedFiles`
  - Một trong các tùy chọn: `-move` (chuyển file vào subfolder `.unreferenced` trong folder chứa content file); `-delete` (xóa vĩnh viễn).
  - Phải kèm một trong các tham số: `-folder=<FolderName>` (folder của master hoặc replica vault; nhiều tên cách nhau bằng dấu phẩy: `-folder=folder1,folder2`); `-vault=<VaultName>` (master hoặc replica vault; `-vault=vault1,vault2`).
  - Chạy tool tạo file log trong subfolder `RemoveUnreferencedFiles` trong thư mục log của Windchill; log gồm: user chạy tool, tham số đầu vào, thời gian bắt đầu, thời gian hoàn tất, và các lỗi.
- Tần suất tùy mức dùng hệ thống.
- Lưu ý: khi remove unreferenced files, file bị xóa vĩnh viễn khỏi host. Vì vậy khuyến nghị backup database rồi backup mọi file trong vault/folder đã chọn trước khi remove.

## [43] Automated Clean-up of Replica Vaults
- Có thể đặt tùy chọn cleanup tự động cho mỗi site để tự động remove unreferenced files và tùy chọn xóa chúng theo lịch; áp dụng cho mọi replica vaults của site đó.
- Các bước:
  1. Trong Vault Configuration, chọn một site ở khung trái và nhấn Object > Define Content Cleanup Rules.
  2. Chọn checkbox Restrict vault size để kiểm soát kích thước vault tối đa; nhập giá trị và chọn MB hoặc GB.
  3. Chọn checkbox Dereference content not accessed in the last để tự động unreference content không được truy cập trong số ngày/tuần/tháng nhất định (mỗi tháng = 30 ngày).
  4. Chọn checkbox Cleanup Schedule để bật cleanup tự động (bỏ chọn để tắt). Ở trường thời gian, giá trị giờ từ 0 đến 23; giờ 0 là nửa đêm.
- Mặc định, cleanup tự động chỉ unreference các file replica vault khớp tiêu chí; chúng chưa bị xóa cho đến khi thực hiện Remove unreferenced files. Để tự động xóa luôn: đặt property sau thành true trong `wt.properties`: `wt.fv.master.deleteUnreferencedFilesOnAutoVaultCleanup`
- Ở lần replication kế tiếp, các content file đã cleanup sẽ được replicate lại. Muốn ngăn: sửa property `wt.fv.master.replicatePrevCleanedObjects` trong `wt.properties`.

## [44] Generate Unreferenced File Report
- Admin có thể muốn xác định file cần purge mà không thực sự xóa. Dùng Unreferenced Files Report trong WinDU để xem trước số lượng và kích thước unreferenced files.
- WinDU nằm trong thư mục `bin` dưới thư mục cài Windchill; dùng Windchill shell để mở WinDU.

## [45] Exercise 6: Remove Unreferenced Files from File Vaults
Task 1:
1. Sign in `wcadmin/wcadmin`; vào Site > Utilities; nhấn File Server Administration; nhấn Vault Configuration.
2. Mở rộng Sites; mở rộng main; mở rộng Main Vaults để thấy các vault dưới master node.
3. Chọn `vault002`; menu Object > Remove unreferenced files; nhấn OK để tiếp tục xóa file; đóng mọi cửa sổ.

## [46] Check Performance Using Monitoring Tools
- Web Server: Apache giám sát qua module `mod_status` và `mod_info`. Microsoft IIS có công cụ tích hợp tương tự ở mức phần mềm/OS, như System Monitor.
- Application Server và Servlet Engine: tiến trình Java xem nhanh bằng tiện ích Server Status của Windchill; hoặc JMX clients như JConsole, VisualVM. Thời gian garbage collection phải dưới 5%. Active threads phải dưới giá trị ngưỡng.
- LDAP Server: hiệu năng OpenDJ LDAP Server giám sát bằng JMX client.
- Database: dùng báo cáo Oracle Enterprise Manager Automatic Diagnostic Monitor (ADDM) hoặc Microsoft SQL Server Database Engine Tuning Advisor.
- Nói chung: so sánh số liệu từng thành phần với giá trị khi hệ thống hoạt động tốt.
- Lưu ý: với cài đặt lớn, cân nhắc làm hằng ngày thay vì hằng tuần.

## [47] Perform Database Maintenance
- Bảo trì database rất quan trọng cho hiệu năng; ngoài cập nhật schema statistics còn có rebuild indexes và thêm disk space.
- Theo thời gian, index bị phân mảnh (fragmentation) do sửa đổi dữ liệu:
  - Gaps in data pages: tạo không gian trống lãng phí.
  - Logical fragmentation: thứ tự logic của dữ liệu không còn khớp thứ tự vật lý.
- Gaps có thể giảm số hàng lưu trong data cache của Server, tăng disk I/O. Logical fragmentation gây thêm hoạt động đĩa vì hệ thống con đĩa phải làm việc nhiều hơn để tìm dữ liệu và chuyển vào data cache. Cách duy nhất loại bỏ không gian lãng phí và logical fragmentation: rebuild hoặc reorganize indexes định kỳ. Đây là một trong những tác vụ bảo trì hữu ích và mạnh nhất, có thể tăng hiệu năng nhiều.
- Oracle Enterprise Manager có trang Advisor Central với khuyến nghị bảo trì. SSMS có khả năng tương tự trong Maintenance Plan wizard.
- Khi có phương pháp tự động hóa index maintenance, quyết định tần suất: nhiều tổ chức làm vào cuối tuần, một số cần làm hằng ngày; tự xác định cái phù hợp.

## [48] Knowledge check (QUIZ)
(Nguồn ghi: không có answer key.)
Q1: The automated cleanup option unreferences which of the following vault files?
- Cache Vault
- Main Vault
- Replica Vault
Đáp án suy từ nội dung bài: Replica Vault, căn cứ [43] (cleanup tự động áp dụng cho các replica vaults của site và unreference file replica vault).

---

# MODULE 4: Monthly System Monitoring tasks

## [50] Objectives
Thực hiện performance benchmarks; database diagnostics; troubleshoot WinDU; resolve disconnected principals; dọn dữ liệu của user đã xóa; đánh giá system settings bằng Windchill Configuration Assistance; sinh throughput và security audit reports; Workgroup Manager maintenance; purge dữ liệu lỗi thời/không dùng; áp dụng maintenance patches/updates; duy trì nhiều môi trường Windchill; giám sát license usage.

## [51] Monthly Administrative Tasks
- Dùng system validation và benchmark process để test hiệu năng đảm bảo sức khỏe hệ thống.
- Resolve disconnected principals (vd. users) bằng cách repair hoặc delete.
- Nếu dùng file servers cho replication: thực hiện replication test.
- Chạy database diagnostics utilities để chẩn đoán và sửa vấn đề toàn vẹn database.
- Dọn dữ liệu còn lại trong personal workspaces khi user bị xóa khỏi Windchill.
- Chạy Windchill Configuration Assistant để tối ưu các property settings.
- Sinh báo cáo throughput và audit để hiểu hệ thống.
- Review cài đặt Windchill và client CAD, như Creo Parametric và Workgroup Manager.
- Purge dữ liệu lỗi thời/không dùng để giải phóng không gian.
- Áp dụng maintenance patches để sửa lỗi nghiêm trọng.
- Clone hoặc rehost production server sang test server.
- Monitor license usage.

## [52] Execute Performance Benchmarks
- Giám sát hằng ngày (CPU, Java GC) góp phần đảm bảo hiệu năng; nhưng để đo thật sự và bảo đảm user hài lòng phải thường xuyên test hệ thống theo benchmarks đã chấp nhận. Mục tiêu: giữ các số đo hiệu năng trong biên hợp lý khi database lớn dần theo thời gian.
- Phương pháp:
  - Windchill Multiuser Load Generator: PTC Global Services consultants hỗ trợ triển khai công cụ tải dựa trên JMeter; tự động tạo tải và đo response time các thao tác, dùng dữ liệu của bạn hoặc bộ dữ liệu World Car assembly của PTC.
  - Công cụ test tự động khác (đã dùng tại PTC và khách hàng): Apache JMeter (http://jakarta.apache.org/jmeter/); Silk Performer (https://www.microfocus.com/en-us/products/silk-performer/overview); HP LoadRunner (https://www.microfocus.com/en-us/products/loadrunner-professional/overview).
  - Manual Test Procedure: dễ triển khai nhất nhưng tốn công thực hiện đều đặn. Tạo quy trình lặp lại, tài liệu hóa tốt, dùng các bước có tính giờ mô phỏng thao tác phổ biến nhất của công ty. Vẽ đồ thị cả kết quả response time và lượng dữ liệu trong hệ thống mỗi tháng.

## [53] Perform Database Diagnostics
- Toàn vẹn dữ liệu quan trọng vì đảm bảo: recoverability (khôi phục), searchability (tìm kiếm), traceability (truy vết nguồn gốc), connectivity (kết nối). Bảo vệ tính hợp lệ/chính xác dữ liệu cũng tăng ổn định và hiệu năng, cải thiện tái sử dụng (reusability) và bảo trì (maintainability).
- Windchill Diagnostic Utility (WinDU): tiện ích chỉ đọc (read-only), báo cáo các khía cạnh của trạng thái hiện tại hệ thống Windchill đang chạy. Tập báo cáo phụ thuộc tập WinDU Diagnostic Tasks (DTs) đã cài. Mỗi diagnostic task báo cáo một phần của hệ thống và sinh report riêng (một số không sinh output nếu không có dữ liệu đáng quan tâm). Tham khảo Windchill Diagnostic Utility Guide (https://www.ptc.com/support/-/media/support/refdocs/Windchill_PDMLink/13,-d-,1/WindchillDiagnosticUtilityGuide_13_1_0_0.pdf?sc_lang=en).
- Windchill Repair Utility (WinRU): công cụ khác sửa các vấn đề toàn vẹn dữ liệu. Framework WinRU thực thi repair tasks (RTs), mỗi task thiết kế sửa một vấn đề toàn vẹn cụ thể; mỗi lần chạy sinh output report kết quả. Các repair tasks khả dụng phụ thuộc release và WinRU temp patch đã cài; được ship cùng major releases, cùng maintenance releases, và một số tải từ website Technical Support của PTC. Tham khảo Windchill Repair Utility Guide.
- Thông tin thêm: http://www.ptc.com/support/. Khuyến nghị: chạy WinDU trước, rồi chạy WinRU để sửa các vấn đề WinDU báo.

## [54] Troubleshooting WINDU Issues
- Mọi cảnh báo WinDU nên được điều tra, nhưng không phải cái nào cũng cần giải quyết.
- Quy trình: (1) xem các file log do WinDU cung cấp; nhiều file/report có gợi ý giải pháp, vd. chạy WinRU. (2) Nếu log không có gợi ý: tìm trên website PTC support các bài liên quan; nhiều vấn đề WinDU có customer support article giải thích và cách xử lý. (3) Nếu không tìm thấy: mở support call với PTC customer support; vấn đề sẽ được điều tra và nếu cần đưa ra giải pháp.

## [55] Exercise 7: Detect and Analyze System Health Issues
Task 1: Chạy System Health Check Diagnostic Task.
1. Mở Windchill Shell; gõ `windu.bat`, Enter.
2. Chọn diagnostic task System Health Check (một số kiểm tra chỉ cần vào lúc cụ thể, như Mandatory Before Upgrading diagnostics).
3. Nhấn Run; nhập credentials `wcadmin/wcadmin`; chờ vài phút (có thể mở rộng cửa sổ xem tiến độ).
Task 2: Phân tích báo cáo.
1. Nhấn link Results mở report (URL Chrome dạng file URL: file cục bộ trên Windchill server, không phải địa chỉ internet).
2. Có hai Failed WinDU tasks; Failed WinDU tasks là lỗi nghiêm trọng cần giải quyết (trong bài tập, bỏ qua vì mục đích đào tạo).
3. Nhấn WinDU Tasks Reporting Potential Problems.
4. Nhấn link `VerifyPrincipalDomain_Org.txt` của task VerifyPrincipalDomain (thường file .txt đầu tiên của một task có thông tin liên quan nhất). Không phải vấn đề nào cũng cần hành động: cái này báo vài organization nằm trong user domains (không bình thường cho Windchill organizations), nhưng vì đã cài Supplier Management module và đó là supplier organizations nên dùng user domains là ổn. Cuối file text có FIX INSTRUCTIONS (sẽ làm theo nếu không phải supplier management organizations).
5. Quay lại; nhấn `SeriesSortIdDiagnosticTask.log`: báo 5 documents có sort IDs không nhất quán, không giải thích/giải pháp nên tra trên PTC support.
6. Ở tab riêng ngoài VM: https://ptc.com/support; Accept All Cookies; sign in bằng PTC username/password dùng cho khóa PTCUniversity (tài khoản PTC miễn phí truy cập được customer support articles, không cần đã mua sản phẩm).
7. Trong Search The Knowledge Base gõ `SeriesSortIdDiagnosticTask WinDU inconsistent sort ids` (nên gồm tên diagnostic, WinDU và cảnh báo); nhấn CS52067 – WinDU task 'Series Sort Id Diagnostic Task' reports objects with inconsistent Sort ID's in Windchill.
8. Phần Description có lỗi giống đã gặp và triệu chứng khác; xem Resolution: khuyến nghị dừng Windchill và chạy SQL trực tiếp lên database. Không khôn ngoan với production đang chạy, nên không làm; hành động phù hợp: nghiên cứu thêm và có thể áp dụng fix ở chu kỳ bảo trì kế tiếp hoặc downtime đã lên lịch.
9. Quay lại tab Chrome với log; nhấn Back; nhấn `PrincipalValidator.log` của task PrincipalValidator: báo principals tồn tại trong Windchill nhưng không có trong user cache hoặc LDAP. Không phải mọi cảnh báo cần giải quyết, một số chỉ để thông tin.
10. (Tùy chọn) điều tra các cảnh báo khác: invalid container templates, activities with the wrong duration, projects without plans. Đóng mọi cửa sổ.

## [56] Resolve Disconnected Principals
- Nếu Windchill xác thực user với Active Directory (AD), cần theo dõi disconnected principals (Site – Utilities – Principal Administrator – Maintenance). Disconnected principals là tài khoản AD đã bị xóa hoặc vô hiệu hóa; Windchill báo rằng không thể liên kết bản ghi trong bảng WTUser với tài khoản AD active.
- Tìm disconnected participants từ tiện ích Participant Administration và: Reconnect, hoặc Delete khỏi Windchill.
- Windchill có thể tự reconnect: đặt preference User Automatic Reconnect thành Enable automatic reconnection. Đặt thành Immediate để chỉ tự reconnect ngay sau khi phát hiện disconnect.
- Nếu để queue này không động tới, hệ thống có thể hoạt động bất thường; nên kiểm tra ít nhất mỗi tháng một lần.
- Các bước Manual: Launch Participant Administration > Actions > Search Disconnected Participants > chọn Repair hoặc Delete. Automatic: đặt preference User Automatic Reconnect thành Enable.

## [57] Exercise 8: Manage a Disconnected User
Task 1: Search Disconnected Participants.
1. Sign in `wcadmin/wcadmin`; Site > Utilities; nhấn Participant Administration (nằm dưới Business Administration).
2. Menu Actions > Search Disconnected Participants; chọn User trong danh sách Search for; nhấn Search.
3. Chọn Adams Sam (sadams: Site); nhấn Add >>; OK để thêm kết quả vào Participant list.
Task 2: Delete the Disconnected Participant from Windchill.
1. Right-click user trong Participant list; chọn Delete from Windchill; nhấn OK.

## [58] Clean Up Data for Deleted Users
- Mỗi user có Personal Cabinet riêng, là nơi logic chứa các object user đã check out và sửa. Khi user bị xóa, Personal Cabinet KHÔNG tự bị xóa.
- Cần làm: reassign hoặc remove mọi mục trong worklist của user; check in mọi object user đã check out khỏi Windchill database; remove Personal Cabinet của user cùng mọi folder/object bên trong.
- Best practice: làm mỗi tháng một lần.

## [59] Evaluate System Settings Using Windchill Configuration Assistance
- Windchill Configuration Assistant: tiện ích tối ưu một số property cấu hình dựa trên lượng tài nguyên hệ thống và lượng dữ liệu trong database. Dùng để kiểm tra/xác nhận các property cấu hình như số method servers, maximum heap size, cache size (WTPrincipalCache, ACLCache...). Kích thước data caches trong các JVM của Windchill nên được kiểm tra định kỳ so với kích thước các bảng database. Điều chỉnh Windchill properties cũng nên đi kèm thay đổi hệ thống vật lý/ảo như tăng memory hoặc CPU.
- Xem tùy chọn: mở Windchill shell chạy `ant -f WindchillConfigAssistant.xml –projecthelp`
- Thêm: tìm "Windchill Configuration Assistant" trong Windchill Help Center hoặc Windchill Administration – Configuring Your Windchill Environment Guide.

## [60] Generate Throughput and Security Audit Reports
- Security auditing của Windchill cung cấp bản ghi lịch sử ai đã làm gì gây thay đổi trong Windchill database; cũng cơ chế lưu lịch sử sự kiện liên quan bảo mật như thay đổi privilege, thay đổi team, từ chối truy cập (denial of access).
- Báo cáo có thể cho nhiều số liệu: số lượng tạo mới (Projects, Change Requests, Change Notices, Change Activities, Workflow Processes, Drawings, CAD Documents, Bill of Materials (BOMs), v.v.); số workflow tasks hoàn thành; số drawings và objects đã release; số user đăng nhập trong khung thời gian cụ thể; thời gian hoàn thành Problem Report trung bình; quyền truy cập bảo mật trên objects theo user.
- Công cụ out of the box: Report Management, Usage and License Reporting, Security Audit Reporting. Tùy chọn báo cáo khác nằm trong module Windchill Business Reporting.

## [61] Perform Workgroup Manager Maintenance Tasks
- Windchill Workgroup Manager: framework chung tích hợp Windchill với các ứng dụng CAD. Năng lực cốt lõi: quản lý dữ liệu CAD trong Windchill database. Cung cấp vùng được quản lý gọi là Workspace, nơi phát triển thiết kế trước khi check in vào Windchill.
- Mỗi workspace đã đăng ký cần chỗ trên đĩa cục bộ để lưu objects check out, download, hoặc tạo; không gian này gọi là cache. Workgroup Manager cho phép: xem vị trí thư mục `.cache`; xem cache size, cache used, available disk space; xóa mọi cached objects từ một server; xóa mọi cached objects cho một workspace cụ thể.
- Xem thông tin cache trong Workgroup Manager client: Tools > Server Management.
- Để tránh vấn đề hiệu năng hệ thống/ứng dụng, admin phải hướng dẫn người dùng: remove unused workspaces và re-initialize client cache; re-initialize client cache; upgrade Creo (thường xuyên nhất có thể; xem software compatibility matrix để chắc tổ hợp phiên bản desktop và server được chứng nhận); cập nhật workgroup manager client performance settings và khuyến nghị; tham khảo TANs/TPIs/Case Solutions từ knowledge base hỗ trợ kỹ thuật và tài liệu sản phẩm mới nhất (http://www.ptc.com/support/).

## [62] Purge Obsolete or Unused Data
- Tiện ích Purge Management có ở trang Utilities cấp Site; dùng để xóa vĩnh viễn các phiên bản cũ/lỗi thời của objects khỏi Windchill. Khi purge phải tạo purge jobs và đặt lịch.
- Purge chỉ dùng cho EPM documents, documents, và part objects. Nếu object đạt tiêu chí purge nhưng được object khác dùng, hệ thống không cho purge để giữ toàn vẹn dữ liệu. Ví dụ:
  - Objects bạn không có quyền xóa
  - Objects nằm trong baseline
  - Objects đã published to ERP (ESI)
  - Objects checked out to a project
  - Objects nằm trong end item configuration
  - Objects nằm trong family table
  - Objects gắn với promotion notice
  - Objects là branch point cho version mới
  - Objects có quan hệ tham chiếu nhất định, như CAD parametric dependencies
  - Object là Checkin iteration trong PDM cho một sandbox version
  - Iteration mới nhất (latest iteration) của object
  - Iterations được tham chiếu từ một change object
- Chi tiết tiêu chí: Windchill Help Center.
- Lưu ý: nếu purge số lượng lớn objects, lên kế hoạch làm lúc user tương tác Windchill ít hoạt động.

## [63] Apply Maintenance Patches and Updates
- Patches/updates chứa fix quan trọng cho: Security, Performance, Functionality, Stability, Enhancement.
- Patches và point releases mới được tạo thường xuyên cho mọi cấp: Windchill; Web Server; Java; Database (Oracle, SQL Server); Host Operating Systems (gồm virtualization layer); Host Components (Network Adaptor, Network Hardware).
- Windchill host systems và IT administrators phải đánh giá định kỳ patches/updates có áp dụng không. Mọi cập nhật phiên bản thành phần phải kiểm tra với PTC Windchill software matrix để chắc là phiên bản được hỗ trợ; ví dụ: không bao giờ tự động update JAVA.
- Patches áp dụng được phải validate trên môi trường test trước khi áp dụng lên production trong maintenance windows.
- Khi áp dụng được, luôn backup phần mềm trước khi patch/update. Nhiều patch có hướng dẫn rollback.

## [64] Maintain Multiple Windchill Environments
- Nhiều triển khai vừa/lớn có nhiều môi trường ngoài production, hỗ trợ bảo trì và đào tạo: troubleshoot vấn đề chỉ tái hiện được bằng dữ liệu production; đào tạo nhân sự mới trên test system giống production; luyện backup, failover, recovery; luyện và validate disaster recovery sang host mới; test/validate/deploy settings và customizations mới; test và luyện maintenance upgrades.
- Cloning (hoặc rehosting) production server sang máy khác là hoạt động tùy chọn (không ảnh hưởng trực tiếp vận hành production). Dùng Windchill Rehosting utility; chi tiết trong Windchill Rehosting Guide.
- Nếu lượng dữ liệu production khiến không thể clone hằng tháng (do thời gian/tài nguyên), cân nhắc làm hằng quý (quarterly) hoặc khi cần (as-needed).

## [65] Monitor License Usage
- Tiện ích License Management giám sát việc dùng license hệ thống. Truy cập trang License Information qua Site > Utilities > License Management.
- System Administrators phải: đảm bảo users được entitled vào các licensed groups tương ứng; giám sát license count của license feature; với Named User: giám sát group membership count; với Active Daily User: giám sát mức tiêu thụ license thực tế trong 24 giờ; giám sát expiration date để tuân thủ license Windchill.

---

# MODULE: Conclusion

## [67] Summary
- Hoàn thành khóa "Windchill: Understand Maintenance Activities"; đã xác định các tác vụ daily/weekly/monthly then chốt.
- Kỹ năng chính: giám sát daily để duy trì hiệu năng và ngăn outage; tác vụ weekly như dọn unreferenced files và database diagnostics (theo nguồn); đánh giá monthly để đảm bảo toàn vẹn dữ liệu và sức khỏe hệ thống qua performance benchmarks và audits; dùng JMX và monitoring tools để chủ động quản lý cảnh báo và chỉ số hiệu năng.

---

# Bảng thuật ngữ Anh–Việt

| English | Tiếng Việt |
|---|---|
| Key performance indicator (KPI) | chỉ số hiệu năng chính |
| Notification / Alert | thông báo / cảnh báo |
| Threshold | ngưỡng |
| Method Server / Server Manager | (giữ nguyên) tiến trình method server / server manager |
| Garbage collection (GC) | thu gom rác bộ nhớ Java |
| Heap | vùng nhớ heap của Java |
| MBean | đối tượng quản lý JMX |
| Queue entry | mục (entry) trong hàng đợi |
| File vault | kho tệp (vault) trên file system ngoài |
| Master / Replica / Cache vault | vault chính / vault bản sao / vault cache |
| Unreferenced file | tệp không còn được tham chiếu trong database |
| Revaulting | vault lại (chép file từ vault này sang vault khác) |
| BLOB | đối tượng nhị phân lớn lưu trong database |
| Schema statistics | thống kê schema (giúp tối ưu SQL) |
| Index fragmentation | phân mảnh index |
| Disconnected principal | principal (user) bị ngắt kết nối khỏi AD/LDAP |
| Personal Cabinet | tủ cá nhân của user |
| Purge | xóa vĩnh viễn dữ liệu cũ/lỗi thời |
| Benchmark | chuẩn đối chiếu hiệu năng |
| Diagnostic task (DT) / Repair task (RT) | tác vụ chẩn đoán (WinDU) / tác vụ sửa (WinRU) |
| Security auditing | kiểm toán bảo mật |
| Rehosting / Cloning | chuyển/nhân bản hệ thống sang máy khác |
| Maintenance window | khung thời gian bảo trì |
| Named User / Active Daily User | user định danh / user hoạt động hằng ngày (loại license) |
| Baseline (Server Status) | giá trị tích lũy từ lần reset/khởi động |
| Recent (Server Status) | giá trị của khoảng thời gian gần nhất |

# Lệnh/đường dẫn/property quan trọng

| Mục | Giá trị | Bài |
|---|---|---|
| Property SMTP cho JMX | `wt.mail.mailhost` trong `codebase/wt.properties` | [7] |
| Danh sách email JMX | `JMX-Administrators` | [7] |
| Mở JConsole | `windchill wt.util.jmx.SMJconsole` | [20], [29] |
| Trang test Windchill | `http://ServerName:Port/Windchill/wtcore/test.html` | [23] |
| Trang test Apache | `http://ServerName:Port/` | [23] |
| Trang test servlet engine (JSP) | `http://ServerName/Windchill/infoengine/jsp/admin/index.jsp` | [23] |
| LDAP control panel (VM) | `D:\ptc\Windchill_13.1\WindchillDS\bat\control-panel.bat`, Bind DN `cn=Manager` | [24] |
| Ngưỡng queue | `TotalThreshold`, `WaitingReadyThreshold`, `EntryExecutionTimeThresholdSec` | [26] |
| Script workflow report | Oracle: `Windchill/db/sql/plugins/workflow_report.sql`; SQL Server: `Windchill/db/plugins/workflow_sqlserver_report.sql`; output `workflow_report.txt` | [27] |
| Ngưỡng đĩa vault | `MinDiskFreeSpacePercentage_Threshold` (mặc định 15%) | [28], [29] |
| Lưu thay đổi MBean | com.ptc > Loader > Operations > Save | [29] |
| Thư mục log | `<Windchill_Install_Directory>/logs`: `ServerManager-<pid>-log4j.log`, `MethodServer-<pid>-log4j.log`, `MethodServer-<pid>-GC.log` | [31] |
| Log LDAP | `<WindchillDS_installation>/logs` (access log, error log) | [33] |
| Kiểm tra auto stats Oracle | `select client_name, status, attributes from dba_autotask_client;` | [34] |
| SQL Server statistics thủ công | `update statistics TableName` | [34] |
| Ping | `ping <hostname>` | [35] |
| Dữ liệu Performance Advisor | `<Windchill Loadpoint>\utilities\PerformanceAdvisor\Reports` | [22] |
| Property Performance Advisor | `wt.jmx.core.transport.SimpleHttpTransport.instance.QUALITYAGENTSIMPLEHTTP.targetURL=https://apps.ptc.com/qualityagent` | [22] |
| Xóa unreferenced files (CLI) | `Windchill wt.fv.tools.RemoveUnreferencedFiles` với `-move`/`-delete` và `-folder=`/`-vault=` | [42] |
| Thư mục `.unreferenced`; log tool | subfolder `RemoveUnreferencedFiles` trong log directory | [42] |
| Property cleanup replica vault | `wt.fv.master.deleteUnreferencedFilesOnAutoVaultCleanup`, `wt.fv.master.replicatePrevCleanedObjects` | [43] |
| Menu cleanup | Vault Configuration > Object > Remove unreferenced files / Define Content Cleanup Rules | [42], [43] |
| WinDU | `windu.bat` (thư mục `bin` dưới thư mục cài Windchill) | [44], [55] |
| Configuration Assistant | `ant -f WindchillConfigAssistant.xml –projecthelp` | [59] |
| Server Status; Purge Management; License Management | Site > Utilities | [17], [62], [65] |
| Disconnected principals | Site > Utilities > Principal Administrator > Maintenance; Participant Administration > Actions > Search Disconnected Participants; preference User Automatic Reconnect | [56], [57] |
| Cache Workgroup Manager | Tools > Server Management; thư mục `.cache` | [61] |
| Tài khoản VM | `wcadmin/wcadmin`, `orgadmin/orgadmin`, user khác mật khẩu `ptc`; Oracle `installpds/installpds` | [10], [24] |

# Những điểm dễ nhầm

- Cảnh báo tự động (JMX threshold) KHÔNG phủ hết mọi sự cố (thành phần treo có thể không sinh lỗi), nên vẫn cần giám sát thủ công/chủ động [8].
- Server Status: Recent (khoảng gần nhất) khác Baseline (tích lũy từ lần reset baseline hoặc từ lúc start tiến trình) [18].
- Ngưỡng tham khảo: CPU trung bình 40-60%, đỉnh <= 80%; physical memory đỉnh < 80% [21]; mạng: utilization TB < 50%, đỉnh < 80%; packet loss < 0.1% LAN, < 0.2% WAN [35]; GC time < 5% [46]; MinDiskFreeSpacePercentage_Threshold mặc định 15% [28].
- Xóa object qua UI KHÔNG xóa file trong vault; revaulting chỉ copy, không xóa; nên có unreferenced files tích lũy [42].
- Remove unreferenced files: tùy chọn "move" (vào `.unreferenced`) khác "delete" (xóa vĩnh viễn); luôn backup database rồi backup file vault trước khi xóa [42].
- Cleanup tự động replica vault mặc định chỉ unreference, chưa xóa; muốn xóa tự động cần `wt.fv.master.deleteUnreferencedFilesOnAutoVaultCleanup` = true; file đã cleanup sẽ bị replicate lại lần sau trừ khi chỉnh `wt.fv.master.replicatePrevCleanedObjects` [43].
- Chuyển hết file vào vault không làm database tự co lại [41].
- WinDU chỉ đọc (read-only); WinRU mới sửa; chạy WinDU trước rồi WinRU [53]. Không phải cảnh báo WinDU nào cũng cần xử lý, nhưng "Failed" là lỗi nghiêm trọng [54], [55].
- Resolution của CS52067 chạy SQL trực tiếp vào database: không làm trên production đang chạy, để dành lúc bảo trì/downtime [55].
- Disconnected principals: tài khoản AD bị xóa hoặc vô hiệu hóa; chọn Repair (reconnect) hoặc Delete; "Immediate" chỉ tự reconnect ngay sau khi phát hiện [56].
- Xóa user không xóa Personal Cabinet; phải reassign worklist, check in objects, xóa cabinet [58].
- Purge chỉ áp dụng cho EPM documents, documents, parts; không purge được latest iteration, object trong baseline, v.v. [62].
- Không tự động update Java; kiểm tra PTC Windchill software matrix, validate trên test trước production [63].
- Cloning/rehosting production là tùy chọn; nếu không làm hằng tháng được thì làm hằng quý hoặc khi cần [64].
- Quiz [37]: JConsole để chỉnh ngưỡng queue (không phải Server Status page); quiz [48]: automated cleanup unreference file ở Replica Vault. Cả hai là suy từ nội dung bài, nguồn không có đáp án chính thức.
- Có 2 script workflow report với đường dẫn khác nhau (Oracle: `db/sql/plugins/`, SQL Server: `db/plugins/`); nguồn viết "Oracle Instance" cho cả hai nhưng liệt kê cả đường dẫn SQL Server [27].
- Nguồn có nhắc OEM/ADDM cho Oracle và SSMS/Database Engine Tuning Advisor cho SQL Server; phân biệt đúng theo database [46].
