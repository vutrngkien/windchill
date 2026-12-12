​# Ghi chú học tập: Windchill: Create Backups and Tuning (PTC Learning Connector, khóa 208)

Nguồn: /Users/vukien/workspace/windchill_learn/notes/source/5-backups-tuning.txt (bản tiếng Anh; hình ảnh bị lược; video Brightcove không có transcript). Mã [n] = số bài trong nguồn. Phiên bản chỉnh sửa cuối: October 2026.

---

## MODULE: Introduction

### [1] Windchill: Create Backups and Tuning
- Trang bản quyền: Copyright © 2026 PTC Inc.; tài liệu huấn luyện thuộc luật bản quyền, không được sao chép khi chưa có phép của PTC. Last revised: October 2026.

### [2] About this course
- Mục tiêu: nhận diện và tinh chỉnh (tune) các tham số hiệu năng của hệ thống Windchill; tìm hiểu chiến lược sao lưu (backup) và phục hồi (recovery) cho các thành phần server.
- Đối tượng: Windchill System Administrators cần hướng dẫn về tuning và quy trình backup.
- Điều kiện tiên quyết: "Windchill: Install, Deploy, and Configure Windchill"; "Windchill: Understand Maintenance Activities".
- Năng lực (competencies): Tune Windchill Server; Backup and Recovery Overview; Database Backup and Recovery; Vaults Backup and Recovery; Back-up and Restore LDAP Data.
- Bản dịch được làm bằng AI nên có thể sai nhẹ về thuật ngữ/diễn đạt.
- Cuối mỗi bài tập (exercise) có video demo ngắn; nên làm bài tập trước rồi dùng video để ôn/làm rõ.

### [3] Set up the training environment
- Task 1: Khởi chạy VM của khóa học và start Windchill.
  1. Mở tab VM lab và làm theo các bước để cấp phát VM (khoảng 10 phút).
  2. Double-click biểu tượng desktop WindchillClient để start Windchill; cửa sổ lệnh Windchill Client mở ra.
  3. Chờ khoảng 10 phút; Google Chrome tự mở trang đăng nhập riêng của PTC training.

---

## MODULE 1: Tune Windchill Server

### [5] Objectives
- Lý do: hiệu năng của hệ thống thiết kế tốt vẫn có thể suy giảm khi dùng; quản trị viên cần giám sát sức khỏe hệ thống định kỳ và xử lý vấn đề hiệu năng; dù hệ thống chạy tốt vẫn có thể phải tune hoặc thêm tài nguyên.
- Mục tiêu: xác định mục tiêu tuning; khảo sát cấu hình Windchill; quản lý heap size; lấy Java thread dump; đặt cache size; tune Java garbage collection; tối ưu hiệu năng WAN.

### [6] Exercise 1: Sign in to Windchill on your Virtual Machine
- Task 1: Đăng nhập với vai trò Windchill Site Administrator: bấm nút Sign In.
- Username thường là chữ cái đầu + họ (vd. achen cho Anna Chen). Mọi user có password ptc, trừ:
  - Windchill site administrator: username wcadmin, password wcadmin.
  - Organization administrator của tổ chức PTC Outdoors: username orgadmin, password orgadmin.
- Đăng nhập wcadmin / wcadmin, rồi minimize trình duyệt.
- Lưu ý: không đăng nhập nhiều user Windchill trong cùng một browser session; đóng mọi tab/cửa sổ Chrome trước khi đăng nhập user khác.

### [7] Tune the Windchill Server
- Phải quyết định mục tiêu (objectives) trước khi tune; không có mục tiêu rõ thì khó đo thành/bại.
- Tối đa hóa transaction throughput: tối ưu toàn bộ cấu hình hệ thống: chỉnh số Method Servers, heap sizes, cache sizes, tăng database connections.
- Cải thiện thời gian phản hồi cho một transaction cụ thể: cân nhắc tune server cho wildcard search queries.
- Xử lý sự cố hiệu năng chung: tập trung vào mức sử dụng disk, memory, CPU và network.

### [8] Windchill Configuration
- Kiến trúc ba tầng (three-tier) có thể chọn giữa cấu hình monolithic và multi-tiered.
- Cấu hình nguyên khối (monolithic): chạy Windchill và mọi tiến trình liên quan (web server, database server) trên cùng một host. Đơn giản hóa quản trị, giảm chi phí phần cứng; không khuyến nghị cho triển khai production lớn.
- Cấu hình nhiều tầng (multi-tiered): các thành phần như database và web application triển khai trên các host khác nhau; linh hoạt và tin cậy hơn trong việc tune tài nguyên.
- Workload nhiều người dùng mẫu cho thấy hiệu năng tăng 30% khi chuyển database sang server thứ hai; cải thiện rõ nhất khi một server không đủ tài nguyên xử lý để chứa cả Windchill và database.
- Cũng có thể cân nhắc cấu hình clustering.

### [9] Cluster Configuration
- Cụm (cluster) là tập hợp máy tính truy cập độc lập hoặc như một khối. Cluster nhận một đơn vị công việc (work unit: một HTTP request hoặc một RMI method call) và phân phối tới một trong nhiều Windchill server.
- Ưu điểm so với single server: tăng hiệu năng (ít tranh chấp trên mỗi node), khả năng mở rộng (thêm Windchill server khi tải tăng), độ tin cậy (một server hỏng thì request chuyển sang server còn lại).
- Chi tiết cấu hình cluster: tài liệu "Advanced Deployment Guide.pdf" trên site PTC.

### [10] Configure the Server Heap Sizes
- Java heap là bộ nhớ lưu các object do ứng dụng chạy trên JVM tạo ra. Khi chương trình Java start, JVM lấy bộ nhớ từ hệ điều hành; một phần là Java heap memory.
- Cần cấu hình heap size cho mọi VM dựa trên bộ nhớ khả dụng của server. Maximum heap size điều tiết tổng lượng bộ nhớ một VM (vd. method server) dùng; tăng để cân bằng bộ nhớ trong hệ thống.
- Method server: wt.method.minHeap và wt.method.maxHeap.
- Khi có nhiều method server, tổng bộ nhớ tiêu thụ là n*mx (n = số method server, mx = maximum heap size).
- Server manager: wt.manager.minHeap và wt.manager.maxHeap.
- Background method server: wt.method.bg.minHeap và wt.method.bg.maxHeap. Mặc định bằng heap size của method server; chỉ đổi khi muốn heap khác method server.
- wt.manager.monitor.start: số method server được start; không cấp phát tổng bộ nhớ quá mức máy có.
- PTC khuyến nghị dùng Windchill Configuration Assistant để đặt heap size.
- Servlet engine Tomcat chạy dưới dạng các thread bên trong Method Server. Heap chỉ có thể chỉ định cho method server và Tomcat cùng nhau; các thiết lập như heap size được chia sẻ động giữa method server và Tomcat.

### [11] Capture Java Thread Dump for Windchill
- Java thread dump (còn gọi thread stack trace) là ảnh chụp (snapshot) mọi thread trong JVM tại một thời điểm: tên và ID thread, trạng thái hiện tại, call stack Java cho thấy monitor nào đang giữ hoặc đang chờ.
- Hữu ích khi Windchill đôi khi treo/chậm khi chịu tải: phân tích dump cho thấy thread bị kẹt do deadlock, vấn đề bộ nhớ hay tranh chấp thread.
- Các cách lấy thread dump:
  - Từ trang Windchill Server Status: Monitoring Tools > Cluster-wide Stack Traces (tạo stack trace cho mọi server manager và method server trên mọi node trong cluster); hoặc liên kết Method Server.
  - Dùng tiện ích ClusterStacks, chuyển output ra file text: `windchill wt.util.jmx.GetClusterStacks > cluster_stacks.txt`
  - Dùng JMX client như JConsole hoặc VisualVM.
  - Dùng lệnh Java chuẩn.
  - Dùng lệnh hệ điều hành.

### [12] Exercise 2: Generate Java Thread Dump for Windchill
- Tình huống: người dùng thấy Windchill chậm hơn mong đợi; bạn là sysadmin, lấy thread dump để tìm thread gây block.
- Task 1: Capture Full Thread Stack cho Method Server và Server Manager
  1. Trên Windows Taskbar, bấm biểu tượng Windchill Shell.
  2. Gõ `windchill wt.util.jmx.SMJconsole`, Enter để mở JConsole nối tới Windchill Server Manager.
  3. Bấm Insecure connection (cần vì VM kết nối không mã hóa).
  4. Chọn tab MBeans.
  5. Cây bên trái: com.ptc > Dumper > Operations (dumper của Windchill Server Manager).
  6. Bên phải bấm dumpFullStackTraceToFile. Mặc định lưu ở [WindchillHome]/logs/ServerManager-stack.log. Bấm OK.
  7. Bên trái: com.ptc > MethodServers > MethodServer.[processID] > com.ptc > Dumper > Operations (dumper của foreground Method Server).
  8. Bấm dumpFullStackTraceToFile. Mặc định lưu ở [Windchill Home]/logs/MethodServer-stack.log. Bấm OK.
  9. Đóng JConsole và Windchill Shell.
- Task 2: Xem các file stack trace
  1. Trong File Explorer vào `D:\ptc\Windchill_13.1\Windchill\logs`.
  2. Sort theo Date Modified nếu cần; hai file stack log nằm đầu.
  3. Mở MethodServer-XXX-stack-1.log và ServerManager-XXX-stack-1.log bằng Notepad++.
  4. Xem trạng thái thread. Server Manager có các tiến trình MethodServerMonitor và WTPropertiesWatcher, quan trọng để start Windchill và Method Server.
- Cách khác (Additional information): Site > Utilities > Server Status; bấm hyperlink method server (vd. MethodServer.###); cuộn tới Table of Contents, bấm liên kết Dumper; kiểm tra có Deadlock threads không.

### [13] Set the Windchill Cache Sizes
- Cache là thành phần phần cứng/phần mềm lưu dữ liệu để phục vụ nhanh các yêu cầu sau; càng nhiều request được phục vụ từ cache, hệ thống càng nhanh.
- Các cache dữ liệu Windchill nên đủ lớn để tránh query database lặp lại. Một số cache có báo cáo định kỳ số cache hit và cache miss. Cache hit: dữ liệu tìm thấy trong cache; cache miss: không thấy. Tỉ lệ miss/hit cao thường nghĩa là cache quá nhỏ.
- Dùng Windchill Configuration Assistant để đặt cache size. Một số cài đặt trong wt.properties (kèm mặc định):

| Property | Ý nghĩa | Mặc định |
|---|---|---|
| wt.admin.cache.maxDomains | Số AdministrativeDomains cache trong method server | 2000 |
| wt.cache.size.AclCache | Số policy-based access control list có thể cache | 200 |
| wt.cache.size.IndexListCache | Số index list có thể cache | 200 |
| wt.cache.size.NotificationListCache | Số notification list có thể cache | 200 |
| wt.cache.size.WTPrincipalCache | Số principal (user và group) có thể cache | 5000 |
| wt.cache.size.SessionCache | Số client session có authentication info được cache | 500 |
| wt.cache.size.TeamTemplateCache | Số TeamTemplate object có thể cache | 200 |
| wt.cache.size.ReferenceCache | Số object reference được cache (nhiều kiểu dữ liệu dùng chung) | 200 |
| wt.cache.size.PagingSessionCache | Số paged database query đang mở; nên dựa vào số active user đỉnh dự kiến (như wt.cache.size.SessionCache) | 100 |
| wt.cache.size.WTCalendarCache | Số WTCalendar entry cache trong method server; ảnh hưởng đáng kể hiệu năng, nhất là production và site chạy Windchill ProjectLink | 100 |

### [14] Set the Database Properties
- Có thể dùng Windchill Configuration Assistant để cập nhật các database property cho hiệu năng.
- JDBC statement cache: tập hợp kích thước cố định các prepared JDBC statement tái sử dụng. Trước khi chạy hầu hết SQL, Windchill kiểm tra statement đã có trong JDBC cache chưa. Tạo JDBC statement tốn nhiều overhead nên hiệu quả cache này ảnh hưởng lớn đến hiệu năng; có thể giám sát với overhead không đáng kể.
- Property trong db.properties để tune JDBC statement cache:
  - wt.pom.statementCacheSize: số statement được cache mà mỗi database connection giữ. Mặc định 50.
  - wt.pom.cachedStatementReuseLimit: số lần mỗi cached statement được thực thi trước khi bị loại khỏi cache. Mặc định 50.
  - wt.pom.maxIdleStatementCaches: giảm thiểu việc dùng heap của cached JDBC statement.
- Property điều khiển kết nối method server - database:
  - wt.pom.minDbConnections: số connection tối thiểu mỗi method server giữ mở. Mặc định 5.
  - wt.pom.maxDbConnections: số connection tối đa mỗi method server giữ mở. Mặc định 15.

### [15] Limit the Search Results
- Lý do: một query có thể trả hàng trăm nghìn đến hàng triệu dòng, ảnh hưởng database; method server phải giữ toàn bộ kết quả trong bộ nhớ, gây vấn đề memory và garbage collection; có thể phải xử lý thêm result set (tốn CPU). Rất khuyến nghị đặt giới hạn trên production để một transaction không gây mất ổn định ảnh hưởng mọi user.
- Các property:
  - com.ptc.windchill.search.queryLimit: đặt thấp hơn có thể cải thiện hiệu năng nhưng một số kết quả có thể bị thiếu. Mặc định 5000. Để hiển thị đủ kết quả thì tăng giá trị này.
  - wt.pom.paging.snapshotQueryLimit: ảnh hưởng mọi query dùng paging. Khi query dùng paging, Windchill tạm lưu kết quả trong database bằng bảng PageResults, rồi lấy từng tập con (page) khi cần (vd. xem folder rất lớn, mỗi lần hiện một trang). Thường khuyến nghị đặt thấp hơn wt.pom.queryLimit.
  - wt.pom.queryLimit: ảnh hưởng gần như mọi database query; giới hạn số dòng trong mọi result set. Mặc định -1 = không giới hạn. Nên đặt giá trị đủ lớn cho mọi kích thước result set thực tế (vd. 20,000). Khi vượt giới hạn, Windchill trả result set bị cắt cụt cho caller (bọc trong một Exception).
- Thứ tự ưu tiên:
  - com.ptc.windchill.search.queryLimit ghi đè giá trị của wt.pom.paging.snapshotQueryLimit.
  - Search bị giới hạn bởi wt.pom.paging.snapshotQueryLimit nếu com.ptc.windchill.search.queryLimit là -1 hoặc không định nghĩa.
  - Search bị giới hạn bởi wt.pom.queryLimit nếu cả wt.pom.paging.snapshotQueryLimit và com.ptc.windchill.search.queryLimit đều không đặt.
- Nếu kết quả bị giới hạn, một pop-up hiện thông báo kết quả tìm kiếm không đầy đủ.

### [16] Exercise 3: View Windchill Cache Statistics
- Task 1:
  1. Mở Windchill Shell, gõ `windchill wt.util.jmx.SMJconsole`.
  2. Bấm Insecure connection.
  3. Tab MBeans.
  4. Cây trái: com.ptc > MethodServers > MethodServer.[processID] > com.ptc > Monitors > Caches > wt.access.AclCache > Attributes (thuộc tính của access control list cache của Method Server chính).
  5. Xem CacheHits và CacheMisses. Quá nhiều miss làm giảm hiệu năng vì kiểm soát truy cập được áp dụng ở gần như mọi thao tác Windchill.
  6. Ghi nhận cache size là 296. Số lớn hơn ít miss hơn nhưng tốn nhiều bộ nhớ hệ thống.
  7. Đóng JConsole và Windchill Shell.
- Cách khác: MBean dumps (báo cáo HTML về mọi cache) từ Server Status: đăng nhập site admin; Site > Utilities > Server Status; bấm hyperlink method server (vd. MethodServer.###); MBean dump hiển thị dạng HTML; cuộn tới mục Monitor > Caches; bấm hyperlink từng cache (vd. AclCache) hoặc cuộn xem báo cáo tổng hợp kích thước mọi cache.

### [17] Optimize Java Garbage Collection
- Garbage collection (GC) là quá trình Java tự động quản lý bộ nhớ: object tạo trên heap; object không còn cần thì garbage collector tìm và xóa để giải phóng bộ nhớ.
- GC loại bỏ memory leak và các vấn đề bộ nhớ liên quan, nhưng có thể gây vấn đề hiệu năng, nên cần tối ưu.
- Garbage collector phải tạm dừng (suspend) ứng dụng để bảo đảm tính toàn vẹn cây object. Càng nhiều live object thì dừng càng lâu, ảnh hưởng trực tiếp response time và throughput. Collector mặc định của JVM dùng nhiều CPU và chạy song song thread để giảm pause time của full GC. Thread Windchill vẫn bị dừng hoàn toàn nhưng GC xong trong thời gian ngắn hơn nhiều.
- Windchill dùng nhiều JVM trên một hệ thống. Tối ưu số thread mỗi JVM dùng trong full GC giảm tranh chấp bộ xử lý và overhead GC.
- WCA cho đặt số parallel thread cho GC. Công thức: số GC thread = CPU cores / Number of JVMs.
- Ví dụ: 24 CPU cores; 5 JVM (server manager, ba method server, một background method server): 24/5 = 4.8, bỏ phần thập phân thành 4.
- Hai điều kiện: nếu kết quả lớn hơn 8 thì dùng 8; nếu nhỏ hơn 1 thì dùng 1.

### [18] Knowledge check (QUIZ)
(Nguồn: không có answer key.)
- Q1: True or false? Maximum heap size regulates the total amount of memory used by a Java VM. Lựa chọn: True / False.
  - Đáp án suy từ nội dung bài: True, căn cứ [10] ("Maximum heap size regulates the total amount of memory used by a VM").

### [19] Windchill Configuration Assistant (WCA)
- WCA khảo sát thông tin tài nguyên hệ thống của server cài Windchill, tính giá trị khuyến nghị cho property Windchill để tận dụng tối đa bộ nhớ và CPU; cũng có thể khuyến nghị thay đổi cấu hình cho Tomcat servlet engine.
- PTC Solution Installer (PSI) cài WCA và chạy nó sau khi nạp base data; lần chạy đầu thiết lập giá trị ban đầu dựa trên bộ nhớ và CPU, gồm:
  - Phần trăm bộ nhớ cấp cho method server heap và server manager heap.
  - Số foreground method server.
  - Số background method server.
  - Heap sizes.
  - Cache sizes.
- Các hoạt động khi chạy WCA:
  - Chỉ tính giá trị khuyến nghị cho property Windchill và tùy chọn cấu hình Apache/Tomcat.
  - Tính rồi propagate (áp dụng) giá trị mà không cần tương tác.
  - Tính và hiển thị giá trị khuyến nghị để chấp nhận hoặc chỉ định giá trị khác (chế độ interactive; dùng khi chỉ tính hoặc khi tính và propagate).
  - Khôi phục giá trị gốc trước khi assistant propagate.
- WCA truy cập thông tin server và các file property/cấu hình trong môi trường Windchill đã cài.
- Lưu ý: WCA không truy cập hay thay đổi tham số tuning riêng của database.
- Để kết quả tốt nhất PTC khuyến nghị reboot hệ thống trước khi chạy: xóa OS buffers và Windchill caches để tính chính xác lượng RAM trống. Sau reboot chỉ restart database và các sản phẩm bên thứ ba không liên quan Windchill vốn thường chạy trên Windchill server.
- Lưu ý: dùng switch -projecthelp để xem mô tả chung các main target.

### [20] WCA Affected Files
- WCA có thể khuyến nghị đổi giá trị trong các property file: wt.properties, db.properties, service.properties.
- Ngoài ra có thể cập nhật methodServerMBeanConfig.xml và serverManagerMBeanConfig.xml trong thư mục codebase/WEB-INF (chứa property cho các JMX MBean của method server và server manager).
- Tiện ích xconfmanager không quản lý các giá trị do WCA đặt. Sau khi propagate, phải chạy lại WCA để thay đổi tiếp. Giá trị đặt qua WCA ghi đè mọi thay đổi bằng xconfmanager.
- File Tomcat: TOMCAT_HOME/config.properties. Giá trị khuyến nghị của property mode trong file này được dùng khi assistant chạy ant command trên file Tomcat config.xml tương ứng. Target config.xml của Tomcat sửa file TOMCAT_HOME/conf/web.xml.
- WCA dùng file windchillconfigurator.xconf trong <Windchill>/utilities/wca/conf để lưu thay đổi property. Khi cài WCA, phần tử ConfigurationRef (liên kết windchillconfigurator.xconf với site.xconf) được thêm vào site.xconf.

### [21] WCA Command Syntax
- Cú pháp: `ant –f WindchillConfigAssistant.xml [target] -Dinteractive=false -Dpropagate=true -D[Property]=[Value]`
- Thực thi target chỉ định, tùy chọn tắt interactive mode, propagate thay đổi, và ghi đè giá trị property cụ thể.
- Có thể chỉ định một hoặc nhiều -D[Property]=[Value] để dùng thay giá trị mặc định của assistant. Bộ mặc định lưu ở Windchill/utilities/wca/Configurator.properties.
- Mặc định chạy interactive mode: user được nhắc chấp nhận/ghi đè giá trị tính bởi từng internal target. Chạy unattended: thêm -Dinteractive=false; assistant dùng giá trị tính được như thể user đã chấp nhận.

### [22] Calculate Recommended Values
- Target tính giá trị khuyến nghị và ghi vào các intermediate property file:
  - configure: cấu hình Windchill và Tomcat.
  - configureWindchill: chỉ Windchill.
  - configureTomcat: chỉ Tomcat.
- Chạy configureTomcat bảo đảm chế độ JSP compilation của Tomcat là prod (giảm tần suất biên dịch JSP). Giá trị còn lại là dev, dùng trên hệ development.
- Cặp name/value đã cập nhật được lưu trong windchillconfigurator.xconf tại Windchill_Home/utilities/wca/conf/windchill (đúng như nguồn ghi ở bài này; bài [20] ghi <Windchill>/utilities/wca/conf).

### [23] Propagate Values from Intermediate Properties Files
- WCA có tùy chọn gọi xconfmanager để propagate mọi giá trị đã tính tới các property file phù hợp. Mặc định WCA không propagate.
- Sau khi chạy WCA, propagate giá trị trong windchillconfigurator.xconf theo ba cách:
  1. Standalone execution of xconfmanager: tự báo xconfmanager propagate, vd. `xconfmanager -p`
  2. Manual execution of ant target: báo WindchillConfigAssistant gọi xconfmanager; dùng các target propagate, propagateWindchill, propagateApache, propagateTomcat. Vd. `ant -f WindchillConfigAssistant propagateWindchill`
  3. Automatic Propagation: ghi đè property propagate trên command line. Vd. `ant -f WindchillConfigAssistant configureWindchill -Dpropagate=true`
- Note: interactive mode có thể không phù hợp thực tế, nhất là khi chỉ đổi vài giá trị. Có thể sửa trực tiếp file WindchillConfigurator.xconf rồi chạy lệnh xconfmanager -f (nguồn viết "xcomfmanager -f", có vẻ là lỗi chính tả) để propagate; đọc file XML dễ hơn dùng interactive mode.

### [24] Roll Back the Configuration Changes
- Target rollback:
  - restoreWindchill: hoàn tác thay đổi của lần chạy configureWindchill gần nhất.
  - restoreTomcat: hoàn tác thay đổi của lần chạy configureTomcat, dùng giá trị lưu trong backup file.
  - restore: hoàn tác mọi thay đổi với Windchill, Apache và Tomcat.
- Mỗi lần chạy target tính giá trị khuyến nghị, assistant tạo một backup file riêng; khi restore dùng backup file mới nhất. Trước khi chạy target rollback, bảo đảm backup file mới nhất có giá trị bạn muốn dùng.

### [25] Determine the Number of Method Servers
- Số method server dựa trên số CPU core của host. Tỉ lệ CPU/method server nằm trong Configurator.properties (đọc mỗi lần chạy WCA), thư mục Windchill\utilities\wca.
- Mặc định WCA cấu hình bốn method server cho hệ thống 12 CPU core: `methodServersPerCpu.12=4`

### [26] Exercise 4: Set Memory and Cache Using WCA
- Vai trò sysadmin chạy WCA để: cấp phát bộ nhớ cho Windchill servers; đặt cache size; đặt database properties. Điều kiện đầu: mọi Windchill services đã start.
- Task 1: Modify the Windchill Properties using WCA
  1. Mở Windchill Shell; gõ `windchill stop` (dừng server manager và method server).
  2. `cd D:\ptc\Windchill_13.1\Windchill\utilities\wca`
  3. `ant -f WindchillConfigAssistant.xml configureWindchill -DPropagate=true` (interactive mặc định, propagate đồng thời; nguồn viết -DPropagate với chữ P hoa, trong khi [21]/[23] ghi -Dpropagate).
  4. Enter chấp nhận installpds là Oracle database owner mặc định; Enter chấp nhận installpds là password mặc định.
  5. Chấp nhận mặc định (Enter) cho:
     - Percent of Physical memory to reserve for Operating System [20]
     - Allocate Windchill Memory region from total or free physical memory ([free], total)
     - Enter % of free RAM to allocate to Windchill: [80]
     - Enter % of Windchill Memory to allocate to ServerManager Heap: [10]
     - Enter number of MethodServers to configure (current=1): [3]
     - Enter MethodServer max heap size (MB)
     - Enter MethodServer initial heap size (MB)
     - Do you want to configure a BackgroundMethodServer (y/n)?
  6. Tại prompt Enter MethodServer parallel GC threads, gõ 2 rồi Enter (nếu mặc định đã là 2 thì chỉ cần Enter).
  7. Chấp nhận mặc định: Enter ServerManager max heap size (MB); Enter ServerManager initial heap size (MB); Enter ServerManager parallel GC threads; Do you want to enable authenticated (non-SSL) remote JMX access (y/n)?; Do you want to enable anonymous remote JMX access (y/n)?
  8. Cache size:
     - Set PolicyAcl Cache Size: chấp nhận mặc định (bài trước thấy acl cache size là 296 nên WCA chỉnh nhẹ).
     - Set RemoteObjectInfo Cache Size: mặc định.
     - Set ContainerTeam Cache Size: 200.
     - Set WTContainer Cache Size: 200.
     - Set WTPrincipal Cache Size: 6000.
     - Estimated peak number of active users: 25.
     - Session Cache Size: mặc định; RoleAccess Cache Size: 15000; Preference Cache Size: mặc định; AdministrativeDomain Cache Size: tối đa, 2000; PagingSession Cache Size: mặc định; IBADefinition, EnumerationDefinitionCache, LWCStructEnumAttTemplate, LWCTypeDefinition, FvVault, IndexPolicyList Cache Size: mặc định.
  9. Database properties (mặc định):
     - Maximum number of database connections each MethodServer may open simultaneously: [15]
     - Minimum number of database connections each MethodServer may open simultaneously: [5]
     - Statement Cache Size: [50]
     - PreparedStatement rowPretch count: [20]
     - Refresh Cache Size: [300]
  10. Maximum row count to be processed in a paged query: gõ 5000 (đặt wt.pom.paging.snapshotQueryLimit). Search queryLimit: Enter mặc định. "Search global wt.pom.queryLimit (recommended: 200000~300000) [200000]": Enter mặc định.
  11. Chấp nhận mặc định: Bind optimization cardinality: [-1]; Use InClause use Bind optimization: [true]; Database connection hard limit (includes pooled and nonpooled): [25].
  12. "Do you want to remove the xterm/cmd terminal windows" (thuộc tính doRemove TerminalWindow): Enter mặc định.
  13. GCBaiter (mặc định): "Do you want to enable automatic termination of requests to avoid OutOfMemory (y/n)?"; "Minimum percentage of heap available: [5]".
  14. Email cho JMX administrators: wc-mail@ptc-training.ptc.com.
  15. WCA báo cấu hình thành công. Gõ `windchill start` để start servers và áp dụng thay đổi; đóng Windchill Shell; double-click WindchillClient; chờ Windchill sẵn sàng.

### [27] Knowledge Check (QUIZ)
(Nguồn: không có answer key.)
- Q1 [multi-select]: You can use Windchill Configuration Assistant (WCA) to set which of the following properties? Lựa chọn: Memory allocation / Heap sizes / Cache sizes / Database indexes.
  - Đáp án suy từ nội dung bài: Memory allocation, Heap sizes, Cache sizes, căn cứ [19] và [26]. Database indexes không được nhắc; [19] nói WCA không đổi tham số tuning riêng của database (nên không chọn).

### [28] Clean the Windchill System Cache
- Trên production server có thể cần làm rỗng cache của các thành phần Windchill và hệ điều hành host.
- Cần dọn cache khi: sau update/upgrade Windchill; sau khi sửa cấu hình Info*Engine; khi JSP bị sửa do customization; khi PTC Technical Support hoặc tài liệu tham khảo yêu cầu.
- Các cache cần dọn: Tomcat; Info*Engine; Java cache; Temporary files; Temporary Internet files.
- Các bước:
  1. Dừng Windchill services theo thứ tự (nếu là cluster: dừng trên mọi node): Windchill Directory Server, Apache, Windchill.
  2. Xóa các thư mục: `<Windchill Home>\tomcat\instances` và `<Windchill Home>\tasks\codebase\com\infoengine\compiledTasks`.
  3. Xóa Java cache: chạy `<Windchill Home>\Java\jre\bin\javacpl.exe`; bấm Settings dưới Temporary Internet Files; dưới Disk Space bấm Delete Files.
  4. Xóa Windows temporary files: Start > Run; gõ %temp%, OK; xóa nội dung thư mục (vd. C:\Users\<User Name>\AppData\Local\Temp).
  5. Xóa temporary browser files: Start > Run; gõ inetcpl.cpl, OK; dưới Browsing History bấm Delete; chọn mọi checkbox trừ Preserve Favorites website data rồi Delete; tab Content; bấm Clear SSL State.
  6. Purge Principal Cache trong Windchill: start mọi Windchill services; đăng nhập site administrator; Site > Utilities > Participant Administration; menu Actions chọn Purge Participant Cache.
- Lưu ý: các file/thư mục cache đã xóa sẽ được tạo lại nếu Windchill hoặc Tomcat cần.

### [29] Optimize WAN Performance
- Với triển khai Windchill phân tán địa lý, cải thiện hiệu năng WAN bằng:
  - Giảm latency trung bình bằng cách giảm khoảng cách giữa main server và remote site.
  - Áp dụng khuyến nghị tuning riêng cho WAN trên Windchill servers và clients.
  - Triển khai WAN accelerators ở main server và remote site để tăng tốc truyền dữ liệu và giảm nghẽn mạng.
  - Replicate nội dung tới Windchill file servers ở remote site để cải thiện download/upload nội dung.
  - Tăng bandwidth, giảm congestion, giảm latency.
  - Ưu tiên (prioritize) lưu lượng mạng để dữ liệu quan trọng nhất đi qua nhanh nhất.

### [30] WAN Acceleration
- Nhiều khách hàng có sáng kiến triển khai WAN accelerator cho site từ xa; chức năng khác nhau nên không phải sản phẩm nào cũng như nhau. PTC đã test Riverbed và Cisco với kết quả tốt.
- Khuyến nghị của PTC: dùng remote file server cho mọi địa điểm làm CAD data management.
- WAN accelerator giải quyết đáng kể page-to-page response time bằng giảm tác động của WAN lên giao tiếp client-server. Test của PTC: mạng latency 400 ms có thời gian phản hồi ứng dụng tương tự mạng 100 ms latency khi thêm WAN accelerator.
- Note: hiệu năng tốt nhất khi có cả WAN accelerator và Windchill file server trong môi trường WAN.

---

## MODULE 2: Backup and Recovery Overview

### [32] Objectives
- Thảo luận backup và recovery của Windchill; khám phá các loại backup; thực hiện cold backup; phục hồi từ cold backup; thực hiện hot backup; phục hồi từ hot backup.

### [33] Why are backup and recovery important?
- Backup tạo bản sao dữ liệu có thể phục hồi khi dữ liệu chính (primary data) hỏng. Nguyên nhân: lỗi phần cứng/phần mềm, hỏng dữ liệu, sự kiện do con người (tấn công độc hại như virus/malware, xóa nhầm). Bản sao cho phép khôi phục dữ liệu về thời điểm trước để doanh nghiệp phục hồi sau sự cố ngoài kế hoạch.

### [34] Windchill Backup and Recovery
- Windchill lưu các loại dữ liệu trong các primary repository riêng. Primary repository chứa dữ liệu gốc không thể tái tạo nên phải đưa vào kế hoạch backup.
  - Metadata của object (attributes, relationships, versioning info): trong relational database.
  - Dữ liệu user, group, organization và cấu hình hệ thống: trong LDAP directory server.
  - Object có file content riêng (document, CAD object): trong file vaults hoặc dạng Binary Large Objects (BLOBs) trong relational database.
- Primary repositories gồm: Database server; LDAP Server; File Vaults; Remote sites; Cache Vault; Master Vault; Software installation and configuration files; Windchill archive.
- Secondary repositories chứa thông tin được dựng từ primary repository, có thể gồm: Search Engine Indexes; Enterprise System Integration using TIBCO; Remote sites; Replica Vaults.
- Có đưa secondary repository vào backup hay không phụ thuộc một phần vào việc thời gian rebuild so với restore có vượt giới hạn hay không. Ví dụ: replica vault chứa hàng trăm GB truyền qua WAN thì re-replicate có thể mất nhiều giờ hoặc nhiều ngày thay vì restore từ backup.

### [35] Types of Backup
- Cold Backup: backup khi server ở chế độ tắt, không có transaction. Với Windchill: application servers và database server dừng, và Windchill hay ứng dụng khác không sửa directory server.
- Hot Backup: backup khi server vẫn truy cập được. Tùy độ tinh vi của chiến lược, server có thể ở chế độ read only hoặc read-write. Replication và failover là các phương pháp hot backup nâng cao.
- Full Backup: backup đầy đủ toàn bộ tập file chứa thông tin gốc của server.
- Incremental Backup: backup một phần chứa mọi thay đổi trên server kể từ lần backup trước; phải kết hợp với các backup khác để khôi phục toàn bộ server. Còn gọi Differential Backup (theo nguồn).

### [36] Perform a Cold Backup
- Cold backup là dạng backup đơn giản và ổn định nhất: đưa từng thành phần offline, backup file system của từng thành phần, rồi đưa online lại. Vì mọi thành phần đã tắt nên không có transaction nào đang xử lý, gần như không có cơ hội sai lệch đồng bộ giữa các backup image.
- Cần downtime có kế hoạch. Windchill dùng các thành phần platform khác nên tắt trước để giảm khả năng thao tác dở dang để lại trạng thái khác nhau giữa các data repository.
- Các bước cấp cao (kế hoạch thực tế chi tiết hơn, thường tính thêm reporting hoặc search):
  1. Stop the web server.
  2. Stop Windchill.
  3. Stop Oracle.
  4. Stop LDAP Server.
  5. Copy nội dung thư mục home và data repository của các thành phần sang vị trí backup: Windchill Home; Database; LDAP Server; thư mục lưu trữ của Local và remote File Server.
  6. Restart all services.
- Note: khi thay đổi file cấu hình Windchill (như properties files) phải backup file ngay lập tức.

### [37] Recover from a Cold Backup
- Các bước cấp cao:
  1. Stop the web server (nếu đang chạy).
  2. Stop Windchill (nếu đang chạy).
  3. Stop Oracle (nếu đang chạy).
  4. Stop LDAP Server (nếu đang chạy).
  5. Copy các file backup vào thư mục phù hợp.
  6. Restore hoặc Recover các thành phần phù hợp.
  7. Restart the system.
- Khi hệ thống được khôi phục về điểm cold backup, mọi data repository ở cùng trạng thái như lúc tắt, nên đồng bộ và có thể bật hệ thống cho user dùng.

### [38] Perform a Hot Backup
- Quy trình hot backup và restore phải tính đến thay đổi có thể xảy ra trong relational database, LDAP database và vaults (tối thiểu) trong lúc backup đang chạy. Dù chặn user đăng nhập, thao tác nền vẫn có thể đổi dữ liệu, gây khó khi recovery.
- Các bước cấp cao:
  1. Back-up Windchill system installation and configuration files nếu cần: thư mục Windchill và thư mục của Windchill solution installer. Trên Windows cũng backup file solution installer trong [Install User Profile]/AppData/Roaming/PTC/Windchill. Solution installer dùng thư mục update này để tìm bản cài Windchill; thiếu nó sẽ không update được Windchill.
  2. Disable queues và local content caching. (Note: không bắt buộc nhưng giúp giảm khả năng lỗi đồng bộ khi recovery.)
  3. Back-up LDAP Server bằng cách export database.
  4. Back-up Database bằng kỹ thuật hot backup chuẩn của database.
  5. Back-up local vaults: Cache vault; Master vault; Replica vault (nếu có, tùy chọn).
  6. Back-up remote vaults: Cache vault; Master vault; Replica vault (tùy chọn).
  7. Restart queues và local content caching.

### [39] Suspend Background Queues
- Một số site cần tạm dừng một phần hoặc toàn bộ xử lý queue trong lúc backup, chủ yếu để giảm khả năng lệch đồng bộ giữa các thành phần. Ví dụ: bảo đảm danh sách entry của index queue đồng bộ với những gì đã được enterprise search engine index. Với queue chỉ hoạt động trên thông tin nằm hoàn toàn trong relational database, restore sẽ khôi phục entry đồng bộ với dữ liệu.
- Có thể tạm dừng queue bằng Queue Manager trên trang Site Utilities.
- Có thể biên dịch Java code vào thư mục codebase/ext để shutdown/startup background queues theo script. Tham khảo "Windchill Backup and Recovery Execution Featuring NetApp Storage Solutions Technical Brief".

### [40] Knowledge Check (QUIZ)
(Nguồn: không có answer key.)
- Q1 [multi-select]: Which of the following components are the primary repositories of Windchill? Lựa chọn: Database Server / LDAP / Vaults / ESI.
  - Đáp án suy từ nội dung bài: Database Server, LDAP, Vaults, căn cứ [34]. ESI (Enterprise System Integration using TIBCO) thuộc secondary repositories.

---

## MODULE 3: Database Backup and Recovery

### [42] Objectives
- Thảo luận backup/recovery Oracle; khám phá Oracle Enterprise Manager; khảo sát Oracle archive log mode; thảo luận Oracle Flash Recovery Area; backup và restore SQL Server.

### [43] Oracle Backup and Recovery
- Cold backup Oracle: shutdown database và copy database, control và các file khác tới vị trí backup.
- Hot backup: tạo snapshot hợp lệ của database khi đang chạy và user vẫn dùng được. Chụp snapshot file system khi ứng dụng đang chạy có thể không tạo backup hợp lệ, vì thông tin "working" trong bộ nhớ có thể không khớp với dữ liệu trong data file.
- Nếu Oracle chạy ở Archive mode, nên backup archive logs và lý tưởng là ghi trực tiếp lên nhiều thiết bị vật lý để chống lỗi media.

### [44] Oracle Enterprise Manager
- Dùng Oracle Enterprise Manager để cấu hình quy trình backup/recovery.
- Tab Availability hiển thị các liên kết chức năng kiểm soát luồng dữ liệu giữa hoặc ra ngoài các Oracle database: tạo incremental và full backup, import/export database, thực hiện database recovery.
- Có thể dùng chiến lược backup do Oracle đề xuất (Oracle's suggested backup strategy) hoặc tự xây dựng với tùy chọn riêng. Tùy chọn này backup toàn bộ database, theo chu kỳ hằng ngày và hằng tuần.

### [45] Oracle Archive Log Mode
- Oracle ghi mọi hành động trên dữ liệu vào redo logs trước khi áp dụng vào dữ liệu. Khi restore, có thể restore từ cold backup rồi áp dụng thông tin trong redo logs, như một script, để "roll the database forward" tới một thời điểm cụ thể.
- Redo logs có kích thước giới hạn; Oracle ghi đè khi mọi transaction ghi trong đó đã hoàn tất (committed hoặc rolled back). Mặc định Oracle chạy Non-Archive mode nên thông tin này mất.
- Để giữ thông tin redo log cũ (rất quan trọng cho recovery), cấu hình Oracle chạy Archive mode: mỗi redo log được archive trước khi bị đánh dấu có thể ghi đè, bảo đảm có bản ghi đầy đủ mọi hành động trên dữ liệu kể từ lần backup cuối.
- Archive Mode cần thêm dung lượng đĩa cho redo logs, nhưng cho phép recovery vượt quá điểm cold backup cuối. Rất khuyến nghị Archive mode cho production.
- Truy vấn (chạy với user có quyền "sysdba") để xem vị trí archive logs: `SQL> select destination from v$archive_dest;`
- Note: Oracle Configuration Utility (Windchill OCU) cấu hình database với Archive Mode bị tắt (disabled).
- Có thể dùng archived redo logs để: recover database hoàn toàn; cập nhật standby database; lấy thông tin lịch sử database (dùng LogMiner utility).
- Khi database chạy archive log mode, log writer process (LGWR) không thể tái sử dụng (ghi đè) một redo log group cho đến khi nó được archive. Tiến trình nền ARCn tự động hóa archiving khi bật automatic archiving.

### [46] Oracle Flash Recovery Area
- Flash Recovery Area cho thiết lập một vị trí trên đĩa nơi database tạo và quản lý các file liên quan backup/recovery thay bạn. Fast recovery area có thể chứa control files, online redo logs, archived redo logs, flashback logs và RMAN backups.
- Đơn giản hóa quản trị: tự đặt tên file liên quan recovery, giữ chúng chừng nào còn cần cho restore/recovery, và xóa khi không còn cần và cần không gian cho mục đích backup/recovery khác. Rất khuyến nghị dùng; có thể thiết lập như một trong những bước đầu của chiến lược backup.
- Bật fast recovery area bằng hai initialization parameter (không cần shutdown/restart database instance):
  - DB_RECOVERY_FILE_DEST_SIZE: giới hạn đĩa, lượng dung lượng đĩa flash recovery area được dùng. Kích thước tối thiểu nên đủ chứa archive logs chưa copy ra tape. Giá trị này không gồm một số loại disk overhead.
  - DB_RECOVERY_FILE_DEST: đích hợp lệ để tạo Flash Recovery Area; có thể định nghĩa là một thư mục trên file system.

### [47] Back-up and Restore SQL Server
- Áp dụng quy tắc backup/recovery SQL Server chuẩn. Nhưng backup SQL Server không đủ để backup ứng dụng Windchill: quy trình backup phải đồng bộ dữ liệu giữa mọi primary data store.
- Microsoft khuyến nghị dùng Full Recovery Module (nguồn viết "Module"; thường là Full Recovery Model, trong đoạn sau nguồn dùng "full recovery model") cho production database. Mặc định được cấu hình khi dùng Windchill SQL Server Configuration Utility (SCU) cấu hình database lúc cài.
- Ưu điểm: backup được các transaction log file, cho phép restore database về bất kỳ thời điểm nào nằm trong một log backup (point-in-time recovery); có thể dùng chuỗi log backup để roll forward. Để giảm thời gian restore, có thể bổ sung mỗi full backup bằng một chuỗi differential backup của cùng dữ liệu.
- Ví dụ (từ slide; chi tiết hình nằm trong slide): có full database backup Db_1 và hai log backup Log_1, Log_2; sau Log_2 xảy ra mất dữ liệu. Trước khi restore ba backup này, DBA phải backup active log (tail of the log). Sau đó restore Db_1, Log_1, Log_2 không recover database; rồi restore và recover tail-log backup (Tail). Kết quả: database được recover tới thời điểm lỗi, khôi phục toàn bộ dữ liệu.

---

## MODULE 4: Vaults Backup and Recovery

### [49] Objectives
- File vault Windchill dùng một hoặc nhiều thư mục hệ điều hành để lưu content files. Mỗi thư mục không có thư mục con. Content file được đổi tên thành tên băm (hashed) và liên kết với tên gốc qua relational database. Có thể có nhiều file vault trên hệ thống tổ chức logic bằng công cụ Vault Configuration trong tiện ích File Server Administrator hoặc External Storage Administrator.
- Mục tiêu: thảo luận phương pháp backup vault; khám phá best practices backup vault.

### [50] Vaults Backup Methods
- Để backup vault (main hoặc replica) trên file server, phải copy nội dung các thư mục file server dùng tới vị trí backup. Hai cách:
  - Manual: tên file tuần tự và content không bao giờ sửa sau khi upload; thiết lập chiến lược incremental backup rất đơn giản.
  - Automatic: cách hiệu quả nhất để giảm mất dữ liệu là đồng bộ ("mirror") nội dung vault với thiết bị thứ cấp sẵn sàng cho failover. Đồng bộ qua các công cụ chuẩn như UNISON, RSYNC và asynchronous SAN replication. Nếu thiết bị chính hỏng media, chuyển mount sang thiết bị phụ với ít hoặc không mất dữ liệu.
- Windchill có thể cấu hình mount song song cả hai thiết bị nhưng cấu hình này chưa được test và không khuyến nghị. Để tránh phức tạp về ghi/đọc/khóa file, PTC khuyến nghị Windchill chỉ truy cập trực tiếp một thiết bị trong môi trường đồng bộ.

### [51] Mirror the Local Cache Vault
- Khi định nghĩa mount liên kết host và folder trên File Server site chứa local cache vault, có thể tạo backup để chống mất dữ liệu. Gắn mỗi writable local cache vault folder với một backup storage location mirror nó bằng cách chỉ định mount path của folder và backup storage location trong cùng một entry. Nếu mất dữ liệu ở readable folder, copy từ backup storage location về.
- Khi mirror local cache vault, chỉ định hai path, cách nhau bằng dấu chấm phẩy (semicolon), tới các folder khác nhau trong trường Path. Path đầu: folder được ghi/đọc trong điều kiện bình thường. Path thứ hai: dùng để mirror nội dung.
- Có thể lên lịch replication nội dung từ local cache vault sang main vault. Nếu không lên lịch, dữ liệu được copy sang main site khi có request dữ liệu tới main site.

### [52] Rebuild Replica Vaults
- Replica vault thường không được backup. Tuy nhiên hoạt động rebuild nên thực hiện khi hệ thống ở mức hoạt động thấp nhất. Dùng tiện ích Vault Configuration của File Server Administration để reset replication tới các replica vault chọn.

### [53] Vault Backup and Recovery Best Practices
- Identify the vault mounting information.
- Khi object bị xóa trong Windchill, file vault vẫn còn trong thư mục OS dù tham chiếu database đã bị xóa. Admin nên thường xuyên dùng lệnh Remove unreferenced file trong công cụ Vault Configuration để dọn file cũ. Tùy lần chạy cuối, có thể có file thừa trong vault khi Backup và Recovery.
- Khi recovery, file thừa nên được di chuyển (moved), không xóa, để xác nhận nguồn gốc trước khi xóa vĩnh viễn. Tiện ích WContentVerify có thể kiểm tra vault có content đúng không.
- Vault được đặt read only trong lúc backup.

### [54] Generate Vault Backup Information
- File Server Administrator cho tạo thông tin xác định mọi thông tin mount của vault, lưu trong file MountInfo.log trong thư mục logs của Windchill. Sau khi xác định thư mục vật lý của vault và vị trí, thực hiện backup file system đơn giản.
- Content cache vault có thể có file upload cục bộ chưa copy sang main server. Xác định thư mục vật lý của content cache rồi backup; bảo đảm vault read only trong lúc backup.
- Có thể chạy tiện ích dòng lệnh CCS_BackupFilesList để tạo danh sách file cần copy sang main server: `windchill -cp <path to codebase> wt.fv.uploadtocache.CCS_BackupFilesList`
- Thông tin lưu trong log: `<Windchill>\logs\ccs_backup_<timestamp>.log`

### [55] The WContentVerify Tool
- WContentVerify là ứng dụng Java dòng lệnh dùng để kiểm tra thông tin trong vault nhất quán với metadata trong database. Ví dụ kiểm tra: thiếu thư mục vault; metadata hợp lệ trong database tham chiếu content không tồn tại trong vault; sai khác giữa kích thước file thực tế và kích thước kỳ vọng (theo metadata).
- Chạy bằng lệnh `wt.fv.tools.WContentVerify` từ Windchill shell (đúng lệnh trong bài tập: `windchill wt.fv.tools.WContentVerify`).
- Output dạng XML; có thể cấu hình gửi kết quả tới một hoặc nhiều người nhận qua email, ngoài việc ghi ra command line. Output chứa chi tiết business object liên quan content file thiếu/hỏng.
- Xem mọi tùy chọn: chạy lệnh với flag –usage.

### [56] Exercise 5: Identify the Vault Mounting Information
- Vai trò sysadmin kiểm tra: thông tin mounting; dữ liệu vault nhất quán với metadata; nghiên cứu và giải quyết một vấn đề vaulting. Điều kiện đầu: mọi Windchill services đã start.
- Task 1: Identify the Vault Mounting Information
  1. Xác nhận Windchill đang chạy; đăng nhập site admin (wcadmin/wcadmin).
  2. Site > Utilities > File Server Administration.
  3. Bấm liên kết Vault Configuration.
  4. Chọn Sites > main > Main Vaults > vault002 ở panel trái.
  5. Menu bar File > Generate Backup Info.
  6. File Mountinfo.log được tạo trong thư mục log của Windchill.
  7. Mở `D:\ptc\Windchill_13.1\Windchill\logs\Mountinfo.log` bằng Notepad++: danh sách mọi thư mục vật lý chứa content file của vault002.
- Task 2: Verify the Vault Content
  1. Mở Windchill Shell.
  2. Gõ `windchill wt.fv.tools.WContentVerify`, Enter.
  3. File ContentCheck_XXXX_XXXX.xml được tạo trong thư mục log Windchill.
  4. Ở cửa sổ authentication, đăng nhập wcadmin/wcadmin.
  5. Mở `D:\ptc\Windchill_13.1\Windchill\logs\ContentCheck_XXXX_XXXX.xml` bằng Notepad++.
  6. Xem log: vault002 có một file size mismatch.
  7. Tìm thẻ <Document> có <name>housing_front_220_ct.prt</name>. Chi tiết document: là EPMDocument; tên housing_front_220_ct.prt; version B.1; sửa lần cuối bởi Mike Jones. Chi tiết content file: ở vault002; tên file 000000000017e4; nằm ở D:\ExtStorage\folder002_Folder1; có bản copy dạng BLOB trong bảng StreamData của database Windchill.

### [57] Read Only Mode for Vaults
- File server có thể đặt read only, hữu ích nếu lo xung đột truy cập file đồng thời giữa Windchill và công cụ backup; có thể không cần thiết tùy cấu hình. Cách đặt: Vault Configuration utility, chọn vault, Object > Update, chọn checkbox Read Only, bấm OK.
- Đặt local vault Read Only khiến content lẽ ra được vault sẽ lưu vào BLOBS. Có thể đẩy các content này ra vault sau backup bằng cách đặt vault lại chế độ bình thường và chạy revaulting operation.
- Không cần để vault Read Only suốt thời gian database backup để có system backup nhất quán. Làm vậy khiến mọi content bị ghi vào redo logs (vd. Oracle) trong khi database backup chạy, ảnh hưởng thời gian recovery hệ thống.
- Đặt remote cache hoặc master vault Read Only khiến content được upload thẳng lên master site thay vì lên replica. Sau này có thể re-replicate sau backup; tuy nhiên nên chạy replication job sau backup để chắc mọi content phù hợp có trên remote file server.
- Note: nếu replication job đang chạy khi vault được đặt Read Only, job thất bại và thử chạy lại sau.

### [58] Knowledge Check (QUIZ)
(Nguồn: không có answer key.)
- Q1: True or false? The WContentVerify utility can be used to verify that the vaults' information is consistent with the metadata in the database. Lựa chọn: True / False.
  - Đáp án suy từ nội dung bài: True, căn cứ [55].

---

## MODULE 5: Back-up and Restore LDAP Data

### [60] Objectives
- Backup/restore LDAP bằng command line utility; bằng Control Panel; bằng tùy chọn Import and Export.
- Module này chỉ mang tính minh họa (illustrative only). Windchill Directory Server không còn đi kèm Windchill; VM dùng LDAP Server tên OpenDJ, rất giống Windchill Directory Server nên nhiều thao tác vẫn dùng được. Mỗi triển khai tự chịu trách nhiệm chọn, triển khai và hiểu hệ quả của LDAP Server mình chọn.

### [61] LDAP Server Overview
- Dữ liệu trong LDAP server quan trọng với hoạt động của Windchill. Mọi dữ liệu đều có thể mất do hỏng đĩa, xóa/sửa nhầm, lỗi bảo mật, lỗi phần mềm,... PTC khuyến nghị backup directory data thường xuyên và sau các sự kiện quan trọng như cài mới hoặc upgrade.
- LDAP Server tổ chức dữ liệu thành backends. Các backend phải backup: config, schema, tasks, userRoot. Config, schema, tasks là kho dữ liệu quản trị; userRoot đại diện kho dữ liệu Windchill. Nên backup tất cả backend để đầy đủ nhưng userRoot quan trọng nhất.
- Ba cách backup LDAP directory data: command-line utility; Control panel; Import and Export option.

### [62] Back-up LDAP Data Using the Backup Command
- LDAP Server có tiện ích dòng lệnh backup hiệu quả; chạy ngay hoặc lên lịch như một task. Chỉ định backend cần backup hoặc backup tất cả; PTC khuyến nghị backup tất cả.
- Lệnh backup nằm trong: `D:\ptc\Windchill\WindchillDS\bat`
- Full backup mọi backend: `backup --backupAll --compress –-backupDirectory D:\backups\WindchillDS`
- Incremental backup mọi backend: `backup –-incremental --backupAll –compress --backupDirectory D:\backups\WindchillDS`
- Tiện ích ghi backup vào thư mục chỉ định và tạo file backup.info chứa chi tiết về backup.

### [63] Restore LDAP Data Using the Restore Command
- Dùng tiện ích restore; chỉ restore được một backend mỗi lần. Directory server phải dừng trước khi restore, trừ khi lên lịch restore task.
  1. Dừng server nếu đang chạy.
  2. Tùy chọn: xem thông tin backup bằng lệnh restore với tùy chọn --listBackups.
  3. Restore backend.
  4. Lặp lại restore cho các backend khác (config, schema, tasks).
- Restore từ incremental backup:
  1. Restore full backup cuối cùng bằng lệnh restore; mỗi backend phải restore riêng.
  2. Restore từng incremental backup bằng lệnh restore, bắt đầu từ full backup cuối.

### [64] Back-up LDAP Using Control Panel
1. Start LDAP Server control panel.
2. Chọn và mở rộng node Directory Data.
3. Chọn Backup.
4. Chỉ định tham số backup; dùng tham số mặc định cho full backup.
- PTC khuyến nghị mỗi site định nghĩa quy trình backup chính thức: tần suất, loại backup (full hay incremental), nơi lưu backup.

### [65] Exercise 6: Back-up LDAP Directory Data
- Điều kiện đầu: mọi Windchill services đã start.
- Task 1: Use Control Panel to Create a Backup
  1. File Explorer vào `D:\ptc\Windchill_13.1\WindchillDS\bat`.
  2. Double-click control-panel.bat để mở Windchill Directory Server Control Panel (có thể dùng ứng dụng khác; mọi LDAP browser v3 chuẩn đều được).
  3. Bind DN: cn=Manager. Password: admin, bấm OK (credentials quản trị của directory server training).
  4. Ở OpenDJ Server Control Panel, chọn lệnh Backup.
  5. Chọn checkbox All Backends để backup mọi backend (mặc định chỉ backup userRoot).
  6. Mục Backup Type, bảo đảm chọn Full Backup.
  7. Xác nhận Backup Path mặc định là D:\ptc\Windchill_13.1\WindchillDS\bak.
  8. Xác nhận backup Options là Launch now.
  9. Bấm OK để bắt đầu; chờ hoàn tất.
  10. Tùy chọn: mở rộng Details để xem log export và cú pháp lệnh chạy backup từ command line. Bấm Close ở cửa sổ xác nhận.
- Task 2: Verify the Backup File
  1. File Explorer vào `D:\ptc\Windchill_13.1\WindchillDS\bak`.
  2. Xác nhận các thư mục backup backend schema, tasks và userRoot được tạo.
  3. Mở thư mục backend userRoot, xác nhận file backup-userRoot-XXXX được tạo.

### [66] Restore LDAP Using Control Panel
1. Start LDAP Server control panel.
2. Chọn và mở rộng node Directory Data.
3. Chọn Restore.
4. Chỉ định backup cần restore: chọn từ danh sách backup có sẵn hoặc browse tìm.
- Note: tùy chọn Verify Backup bảo đảm tính toàn vẹn của backup đã chỉ định nhưng không bắt buộc; nếu verify trước khi restore, quá trình có thể mất khá lâu.

### [67] Export LDAP Data
- Cho backup dài hạn, PTC khuyến nghị thêm LDIF export định kỳ. Lý do: LDIF là định dạng text không phụ thuộc phiên bản (version-independent), còn backup của LDAP Server là binary và phụ thuộc phiên bản (version-dependent).
1. Mở LDAP Server control panel.
2. Chọn và mở rộng node Directory Data.
3. Chọn Export LDIF.
4. Chỉ định file LDIF và các tùy chọn export nếu cần.
5. Bấm OK.
- Note: cũng có thể dùng lệnh export-ldif.

### [68] Import LDAP Data
1. Mở LDAP Server control panel.
2. Chọn và mở rộng node Directory Data.
3. Chọn Import LDIF.
4. Nhập giá trị cho các trường chỉ định file LDIF và tùy chọn import.
5. Bấm OK.
- Cũng có thể dùng lệnh import-ldif để import dữ liệu vào directory server từ file LDIF.

---

## MODULE: Conclusion

### [70] Summary
- Hoàn thành khóa "Windchill: Create Backups and Tuning". Kỹ năng chính: Tune Windchill Server (heap sizes, cache sizes, tối ưu Java garbage collection); Backup Strategies (cold và hot backup và cách thực hiện); LDAP Data Management (backup/restore LDAP bằng command line và control panel); Performance Monitoring (capture Java thread dump, phân tích số liệu hiệu năng); Utilize Windchill Configuration Assistant (chỉnh memory allocation và cache sizes).

---

## Bảng thuật ngữ Anh–Việt

| English | Tiếng Việt |
|---|---|
| tuning | tinh chỉnh hiệu năng |
| throughput | thông lượng |
| monolithic configuration | cấu hình nguyên khối |
| multi-tiered configuration | cấu hình nhiều tầng |
| cluster | cụm máy chủ |
| work unit | đơn vị công việc (HTTP request hoặc RMI method call) |
| Java heap | bộ nhớ heap Java |
| Method Server / Background Method Server / Server Manager | (giữ nguyên) |
| thread dump / stack trace | bản chụp thread / dấu vết stack |
| deadlock | khóa chết |
| cache hit / cache miss | trúng cache / trượt cache |
| JDBC statement cache | bộ nhớ đệm câu lệnh JDBC |
| garbage collection (GC) | thu gom rác |
| Windchill Configuration Assistant (WCA) | Trợ lý cấu hình Windchill |
| propagate | áp dụng/lan truyền giá trị cấu hình |
| interactive / unattended mode | chế độ tương tác / không giám sát |
| roll back / restore | hoàn tác / khôi phục cấu hình |
| cold backup | sao lưu nguội (khi tắt hệ thống) |
| hot backup | sao lưu nóng (khi đang chạy) |
| full backup | sao lưu đầy đủ |
| incremental (differential) backup | sao lưu gia tăng (vi phân) |
| primary / secondary repository | kho dữ liệu chính / phụ |
| BLOB | đối tượng nhị phân lớn |
| redo log | nhật ký làm lại (Oracle) |
| Archive mode / Non-Archive mode | chế độ lưu trữ log / không lưu trữ |
| Flash (fast) Recovery Area | vùng phục hồi nhanh |
| point-in-time recovery | phục hồi về thời điểm |
| tail of the log | phần đuôi của log (active log) |
| file vault | kho tệp (vault) |
| mirror | nhân bản đồng bộ (mirror) |
| replica vault | vault bản sao |
| revaulting | đưa lại nội dung vào vault |
| backend (LDAP) | backend (kho dữ liệu LDAP) |
| LDIF | định dạng text trao đổi dữ liệu LDAP |
| WAN accelerator | thiết bị tăng tốc WAN |

## Lệnh/đường dẫn/property quan trọng

| Mục | Giá trị | Ghi chú | Bài |
|---|---|---|---|
| Heap method server | wt.method.minHeap, wt.method.maxHeap | tổng = n*mx | [10] |
| Heap server manager | wt.manager.minHeap, wt.manager.maxHeap | | [10] |
| Heap background MS | wt.method.bg.minHeap, wt.method.bg.maxHeap | mặc định bằng method server | [10] |
| Số method server start | wt.manager.monitor.start | | [10] |
| Thread dump cluster | `windchill wt.util.jmx.GetClusterStacks > cluster_stacks.txt` | | [11] |
| JConsole tới Server Manager | `windchill wt.util.jmx.SMJconsole` | | [12],[16] |
| Log thread dump | [WindchillHome]/logs/ServerManager-stack.log; MethodServer-stack.log | | [12] |
| Cache properties | wt.admin.cache.maxDomains (2000), wt.cache.size.AclCache (200), IndexListCache (200), NotificationListCache (200), WTPrincipalCache (5000), SessionCache (500), TeamTemplateCache (200), ReferenceCache (200), PagingSessionCache (100), WTCalendarCache (100) | wt.properties | [13] |
| JDBC cache | wt.pom.statementCacheSize (50), wt.pom.cachedStatementReuseLimit (50), wt.pom.maxIdleStatementCaches | db.properties | [14] |
| DB connections | wt.pom.minDbConnections (5), wt.pom.maxDbConnections (15) | mỗi method server | [14] |
| Giới hạn query | com.ptc.windchill.search.queryLimit (5000), wt.pom.paging.snapshotQueryLimit, wt.pom.queryLimit (-1 = không giới hạn) | | [15] |
| Công thức GC thread | CPU cores / Number of JVMs; bỏ phần thập phân; >8 dùng 8; <1 dùng 1 | | [17] |
| WCA | `ant -f WindchillConfigAssistant.xml [target] -Dinteractive=false -Dpropagate=true` | thư mục Windchill\utilities\wca | [21] |
| WCA target tính | configure, configureWindchill, configureTomcat | | [22] |
| WCA target propagate | propagate, propagateWindchill, propagateApache, propagateTomcat; `xconfmanager -p` | | [23] |
| WCA target rollback | restore, restoreWindchill, restoreTomcat | | [24] |
| File WCA | windchillconfigurator.xconf; Configurator.properties; methodServerMBeanConfig.xml; serverManagerMBeanConfig.xml | | [20],[21],[22] |
| Số method server | methodServersPerCpu.12=4 | 12 core -> 4 MS | [25] |
| Dọn cache | <Windchill Home>\tomcat\instances; <Windchill Home>\tasks\codebase\com\infoengine\compiledTasks | | [28] |
| Purge principal cache | Site > Utilities > Participant Administration > Actions > Purge Participant Cache | | [28] |
| Oracle archive log | `SQL> select destination from v$archive_dest;` (sysdba) | | [45] |
| Flash Recovery Area | DB_RECOVERY_FILE_DEST_SIZE, DB_RECOVERY_FILE_DEST | | [46] |
| Vault mount info | File > Generate Backup Info; logs\MountInfo.log | | [54],[56] |
| CCS backup list | `windchill -cp <path to codebase> wt.fv.uploadtocache.CCS_BackupFilesList` -> logs\ccs_backup_<timestamp>.log | | [54] |
| Verify vault | `windchill wt.fv.tools.WContentVerify` (flag –usage); output ContentCheck_XXXX_XXXX.xml | | [55],[56] |
| LDAP backup full | `backup --backupAll --compress –-backupDirectory D:\backups\WindchillDS` | thư mục D:\ptc\Windchill\WindchillDS\bat | [62] |
| LDAP backup incremental | `backup –-incremental --backupAll –compress --backupDirectory D:\backups\WindchillDS` | tạo backup.info | [62] |
| LDAP restore | restore (--listBackups); chỉ 1 backend mỗi lần | server phải dừng | [63] |
| LDAP control panel | D:\ptc\Windchill_13.1\WindchillDS\bat\control-panel.bat; Bind DN cn=Manager; backup path D:\ptc\Windchill_13.1\WindchillDS\bak | | [65] |
| LDIF | export-ldif, import-ldif | | [67],[68] |
| Tài khoản VM | wcadmin/wcadmin; orgadmin/orgadmin; user khác: ptc | | [6] |

## Những điểm dễ nhầm

- Thứ tự ưu tiên giới hạn query: com.ptc.windchill.search.queryLimit > wt.pom.paging.snapshotQueryLimit > wt.pom.queryLimit; wt.pom.paging.snapshotQueryLimit thường đặt thấp hơn wt.pom.queryLimit. wt.pom.queryLimit mặc định -1 (không giới hạn), còn com.ptc.windchill.search.queryLimit mặc định 5000 ([15]).
- WCA không đụng tới tham số database-specific và không quản lý bằng xconfmanager; giá trị WCA ghi đè xconfmanager ([19],[20]).
- WCA mặc định không propagate và mặc định ở interactive mode ([21],[23]).
- Tổng bộ nhớ method server = n*mx; heap chia sẻ giữa method server và Tomcat ([10]).
- Công thức GC thread: bỏ phần thập phân (4.8 thành 4), trần 8, sàn 1 ([17]).
- Cold backup: tắt web server, Windchill, Oracle, LDAP theo thứ tự đó; Windchill tắt trước để tránh trạng thái lệch ([36]). Thứ tự dọn cache: Windchill Directory Server, Apache, Windchill ([28]).
- Hot backup: LDAP backup bằng export database; database dùng kỹ thuật hot backup chuẩn; disable queue/local content caching là không bắt buộc ([38]).
- Primary repositories (Database, LDAP, File Vaults, ...) khác secondary (Search Engine Indexes, ESI/TIBCO, Replica Vaults) ([34]).
- Oracle mặc định Non-Archive mode và Windchill OCU cấu hình Archive Mode disabled, nhưng production được khuyến nghị bật Archive mode ([45]).
- Flash Recovery Area bật bằng hai parameter, không cần restart instance ([46]).
- SQL Server: backup database không đủ cho Windchill; phải đồng bộ mọi primary data store; phục hồi với tail-log backup ([47]).
- Vault Read Only trong backup ([53]) nhưng không cần giữ Read Only suốt database backup vì làm nặng redo logs ([57]).
- Replica vault thường không backup; rebuild bằng reset replication ([52]); file thừa khi recovery thì move, không delete ([53]).
- Không mount song song hai thiết bị vault dù có thể cấu hình ([50]).
- LDAP: restore từng backend một và server phải dừng; backend: config, schema, tasks, userRoot; control panel mặc định chỉ backup userRoot, phải chọn All Backends ([61],[63],[65]). Backup LDAP là binary và phụ thuộc phiên bản, LDIF là text độc lập phiên bản ([67]).
- Các điểm không nhất quán/lỗi chính tả trong nguồn: đường dẫn windchillconfigurator.xconf ([20] vs [22]); -DPropagate vs -Dpropagate ([26] vs [21]); "xcomfmanager -f" ([23]); "Full Recovery Module" ([47]); đường dẫn bin LDAP D:\ptc\Windchill\WindchillDS\bat ([62]) so với D:\ptc\Windchill_13.1\WindchillDS\bat ([65]).
