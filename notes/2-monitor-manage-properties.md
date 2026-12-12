​# Windchill: Monitor and Manage Properties (PTC Learning Connector course 207)

Nguồn: `notes/source/2-monitor-manage-properties.txt` (bản gốc tiếng Anh; hình bị lược bỏ; video là Brightcove, không có transcript). Last revised: October 2026.
Mã [n] = số bài trong nguồn (để tra ngược).

---

## MODULE: About this course

### [1] Windchill: Monitor and Manage Properties
- Trang bản quyền: Copyright © 2026 PTC Inc. Tài liệu đào tạo thuộc luật bản quyền; không được sao chép dưới bất kỳ hình thức nào nếu không có phép của PTC.

### [2] About this course
- Đối tượng (Intended audience): System Administrators.
- Điều kiện tiên quyết: khóa "Windchill: Overview".
- Năng lực (Course competencies): Manage Windchill properties; Manage log files and alerts; Set up the client environment.
- Mục tiêu khóa: học các tiện ích quản trị hệ thống Windchill, nhận biết và sửa các property; xem/quản lý log và alert; cấu hình môi trường client.
- Translation notice: bản dịch làm bằng AI, có thể sai nhẹ.

### [3] Course scenario
- Bạn là quản trị viên hệ thống Windchill (Windchill system administrator): cấu hình/quản lý toàn hệ thống bằng các tiện ích quản trị và chỉnh property; quản lý system log, alert và môi trường người dùng cuối.
- Tài nguyên: bài Wikipedia về PLM, Windchill Help Center, diễn đàn PTC Community. Cuối mỗi bài tập có video demo (xem sau khi tự làm bài tập).

---

## MODULE 1: Manage Windchill properties

### [5] Objectives
- Nhận biết các tiện ích quản trị hệ thống; các file property chính; dùng JMX client để quản lý property; dùng tiện ích xconfmanager để quản lý property.

### [6] System administration utilities
- `Windchill command`: gọi nhiều hành động Windchill.
- `Windchill Shell`: thiết lập đúng biến môi trường (environment variables) trước khi chạy lệnh/script Windchill.
- `xconfmanager`: tiện ích dòng lệnh để thêm, xóa, sửa property trong bất kỳ file property Windchill nào.
- JMX (Java Management Extensions): nền tảng quản lý và giám sát ứng dụng Java (như Windchill) thông qua MBean. MBean = "managed bean". Windchill có bộ MBean riêng để quản lý/giám sát.

### [7] The Windchill command
- Dùng để: stop/start Windchill; xem status và version của server; tạo shell mới; đặt biến môi trường.
- Cũng dùng như Java wrapper: nhận Class file làm đối số như Java và chạy mà không cần môi trường định sẵn.
- Dùng Windchill command để chạy mọi code Java phía server (server-side) của Windchill -> bảo đảm môi trường được thiết lập đúng.
- Nằm trong thư mục `/bin`.

### [8] The Windchill Shell
- Được tạo khi cài đặt; shortcut nằm ở Desktop, Programs folder hoặc Start menu.
- Thiết lập đúng biến môi trường cho các lệnh chạy trong shell. Mở shell mới: gõ `windchill shell`.
- Target của shortcut: `<WT_HOME>\bin\windchill.exe -w "<WT_HOME>" --java="<JAVA_HOME>\jre\bin\java.exe" shell` (`<WT_HOME>`, `<JAVA_HOME>` = thư mục cài Windchill và JRE).
- PTC khuyến nghị chạy mọi ứng dụng/công cụ/tiện ích server-side của Windchill từ Windchill Shell. Cũng dùng shell để thiết lập môi trường phát triển với Java Compiler hoặc Java.

### [9] Exercise 1: Execute commands using the Windchill Shell
Các bước (Task 1):
1. Xác minh Windchill đã khởi động; trên taskbar Windows bấm nút Windchill Shell.
2. `windchill version` -> hiện version các thành phần hệ thống và language pack đã cài (mục "Non-Default Locale Support").
3. `windchill status` -> xem thông tin trạng thái server.
4. `windchill properties wt.properties?wt.env.*` -> liệt kê mọi biến môi trường Windchill Shell dùng (xem property từ wt.properties).
5. `windchill -h` -> trợ giúp các lệnh.
6. Đóng Windchill Shell.

### [10] Windchill configuration property files
- Windchill dùng file property Java chuẩn để cấu hình động nhiều thiết lập tùy chọn/phụ thuộc site.
- File chính `wt.properties` nằm trong thư mục codebase; chứa property ảnh hưởng cả class Java phía client và server.
- Các file property khác cũng nằm dưới codebase, cũng sẵn cho client.
- File property không cần/không nên cho client thì lưu ngoài codebase. Ví dụ `db.properties` (chứa mật khẩu database instance) nằm ngoài Windchill codebase.
- `properties.html` trong thư mục codebase: định nghĩa mọi property Windchill và giá trị tương ứng. Truy cập từ xa: `http://<Host>\Windchill\properties.html`.

### [11] Exercise 2: Browse properties.html
- Nhiều bài hỗ trợ của PTC Customer Support và Help Center nêu khi nào cần đổi một property.
- URL trong bài: `http://ptc-training.ptc.com:8181/Windchill/properties.html` (đăng nhập `wcadmin`/`wcadmin` nếu cần).
- URL này dùng được khi Method Server không chạy, nhưng web server phải chạy. Nếu web server down: file ở `[Windchill Home]/codebase/properties.html`.
- Có hơn 1,000 property Windchill; không cần nhớ hết, cần biết tìm.
- Tìm `wt.access.enforce`: hữu ích khi cấu hình quyền sai làm admin bị khóa khỏi tính năng cần để sửa. Đặt `false` để tắt access control và sửa cấu hình.
- Tìm `.verbose`: có hơn 50 property verbose. Mỗi property verbose đặt `true` sẽ ghi thêm thông tin vào log, hữu ích khi troubleshooting. Nhưng để `true` lâu sinh nhiều log, tốn đĩa, giảm hiệu năng. Chỉ bật có mục tiêu, trong thời gian ngắn. Ví dụ: lỗi chạy workflow -> đặt `wt.workflow.engine.verbose` = true.
- Tìm `wt.cache.size`: dùng tinh chỉnh hiệu năng. Cache báo nhiều cache miss -> tăng size để cải thiện hiệu năng; không có cache miss -> có thể giảm size để tiết kiệm bộ nhớ, rút ngắn thời gian khởi động Method Server, cải thiện hiệu năng.
- Tìm `wt.fv.revaultQuerySize` (kết quả đầu nằm trong mô tả property khác; xem kết quả thứ hai) và đọc mô tả.

### [12] The site.xconf file
- PTC không khuyến nghị dùng text editor sửa từng file property để quản lý thiết lập site. Mặc định mọi thay đổi site được lưu trong `site.xconf` ở thư mục cài Windchill. Dùng tiện ích Windchill để cập nhật `site.xconf` rồi propagate (lan truyền) sang các file property.
- Đổi property qua tiện ích Windchill luôn cập nhật `site.xconf`; Windchill propagate bằng `site.xconf` và các file xconf nó duy trì.
- Mỗi lần đổi bằng xconfmanager hoặc JMX client, Windchill tạo backup mọi xconf và property file được cập nhật trong thư mục `.xconf-backup` (ở thư mục cài Windchill).
- Note: `xconf.dtd` dùng để validate mọi phần tử trong mọi file xconf (kể cả site.xconf).

### [13] The JMX clients
- JMX cho phép admin giám sát/quản lý các khía cạnh của Windchill mà chỉ JVM biết. Ví dụ: kiểm soát cách gửi notification; sửa property; email và xem log file; start/stop Windchill servers.
- Dùng được bất kỳ JMX client nào để giám sát MBean của Windchill:
  - JConsole: đi kèm Java SDK; hiển thị MBean dạng cây. Khi khởi động liệt kê các Java process trên cùng máy, thuộc user ID hiện tại, được cấu hình cho phép local JMX connection. Cấu hình được cho server từ xa.
  - VisualVM: công cụ troubleshooting Java đầy đủ; plug-in tích hợp, cải tiến tab MBean của JConsole, nhúng được mọi plug-in JConsole. Đi kèm SDK từ Java 6, Update 7.
  - JManage: giao diện HTML cho JMX; cho phép bookmark các khía cạnh quan trọng.
  - Còn nhiều JMX client khác.

### [14] Start JConsole
Hai cách:
1. Lệnh Java `jconsole.exe` (thường có trong shortcut Windchill mặc định). Nó hỏi chọn process: liệt kê process Java cục bộ do JVM quản lý và cho kết nối process từ xa. Không phải lúc nào cũng dùng được với Windchill vì:
   - Nếu Windchill chạy dạng service, có thể không chạy cùng user với user đăng nhập hệ điều hành -> process cục bộ có thể không được liệt kê.
   - Cài đặt Windchill mặc định cấm remote JMX access; dùng Windchill Configuration Assistant (WCA) để bật.
   - Nếu Windchill chạy dạng application: Method Server và Server Manager nằm trong Local Process list; chọn một và bấm Connect.
2. `windchill wt.util.jmx.SMJconsole`: kết nối JConsole tới Windchill từ máy cục bộ với mọi instance Windchill; dùng khi `jconsole.exe` không kết nối được. Note: trong VM của khóa học, `jconsole.exe` sẽ không chạy được.
   - SMJconsole kết nối JConsole tới Server Manager; từ đó đi tới `com.ptc > Method Servers` rồi tới mọi Method Server chạy trong JVM.

### [15] Use JConsole to modify property values
Các bước:
1. Chạy `JConsole.exe` trong thư mục shortcut Windchill.
2. Máy cục bộ: chọn connection; máy từ xa: nhập hostname và port.
3. Chọn tab MBeans.
4. Mở rộng `com.ptc` cho Method Server. Note: nếu kết nối Server Manager qua SMJConsole thì là `com.ptc > Method Servers > MethodServer.[processID] > com.ptc`; nếu dùng JConsole nối thẳng Method Server thì chỉ là `com.ptc`.
5. Mở MBean `PropertiesManager`.
6. Chọn file property cần sửa.
7. Chọn node Operations.
8. Kiểm tra giá trị hiện tại: nhập tên property rồi bấm `getProperty`.
9. Tìm nút `setProperty`; gõ tên property đúng như trong file cấu hình.
10. Gõ giá trị mới.
11. Bấm `setProperty`.
12. Hài lòng thì bấm `applyPendingChanges`.
- Note: các property file được tạo lại sẽ đặt system property khi hệ thống khởi động lại lần sau.
- Note: JConsole ít dùng để quản lý property; `xconfmanager` thường dùng hơn. JConsole thường dùng để thiết lập và nhận alert từ Windchill khi vượt ngưỡng.

### [16] Exercise 3: Manage Windchill properties using JConsole
Kịch bản: công cụ giám sát cho thấy Windchill dùng quá nhiều bộ nhớ khi revaulting -> garbage collection quá nhiều, hiệu năng thấp. Giải pháp: giảm kích thước mỗi vaulting bucket (giảm bộ nhớ nhưng revaulting tốn thời gian hơn tổng thể).
Task 1: lấy giá trị property hiện tại
1. Trong Windchill Shell: `windchill wt.util.jmx.SMJconsole`.
2. Bấm Insecure connection (cần vì VM chưa cấu hình mã hóa JMX; vẫn khá an toàn vì JMX chỉ chấp nhận kết nối từ máy cục bộ).
3. Tab MBeans; mở node `com.ptc`; mở MBean `PropertiesManager`; mở node `codebase` -> `wt.properties`; chọn node Operations.
4. Mọi thay đổi file property ảnh hưởng cả Method Server và Server Manager (thao tác gọi từ Server Manager nhưng ảnh hưởng Method Server).
5. Gõ `wt.fv.revaultQuerySize` vào propertyName (cạnh `getProperty`); bấm `getProperty` -> giá trị trong VM là 1,000. OK.
Task 2: đặt giá trị
1. Cạnh `setProperty`, propertyName = `wt.fv.revaultQuerySize`; propertyValue = `250`; bấm `setProperty`; OK ở hộp xác nhận/Info.
2. Bấm `reviewPendingChanges` để xem thay đổi chờ; OK.
3. Bấm `applyPendingChanges`; OK.
4. Kiểm tra lại bằng `getProperty` -> giá trị đã là 250.
5. Đóng JConsole và Windchill Shell.

### [17] The xconfmanager utility
- Công cụ dòng lệnh thêm/xóa/sửa property trong bất kỳ file property nào. PTC khuyến nghị không sửa trực tiếp bằng text editor.
- Thay đổi qua xconfmanager lưu trong `site.xconf` (dưới Windchill home) rồi propagate tới file property thật (vd. `wt.properties`).

### [18] The xconfmanager: parameters
Trước khi chạy: mở Windchill Shell (`windchill shell`) rồi gõ lệnh xconfmanager.
- `-s` (`--set`): chỉ định property và giá trị mới.
- `-t` (`--target file`): chỉ định vị trí thư mục/file property.
- `-p` (`--propagate`): propagate thay đổi từ xconf vào các file property, giữ xconf và property file đồng bộ.
- `-F` (`--force`): bỏ qua cache phụ thuộc XCONF-to-properties và bỏ so sánh timestamp thường dùng để quyết định file property nào cần cập nhật; propagate toàn bộ thay đổi site-specific.
- `-d` (`--display`): hiển thị giá trị hiện tại của property.
- `-h` (`--help`): xem help.

### [19] The xconfmanager: example
- Ví dụ trên Windows: `xconfmanager -s wt.fv.verbose=true –p` đặt `wt.fv.verbose` = true và propagate vào `wt.properties`. `-s` đặt, `-p` propagate. Không cần `-t` vì chỉ sửa giá trị property đã có.
- xconfmanager: tạo backup `site.xconf` hiện tại; thêm phần tử property cho `wt.fv.verbose` vào `site.xconf` (thay thế thiết lập cũ nếu có); propagate vào `wt.properties`.
- Note: khi thêm property MỚI vào file property, BẮT BUỘC chỉ định `-t`; ngược lại là tùy chọn.

### [20] The xconfmanager: validate changes
- Dùng `-d` để liệt kê thông tin một hoặc nhiều property; thay đổi site-specific ghi trong `site.xconf`. Ví dụ: `xconfmanager -d wt.fv.verbose`.
- Nhiều property: phân tách bằng dấu phẩy. Kết quả gồm giá trị hiện tại của mỗi property và vị trí các file nơi property được đặt.
- Note: có thể sửa thủ công `site.xconf` rồi propagate bằng `xconfmanager -p`.

### [21] Properties managed by Windchill Configuration Assistant (WCA)
- WCA xem xét tài nguyên hệ thống của server cài Windchill và đề xuất giá trị property để tận dụng tối đa bộ nhớ và CPU. Dùng để: tính giá trị đề xuất cho property Windchill và tùy chọn cấu hình Embedded Servlet Engine (Tomcat); khôi phục giá trị gốc đặt trước khi assistant propagate giá trị đề xuất.
- Tự động tune nhiều property cho hiệu năng. Chạy interactive (chấp nhận hoặc ghi đè giá trị đề xuất) hoặc ở chế độ calculation-only (chỉ tính, không cập nhật file property).
- Giá trị WCA lưu trong file XCONF riêng: `<Windchill_Home>/utilities/wca/conf/windchill/windchillconfigurator.xconf`.
- Cài WCA thêm phần tử `ConfigurationRef` vào `site.xconf` -> liên kết giữa giá trị do site quản lý và giá trị do WCA đặt.
- Khi propagate từ `site.xconf`, xconfmanager đặt giá trị theo thứ tự xuất hiện trong `site.xconf`; gặp `ConfigurationRef` của WCA thì đặt các giá trị trong `windchillconfigurator.xconf` rồi sang phần tử kế.
- Nếu property đặt tay trong site.xconf trùng property WCA, vị trí quyết định:
  - Thiết lập thủ công NẰM SAU `ConfigurationRef` của windchillconfigurator.xconf -> thiết lập thủ công ghi đè giá trị WCA.
  - Thiết lập thủ công NẰM TRƯỚC `ConfigurationRef` -> giá trị WCA ghi đè thiết lập thủ công.

### [22] Create a custom xconf file
- Nên tạo xconf riêng (vd. `mysettings.xconf`) và liên kết vào CUỐI `site.xconf` bằng phần tử `ConfigurationRef`. Lý do: tách riêng thiết lập tùy chỉnh khỏi các giá trị site.xconf hiện có; dễ nhận diện và vô hiệu hóa thay đổi mà không ảnh hưởng giá trị site.xconf khác.
- Cập nhật giá trị: sửa trong custom xconf bằng text editor rồi chạy `xconfmanager -p`.

### [23] Exercise 4: Modify properties using the xconfmanager
`wt.fv.verbose` điều khiển việc log hoạt động file vaulting; đặt true rồi trả về mặc định false.
Các bước:
1. Mở Windchill Shell (nếu cần).
2. `xconfmanager -d wt.home` -> xem thư mục Windchill home.
3. `xconfmanager -d wt.fv.revaultQuerySize` (tùy chọn: mở hai file được tham chiếu trong Notepad++ tại dòng chỉ ra). `wt.properties.xconf` chứa giá trị mặc định 1,000; vì bài trước dùng JMX, mục được thêm vào `site.xconf` chứa giá trị site 250.
4. `xconfmanager -d wt.fv.verbose` -> xem giá trị.
5. `xconfmanager -t codebase/wt.properties -s wt.fv.verbose=true -p` -> đặt và propagate.
6. `xconfmanager -d wt.fv.verbose` -> xác nhận.
7. `xconfmanager --reset wt.fv.verbose -p` -> đặt lại mặc định (hai dấu gạch ngang `--reset`, không phải một).
8. `xconfmanager -h` -> xem lệnh.
9. `exit`.

### [24] Knowledge Check (QUIZ) – Module 1 (nguồn không có đáp án)
Q1: Tham số xconfmanager nào dùng để chỉ định vị trí thư mục của file cần sửa property? Lựa chọn: -t / -s / -p / -h.
- Đáp án suy từ nội dung bài: `-t` ([18]).

Q2: Windchill Shell làm gì? Lựa chọn: Edits the site.xconf file directly / Monitors Java applications using MBeans / Displays Windchill property values in a browser / Sets up environment variables for Windchill commands.
- Đáp án suy từ nội dung bài: Sets up environment variables for Windchill commands ([6], [8]).

Q3: wt.properties nằm ở đâu? Lựa chọn: In the Java Runtime Environment directory / In the Windchill codebase directory / In the Programs folder / In the .xconf-backup directory.
- Đáp án suy từ nội dung bài: In the Windchill codebase directory ([10]).

Q4: Cách dùng điển hình của JConsole trong quản lý Windchill? Lựa chọn: Setting up and receiving alerts for threshold breaches / Providing an HTML interface / Propagating changes to site.xconf / Directly editing property files.
- Đáp án suy từ nội dung bài: Setting up and receiving alerts for threshold breaches ([15]). (HTML interface là JManage [13].)

Q5: Mục đích tạo custom xconf và liên kết vào site.xconf? Lựa chọn: To disable the Windchill Configuration Assistant / To keep custom settings separate and easily managed / To update the Windchill installation directory / To override all Windchill properties automatically.
- Đáp án suy từ nội dung bài: To keep custom settings separate and easily managed ([22]).

---

## MODULE 2: Manage log files and alerts

### [26] Objectives
- Quản lý Windchill server logs; thiết lập database alerts; quản lý web server logs.

### [27] Explain the Windchill logging mechanism
- Apache Log4j (chuẩn mã nguồn mở) dùng để đặt câu lệnh log vào ứng dụng Windchill. Với log4j có thể bật logging lúc runtime mà không sửa application binary. Log4j là cơ chế chính để quản lý và phát log message của Windchill.
- Mô tả các logger OOTB tạo entry trong log: xem `loggers.html` trong `Windchill/codebase`.
- Property ảnh hưởng logging lưu trong `wt.properties`; thông tin về chúng xem `properties.html` trong `Windchill/codebase`.
- Property bổ sung cho log4j nằm trong `Windchill/codebase/WEB-INF`:
  - `log4jMethodServer.properties`: điều khiển log4j của Method Server, gồm mọi message của Info*Engine server khi cài một hoặc nhiều Windchill solution.
  - `log4jServerManager.properties`: điều khiển log4j của Server Manager.
  - `log4jWebApp.properties`: điều khiển log4j của các web application Windchill chạy trong servlet engine.

### [28] Windchill log properties
- Trong `wt.properties`, hai property điều khiển thiết lập log chung: `wt.logs.enabled` (công tắc bật logging); `wt.logs.dir` (thư mục ghi log file).
- `log4jMethodServer.properties` xác định tên file chỉ định cấu hình log4j của Method Server, nằm ở `<Windchill>\codebase\WEB-INF`.
- Note: có sẵn cả thiết lập OOTB cho Server Manager.

### [29] Set Windchill log levels
- Mặc định Windchill chỉ lưu sự kiện ERROR và FATAL (trừ khi cấu hình đã mở rộng). Nên thường phải đổi cấu hình để xem các mức khác: ALL, TRACE, DEBUG, INFO, WARN.
- Có thể bật một mức cho mọi logger hoặc chỉnh mức cụ thể hơn.
- Giao diện: `Site > Utilities > Server Status` -> bấm `Monitoring Tools` -> link `Log Levels`; chọn logger cụ thể và xem/cập nhật mức.
- Bật cho mọi logger: tìm property `log4j.rootLogger` trong file property phù hợp và đổi giá trị sang mức mong muốn. Thường sinh quá nhiều dữ liệu -> nên chỉnh ở mức logger cụ thể: thêm vào file property phù hợp dòng
  `log4j.logger.[TargetLoggerName]=[DesiredLogLevel]`
- Tiện ích dòng lệnh `wt.util.jmx.SetLogLevel` cũng đặt/reset mức chi tiết của logger cho các logger trong các server process chỉ định (xem Windchill help để biết thêm).

### [30] Populate JMX-Administrators
- Tầng ứng dụng Windchill có cơ chế notification dựng sẵn: báo khi có lỗi hoặc khi vượt ngưỡng hiệu năng.
- Địa chỉ email của danh sách JMX-Administrators và hostname SMTP server KHÔNG được điền khi cài đặt; phải làm như hoạt động hậu cài đặt. PTC khuyến nghị dùng địa chỉ email list cho admin thay vì email cá nhân trong từng thành phần Windchill.
- Điền JMX-Administrators cho Server Manager và Method Servers của một hệ thống: từ Windchill Shell, vào thư mục Windchill codebase và chạy:
  `ant -f modifyMBeanConfig.xml setEmailList -DemailAddresses="admin1@mycompany.com,admin2@mycompany.com,..."`
- Hoặc quản lý riêng qua MBean: JConsole -> `Emailer` -> `EmailLists` -> MBean `JMX-Administrators`.
- Note: cũng dùng WCA để thêm email vào JMX-Administrator account.

### [31] Exercise 5: Populate JMX-Administrators
Task 1: dùng JConsole
1. `windchill wt.util.jmx.SMJconsole`; Insecure connection; tab MBeans.
2. Đến `com.ptc > Emailer > EmailLists > JMX-Administrators` (danh sách của Server Manager). Danh sách của Method Server: `com.ptc > MethodServers > MethodServer.[processID] > com.ptc > Emailer > EmailLists > JMX-Administrators`. JMX administrators của Server Manager và Method Server độc lập, không ảnh hưởng lẫn nhau.
3. Node Operations; cạnh `addAddresses` gõ `wcadmin@ptc-training.ptc.com` vào addressesToAdd; bấm `addAddresses`, OK.
4. Kiểm tra: node Attributes xem toàn bộ danh sách.
Task 2: lưu thông tin
- Thông tin cập nhật chỉ có hiệu lực cho phiên chạy hiện tại của Windchill server; khởi động lại thì email bị xóa. Để lưu vĩnh viễn: vào node `Loader` -> Operations -> bấm `Save` -> OK ở Info dialog. Đóng JConsole và Windchill Shell.

### [32] View Windchill log files
- Log nằm trong thư mục `logs` dưới thư mục cài Windchill. File quan trọng nhất là của Method Server.
- Ba cách xem: text editor; Log File Viewer; JMX client như JConsole. Thường dùng text editor và Log File Viewer. Log File Viewer hơn ở: tìm kiếm, highlight từ khóa, truy cập log từ xa.
- Truy cập Log File Viewer: trang Site-level Utilities -> `Server Status` -> link `Monitoring Tools`.
- Mặc định Windchill tự xóa log file không được mở sau 15 ngày, qua MBean `LogsDirViewer`; thời gian cấu hình được.
- Note: JConsole xem/quản lý log được nhưng thường dùng hơn để đặt notification alert.

### [33] Exercise 6: View Windchill log files using Log File Viewer
1. Chrome; đăng nhập site administrator (`wcadmin`/`wcadmin`).
2. `Site > Utilities`; mục System Administration -> `Server Status` (hiện thống kê như CPU và memory).
3. Bấm `Monitoring Tools` (góc trên phải) -> `Log File Viewer`.
4. Chọn checkbox `wt.logs.dir` -> OK để liệt kê mọi log file.
5. Trường Filename Pattern: `MethodServer`; chọn `Starts With`; OK -> chỉ các file bắt đầu "MethodServer".
6. Content Search String: `error` -> OK (mở các log có từ khóa). Đổi thành `failed` -> OK.
7. Chọn checkbox `Highlight Matches` -> OK để highlight. Cuộn xem; đóng Log File Viewer và Chrome.

### [34] Manage log files using JConsole
- Dùng node `LogsDirViewers` để xem và email log.
- Email toàn bộ log trong thư mục logs: 1) mở JConsole, chọn connection tới Windchill method manager; 2) chọn `com.ptc`; 3) mở node `LogsDirViewers`; 4) chọn `wt.logs.dir`; 5) tab Operations; 6) tìm nút `emailFiles`, gõ địa chỉ người nhận và subject, bấm `emailFiles`.
- Nút `refresh` tạo một MBean đại diện cho mỗi log file trong thư mục logs; sau đó chọn từng log file và thực hiện hành động như email hoặc view.

### [35] Exercise 7: Manage Windchill logs using JConsole
1. `windchill wt.util.jmx.SMJconsole`; Insecure connection; tab MBeans.
2. `com.ptc > LogsDirViewers > wt.logs.dir > Attributes` -> xem đường dẫn thư mục logs. Server Manager và Method Server dùng chung thư mục logs nên xem được từ bất kỳ JMX process nào.
3. Node Operations; bấm `refresh` để hiện từng log file ở panel trái; OK.
4. Phóng to cửa sổ, nới panel trái; mở file log4j Method Server đầu tiên (có thể phải cuộn: có nhiều log BackgroundMethodServer cũ trước log MethodServer đầu tiên).
5. Node Operations dưới file log Method Server; bấm operation `viewFile` đầu tiên để mở file; OK để đóng. Đóng JConsole và Windchill Shell.

### [36] System error reporting
- Windchill có khả năng báo lỗi hệ thống giúp user chuyển báo cáo lỗi và dữ liệu kèm cho site admin; giúp admin tìm log entry hỗ trợ debug.
- Quy trình user chuyển báo lỗi: trang báo lỗi có link mail-to; email gửi tới tài khoản email cấu hình cho Windchill JMX administrator; tiêu đề email chứa ID gắn duy nhất thread email với lần lỗi được báo.
- Admin tìm log entry liên quan: báo cáo lỗi chuyển tiếp có servlet request ID của thao tác lỗi; request ID hiển thị như link trong Windchill event log manager để vào ngay entry liên quan. Dữ liệu event log cùng servlet request ID giúp truy cập log phù hợp và link thẳng tới log entry của lần lỗi đó; không phải tìm trong file log và tự đối chiếu theo user và thời gian.
- Ngăn user thấy stack trace trong lỗi báo cáo: đặt `wt.servlet.errorPage.omitStackTrace` trong `wt.properties` = `true`. Stack trace vẫn có cho admin nếu user chuyển tiếp báo cáo lỗi.

### [37] Use the persisted log events page
- Khi user bấm Send trên email báo lỗi chuẩn bị sẵn, các admin trong trường To nhận email chứa: subject có `Windchill Error! Servlet request id:` kèm ID; body có URL tới trang user error report (trang này chứa title).
- Dùng URL trong body để mở trang `Persisted Log Events` (bấm link, hoặc copy URL vào thanh địa chỉ).
- Trang Persisted Log Events gồm:
  - Thông tin chung về lỗi: age, severity, type, servlet request ID.
  - Nút OK: dùng nếu cập nhật các ô nhập; bấm OK chạy lại query theo giá trị ô; kết quả hiện trong bảng.
  - Link tới Monitoring Tools.
  - Bảng chi tiết lỗi, cột: time, level, type, JVM, link chi tiết qua biểu tượng Details, và Synopsis. Cột Synopsis chứa stack trace liên quan lỗi.
- Bấm biểu tượng Details mở trang `Log Event Details` (thêm thông tin tracing); chọn timestamp của log event để xem phần log chi tiết liên quan.
- Bấm link Log Event Timestamp trên Log Event Details -> mở trang Log File Viewer, các trường đã điền thông tin liên quan và hiện chi tiết từ log file xác định. Link được highlight mở log file và định vị tới lần xuất hiện đầu tiên của timestamp. Từ đó điều tra nơi lỗi xảy ra và quyết định hành động.

### [38] Administration actions after receiving error reports
Hành động PTC khuyến nghị (site nên có tập hành động định nghĩa sẵn):
1. Xác nhận đã nhận email.
2. Theo các link qua chuỗi trang tới đúng vị trí trong log file ghi lỗi và cố xác định nguyên nhân.
3. Nếu sửa được, báo user.
4. Nếu không xác định được nguyên nhân từ các link, dùng công cụ khác của site để nghiên cứu thêm.
5. Nếu lỗi liên quan vấn đề trong ứng dụng Windchill chuẩn -> liên hệ PTC Technical Support.
6. Nếu lỗi từ custom code -> liên hệ hỗ trợ nội bộ.
7. Cần giúp để xác định nguyên nhân -> liên hệ PTC Technical Support.
- Công cụ quản trị Windchill: System Configuration Collector; các monitoring tools từ trang Server Status.

### [39] System Configuration Collector (SCC)
Các category ví dụ:
- Customization: dữ liệu cho vấn đề tùy biến (mở rộng/thay đổi source code Windchill).
- Enterprise Systems Integration: dữ liệu cho vấn đề ESI, như lỗi khi publish thông tin Part, BOM, ECN tới target (có thể là ERP, file location, hoặc Message Oriented Middleware (MOM)).
- File Vaulting and Content Replication: cấu hình site và vault, vaulting rules, bản ghi content replication, bản ghi thao tác cache vault synchronization.
- General System Information: thông tin cơ bản Windchill và ứng dụng bên thứ ba, gồm property settings của Windchill và site, logs, giá trị MBean.
- Performance: dữ liệu vấn đề hiệu năng Windchill và ứng dụng bên thứ ba, như query chậm, tối ưu database, request time.
- (Còn category Workflow and Queues, nhắc trong ví dụ.)
Quy trình/ý chính:
- Thành viên nhóm System Administrators thu thập thông tin cấu hình hệ thống và tùy chọn gửi cho PTC Technical Support.
- Trang SCC có hai tab: `Collect System Information` và `Send Saved System Information`.
- Từ tab Collect: chọn một hoặc nhiều category trong bảng System Configuration Collector Categories. Ví dụ vấn đề background queue, support yêu cầu thu thập -> chọn category Workflow and Queues.
- Tạo được custom category mới nếu category sẵn có không đủ. Khi thu thập phải chọn một trong: (a) thu thập, lưu cục bộ và gửi ngay; (b) chỉ thu thập và lưu cục bộ. Nếu lưu thì gửi sau bằng tab Send Saved System Information.
- Thư mục SCC thật: `Windchill/utilities/SystemConfigurationCollector`; dữ liệu thu thập lưu dưới đó; thư mục con `PTC_Logs` chứa mọi Windchill log file thu thập được.
- Quản lý kích thước thư mục SCC trong bảo trì hàng tuần hoặc hàng tháng (tùy mức dùng SCC). PTC khuyến nghị giữ bản sao file thu thập tới khi giải quyết xong vấn đề gốc; sau đó dọn thư mục và xóa file liên quan.
- SCC chỉ truy cập được ở site level.

### [40] Windchill Performance Advisor
- Tiện ích thu thập và gửi dữ liệu chẩn đoán cho PTC.
- Xác thực danh tính bằng Service Contract Number (SCN) và PTC sign-on credentials. Cấu hình thu thập định kỳ và gửi PTC; hoặc tải về cục bộ để xem trước khi gửi.
- Loại dữ liệu thu thập: Windchill System Information; License Reporting.
- Lợi ích: dùng license usage data để bảo đảm tuân thủ thỏa thuận sử dụng PTC; hiểu cách nhân viên dùng sản phẩm/dịch vụ PTC (tăng minh bạch chi phí phần mềm; tối ưu chi phí và nhu cầu tính năng). Customization analysis giúp nhận diện thành phần sản phẩm PTC bị thay đổi: tạo điều kiện phát hiện/giải quyết chủ động vấn đề hiệu năng; xác định mức độ dễ bị suy giảm hiệu năng của khách hàng. Khách hàng nhận khuyến nghị về mức tùy biến tối ưu để tối đa hiệu năng sản phẩm PTC.

### [41] Index administration
- Tiện ích Indexing Administration: bảng tổng quan trạng thái index theo type; nằm ở trang Utilities của Site context.
- Các cột/view: các đối tượng Windchill indexable theo type:
  - Processed: số đối tượng đã thêm thành công vào Windchill search index.
  - Remaining: số đối tượng chưa được bulk indexing tool xử lý.
  - No Policy: số đối tượng không được index vì type không có indexing policy.
  - Failed: số đối tượng không index được do lỗi.
  - Total: tổng số đối tượng.
- Danh sách đối tượng không index do lỗi: `Object Id` (Solr indexing ID), `Error Message` (rê chuột xem đầy đủ; có thể export bảng).
- Danh sách đối tượng không index vì type không có indexing policy: `Object Id` (Solr indexing ID). Đối tượng không có indexing policy sẽ không được index và không dùng được với Windchill Index Search.
- Danh sách content holder objects đã index nhưng index thất bại khi xử lý nội dung file: `Object Id`, `Error Message` (rê chuột/export tương tự).

### [42] SQL Server Log File Viewer
- Dùng Log File Viewer trong SQL Server Management Studio để xem lỗi/sự kiện trong các log: Audit Collection, Data Collection, Database Mail, Job History, SQL Server, SQL Server Agent, Windows Events.
- Mở: Object Explorer -> mở node instance -> mở node `Management` -> chuột phải một log file dưới SQL Server Logs -> `View SQL Server Log`.
- Note: từ SQL Server 2012 dùng Registered Servers để xem log của instance SQL Server cục bộ hoặc từ xa.
- Note: để truy cập log của instance SQL Server đang online, phải là thành viên fixed server role `securityadmin` (từ SQL Server Management Studio).

### [43] Set up SQL Server alert notifications
- Dùng SQL Server Management Studio cấu hình alert notification. Cấu hình Database Mail bằng wizard: Object Explorer -> mở node instance -> mở `Management` -> chuột phải `Database Mail` -> `Configure Database Mail`.
- Database Mail Configuration Wizard cho: tạo email profile mới và chỉ định SMTP accounts; chỉ định profile security; cấu hình system parameters.
- Note: cấu hình Database Mail cần là thành viên fixed server role `sysadmin`. Gửi Database Mail cần là thành viên database role `DatabaseMailUserRole` trong database `msdb`.

### [44] Monitor the Oracle database
- Oracle alerts giúp giám sát database Oracle. Đa số alert báo khi metric vượt ngưỡng; mỗi alert đặt được ngưỡng critical và warning (giá trị biên, vượt là hệ thống ở trạng thái không mong muốn). Ví dụ: tablespace đầy 97 percent -> Oracle phát critical alert.
- Database home page: theo dõi trạng thái và workload của database, cập nhật định kỳ. Oracle alerts ở mục `Alerts` và `Related Alerts`.

### [45] Set up a mail server for Oracle alerts
- Nhiều tổ chức IT yêu cầu gửi email (kể cả email-to-page) tới admin khi có Oracle alert.
- Bước đầu: thiết lập mail server. Dùng tài khoản EM (Enterprise Manager) super administrator, đăng nhập EM Console, bấm link `Setup` toàn cục ở trên, bấm `Notification Methods`. Mục Mail Server cho định nghĩa: Outgoing Mail Server; Mail Server Credentials; Identify Sender As; Sender's Email Address.
- Nếu có vấn đề gửi, EM gửi thông tin lỗi tới địa chỉ ở Sender's Email Address.
- Kiểm tra: bấm `Test Mail Servers` và xác nhận có email từ Enterprise Manager gửi tới địa chỉ Sender's Email Address.

### [46] Set up direct Oracle alert notifications
- Mặc định các alert ở trạng thái critical như DB Down, Generic Alert Log Error Status, Tablespace Space Used đã được thiết lập notification. Nhưng phải thiết lập thông tin email để nhận.
- Mỗi admin nên có tài khoản EM user riêng. Sau khi có tài khoản, đăng nhập EM Console và tùy chỉnh:
  1. Ở vùng `Preferences`: chỉ định mọi địa chỉ email dùng gửi notification cho bạn.
  2. Định nghĩa notification schedule (lịch trực/on-call). EM KHÔNG gửi email nếu chưa định nghĩa schedule hoặc có ô trống trong schedule.
  3. Thiết lập Notification Rules: chỉ dẫn EM gửi notification nào khi phát hiện loại alert nào. Đăng ký rule OOTB phù hợp bằng cách chọn rule và checkbox `Subscribe`. Nếu không rule dựng sẵn nào đáp ứng, tạo rule riêng.

### [47] Set metric thresholds for Oracle alerts
- Oracle theo dõi thống kê tích lũy trên segment và service. Metric = tốc độ thay đổi của một thống kê tích lũy. Metric được tính và lưu trong Automatic Workload Repository (AWR) và hiện ở trang `All Metrics` (từ Database home page, bấm link `All Metrics`).
- Oracle có tập metric định sẵn, một số có ngưỡng định sẵn; có thể đặt ngưỡng cho metric khác hoặc đổi ngưỡng hiện có.
- Các bước: 1) vào Database home page; 2) dưới mục `Related Links` bấm `Metric and Policy Settings` (trang này hiện ngưỡng hiện có và response action đã chỉ định); 3) nhập giá trị vào ô `Warning Threshold` hoặc `Critical Threshold` của metric; hoặc bấm biểu tượng Edit (bút chì) để có tùy chọn nâng cao.

### [48] Manage web server logs
- Apache server error log là log quan trọng nhất: nơi Apache httpd gửi thông tin chẩn đoán và ghi lỗi khi xử lý request; là nơi đầu tiên xem khi có vấn đề khởi động hoặc vận hành server vì thường nêu chi tiết lỗi và cách sửa.
- Thường ghi ra file: `error_log` trên UNIX, `error.log` trên Windows. Log nằm trong thư mục `HTTPServer\logs`.
- Ngoài error log, kiểm tra `mod_jk` logs cho lỗi liên quan vấn đề thread hoặc jar file thiếu/lỗi thời.
- `access.log`: ghi mọi request của client, gồm tài nguyên tĩnh (vd. .gif, .class) và nội dung động (JSP, HTML).
- Note: cũng dùng Log File Viewer xem web server logs.

### [49] Java process information
- Link `Java Process Information` -> trang xem persisted status information của các server process lịch sử và đang hoạt động. Dùng để tìm process; ví dụ tìm thông tin về Method Server vừa chết bằng cách bấm OK để hiện danh sách process gần đây.
- Không nhập khoảng thời gian thì mặc định là ba ngày gần nhất.
- Giới hạn theo một host: nhập vào trường JVM chuỗi `*@<hostname>`.
- Sau khi tìm process, bấm link tương ứng để xem thông tin lưu của process: JVM arguments, các biểu đồ như thấy trên trang Server Status cho process đang chạy.
- Note: link Monitoring Tools hiển thị trang có link tới thêm các monitoring tool.

### [50] Client usage report
- Link `Client User-Agent Usage` hiện bảng liệt kê user đã truy cập hệ thống trong một khoảng thời gian và agent tương ứng đã dùng. Agent gồm phiên bản browser và Java plugin.

### [51] Knowledge Check (QUIZ) – Module 2 (nguồn không có đáp án)
Q1: Log file Windchill lưu ở đâu? Lựa chọn: Windchill/codebase/bin directory / Windchill/codebase/WEB-INF directory / Windchill/config/PTC_Logs directory / logs directory under the Windchill installation directory.
- Đáp án suy từ nội dung bài: logs directory under the Windchill installation directory ([32]). (WEB-INF chứa file cấu hình log4j [27]; PTC_Logs là thư mục con của SCC [39].)

Q2: Cách tốt nhất chỉnh mức logging cho đúng một logger? Lựa chọn: Set log4j.rootLogger to ALL in the property file / Restart the server and use the Log File Viewer / Change wt.logs.enabled to TRUE in wt.properties / Edit the property file to add log4j.logger.[TargetLoggerName]=[DesiredLogLevel].
- Đáp án suy từ nội dung bài: Edit the property file to add log4j.logger.[TargetLoggerName]=[DesiredLogLevel] ([29]).

Q3: Tiện ích nào cung cấp license usage data và giúp tối ưu chi phí phần mềm, tuân thủ thỏa thuận PTC? Lựa chọn: System Configuration Collector / Windchill Performance Advisor / SQL Server Log File Viewer / Indexing Administration utility.
- Đáp án suy từ nội dung bài: Windchill Performance Advisor ([40]).

---

## MODULE 3: Set up the client environment

### [53] Objectives
- Cấu hình các thiết lập browser; cấu hình Java applet memory; nhận biết yêu cầu Creo View và desktop integration; chuẩn hóa Windchill home page cho mọi user.
- (Lưu ý: nguồn nêu "Java applet memory" ở mục tiêu nhưng không có bài nào ở dưới trình bày chi tiết nội dung này.)

### [54] Set up your web browser
Bảng client software (Bundled / Windows / macOS 15.5+):
| Client | Bundled | Windows | macOS 15.5+ |
|---|---|---|---|
| Firefox 142+ | No | Yes | No |
| Google Chrome 140+ | No | Yes | No |
| Microsoft Edge 140+ | No | Yes | No |
| Safari 18.6 | No | No | Yes |
- (Bảng trong nguồn bị làm phẳng; cách đọc cột trên là suy từ thứ tự các giá trị lặp lại, chưa chắc tuyệt đối.)
- Cần dùng phiên bản browser và Java plug-in mà Windchill hỗ trợ; liệt kê trong PTC Release Advisor (công cụ liệt kê tổ hợp platform, hệ điều hành, sản phẩm bên thứ ba được chứng nhận cho một release trên Windows và UNIX).
- Note: nếu đã bật Java Web Start bằng Preference Management utility và chạy Windchill trên UNIX, có thể bị nhắc chọn helper application khi mở explorer; chọn `javaws`.

### [55] Pop-up blocker interference
- Pop-up blocker (của browser/ứng dụng bên thứ ba) có thể cản các thao tác Windchill tự mở cửa sổ mới, ví dụ tải content của đối tượng. Ví dụ: lỗi khi xem content file của một Windchill document -> có thể phải sửa thiết lập pop-up blocker. Xem tài liệu browser để biết cách.

### [56] Browser locale settings
| Country | Locale Description | Windchill Language | Windchill Locale Value |
|---|---|---|---|
| United States | English | English | en_US |
| Great Britain | English | English | en_GB |
| Japan | Japanese | Japanese | ja |
| Taiwan | Traditional Chinese | Chinese | zh_TW |
| China (PRC) | Simplified Chinese | Chinese | zh_CN |
| Korea | Simplified Korean | Korean | ko |
| Italy | Italian | Italian | it |
| France | French | French | fr |
| Germany | German | German | de |
| Spain | Castilian Spanish | Spanish | es |
| Brazil | Brazilian Portuguese | Brazilian Portuguese | pt_BR |
- Đặt browser locale theo hướng dẫn của từng browser.

### [57] User language configuration
- Có cơ chế đặt ngôn ngữ giao diện (UI) của Windchill theo lựa chọn người dùng hoặc yêu cầu nghiệp vụ, không phụ thuộc ngôn ngữ browser; cùng một hệ thống cho UI ngôn ngữ khác nhau cho từng user.
- Đặt UI language: `Quick Links > My Settings > Language Settings`.

### [58] Install PTC Product View
- Windchill Visualization Services (WVS) chuyển đổi CAD, XML, tài liệu và các định dạng khác sang định dạng trung lập trong quá trình gọi là publishing; dữ liệu đã chuyển, đã publish lưu dưới dạng representation.
- Representation xem được dạng thumbnail trên trang thông tin part và các danh sách. Chọn thumbnail mở PTC Product View (công cụ xem/trực quan hóa dữ liệu): xem file và property liên quan, tạo annotation, đo khoảng cách giữa các phần tử.
- Phải tải và cài client PTC Product View từ trang `Software Downloads` để dùng chức năng này.

### [59] Install Windchill Desktop Integration (DTI)
- Cài từ trang `Software Downloads`. Cho phép truy cập và lưu Microsoft Word, Excel, PowerPoint và Outlook meetings lưu trong Windchill mà không cần mở Windchill trên browser.
- Menu Windchill được chèn vào các sản phẩm MS Office và Windows File Explorer. Sau khi cài, xuất hiện system folder `Windchill Documents` trong File Explorer để duyệt tới các file cần truy cập.
- Truy cập hành động Windchill bằng cách chuột phải file MS Office từ Windows File Explorer hoặc desktop.

### [60] Set your preferred file server site
- Công ty có Windchill file server và đã replicate content tới một hoặc nhiều server dùng nhiều site. Nếu một replica site thuận tiện, đặt preferred file server site để truy cập content replicate và upload content lên server ưa thích.
- Nếu site chỉ định không chứa content thì content được tải từ main site. Nếu preferred site là replica site cho upload thì content được upload (cache) lên site đó; nếu không thì upload lên main site và tùy thiết lập được lưu trong database hoặc cache vault.

### [61] Access Creo View WebGL Viewer preferences
- Browser đang bỏ hỗ trợ plug-in: Google Chrome, Firefox và Microsoft Edge không còn hỗ trợ plug-in. Cơ chế mới WebGL có thể được triển khai để xem representation trong ứng dụng như Thumbnail Navigator, Thumbnail Viewer, Visualization tab.
- Mở hộp thoại Creo View WebGL Preferences: vào tab Visualization và nhấn `Shift+P`. Admin cấu hình property qua file `wvs.properties`. Viewer preferences mặc định theo cấu hình ban đầu của `wvs.properties`.
- Creo View WebGL Viewer: trình xem 3D dựa JavaScript để tải dữ liệu Creo View trong HTML browser; dựa trên API WebGL chuẩn, hỗ trợ browser hiện đại trên desktop và thiết bị di động. Được dùng trong Embedded Browser UI cho Creo hoặc Windchill Workgroup Manager khi duyệt Windchill.
- Viewer nhúng trong tab Visualization của Part Structure Browser, Manufacturing Associative Part Structure Browser và Operation Plan Browser.

### [62] Configure the Windchill home page
- Admin cấu hình home page chuẩn cho mọi user. Khi đăng nhập admin và vào home page có hai tab:
  - `Private`: thiết lập cho home page của chính bạn.
  - `Public`: cấu hình home page chuẩn cho mọi user. Thay đổi ở Public được áp xuống home page của mọi user trong site, trừ những user đã tự chỉnh home page.
- Mặc định home page có ba bảng: Tasks, Updates, Checked Out Work.
- Dùng tab `Customize` (góc trên phải) để thêm/bớt bảng và sắp xếp lại thứ tự. User luôn có thể ghi đè home page ban đầu cho phù hợp.

### [63] Exercise 8: Configure the Windchill home page for all users
Task 1: thêm bảng Discussions và Notebook
1. Chrome, đăng nhập admin (`wcadmin`/`wcadmin`); bấm Home.
2. Chọn tab `Public`.
3. Menu `Customize` -> chọn checkbox `Discussions` và `Notebook`. Đổi thứ tự bằng kéo tên bảng dưới tab Public nếu cần.
4. Đóng browser kết thúc phiên.
Task 2: đăng nhập user và kiểm tra
1. Mở Chrome; Sign In bằng `dbrown` / `ptc`; bấm biểu tượng Home.
2. Home page mở; bảng My Discussions và My Notebook có sẵn mặc định.

### [64] Knowledge Check (QUIZ) – Module 3 (nguồn không có đáp án)
Q1: Cài Creo View từ trang nào? Lựa chọn: Customization / Software Downloads / Home Page / Site Preferences.
- Đáp án suy từ nội dung bài: Software Downloads ([58]; nguồn nêu cụ thể cho PTC Product View và DTI từ Software Downloads, đáp án này khá chắc nhưng nguồn không nói trực tiếp "Creo View").

Q2: Cài phần mềm nào để làm việc với tài liệu MS Office lưu trong Windchill từ Windows File Explorer, có menu Windchill trong MS Office và File Explorer? Lựa chọn: PTC Release Advisor / Creo View client / Windchill Desktop Integration / WebGL Viewer.
- Đáp án suy từ nội dung bài: Windchill Desktop Integration ([59]).

---

## MODULE: Conclusion

### [66] Summary
- Đã học: quản lý property và tiện ích quản trị (Windchill Shell, JConsole, xconfmanager); quản lý log file và alert; cấu hình môi trường client.
- Kỹ năng chính: sửa và propagate property bằng xconfmanager và JConsole; quản lý Windchill log và web server log; quản trị indexing và thiết lập database alert; dùng công cụ chẩn đoán (System Configuration Collector, Windchill Performance Advisor); chuẩn hóa môi trường user (browser, ngôn ngữ, Windchill home page).

---

## Bảng thuật ngữ Anh–Việt

| English | Tiếng Việt / ghi chú |
|---|---|
| Windchill Shell | Shell Windchill (đặt biến môi trường đúng) |
| xconfmanager | tiện ích dòng lệnh quản lý property |
| site.xconf | file lưu thay đổi cấu hình riêng của site |
| propagate | lan truyền thay đổi từ xconf sang file property |
| ConfigurationRef | phần tử liên kết một xconf khác vào site.xconf |
| MBean (managed bean) | bean được quản lý (JMX) |
| JMX (Java Management Extensions) | tiện ích mở rộng quản lý Java |
| JMX client | ứng dụng khách JMX (JConsole, VisualVM, JManage) |
| Method Server | máy chủ phương thức |
| Server Manager | trình quản lý server |
| Windchill Configuration Assistant (WCA) | trợ lý cấu hình, tự tune property |
| Embedded Servlet Engine (Tomcat) | engine servlet nhúng |
| verbose property | property ghi log chi tiết |
| cache miss | lỡ cache |
| revaulting | chuyển lại nội dung giữa các vault |
| logger / log level | bộ ghi log / mức log (ALL, TRACE, DEBUG, INFO, WARN, ERROR, FATAL) |
| JMX-Administrators | danh sách email admin nhận notification |
| Log File Viewer | trình xem file log |
| Persisted Log Events | trang sự kiện log đã lưu |
| servlet request ID | ID request servlet gắn với lỗi |
| stack trace | vết ngăn xếp lỗi |
| System Configuration Collector (SCC) | công cụ thu thập cấu hình hệ thống |
| Windchill Performance Advisor | tiện ích gửi dữ liệu chẩn đoán/license cho PTC |
| Service Contract Number (SCN) | số hợp đồng dịch vụ |
| Indexing Administration | quản trị lập chỉ mục |
| indexing policy | chính sách lập chỉ mục |
| Enterprise Manager (EM) | công cụ quản trị Oracle |
| metric / threshold | chỉ số / ngưỡng (Warning, Critical) |
| Automatic Workload Repository (AWR) | kho lưu metric của Oracle |
| Windchill Visualization Services (WVS) | dịch vụ trực quan hóa |
| representation | dữ liệu đã publish dạng trung lập |
| Windchill Desktop Integration (DTI) | tích hợp desktop với MS Office |
| preferred file server site | site file server ưu tiên |
| WebGL | API đồ họa 3D trên browser |
| Public / Private tab | tab home page chung / cá nhân |

## Lệnh/đường dẫn/property quan trọng

| Mục | Giá trị | Ghi chú / bài |
|---|---|---|
| Xem version | `windchill version` | [9] |
| Xem status | `windchill status` | [9] |
| Mở shell | `windchill shell` | [8] |
| Trợ giúp | `windchill -h` | [9] |
| Liệt kê env var | `windchill properties wt.properties?wt.env.*` | [9] |
| Mở JConsole tới Windchill | `windchill wt.util.jmx.SMJconsole` | [14] |
| Đặt/reset log level | `wt.util.jmx.SetLogLevel` | [29] |
| xconfmanager set + propagate | `xconfmanager -s wt.fv.verbose=true –p` | [19] |
| Thêm property mới (cần -t) | `xconfmanager -t codebase/wt.properties -s wt.fv.verbose=true -p` | [23] |
| Xem giá trị | `xconfmanager -d <property>[,<property>...]` | [20] |
| Reset về mặc định | `xconfmanager --reset wt.fv.verbose -p` | [23] |
| Force propagate | `-F` / `--force` | [18] |
| Propagate sửa tay site.xconf | `xconfmanager -p` | [20] |
| Đặt JMX-Administrators | `ant -f modifyMBeanConfig.xml setEmailList -DemailAddresses="..."` (chạy trong codebase) | [30] |
| File chính | `wt.properties` (codebase) | [10] |
| Mô tả mọi property | `codebase/properties.html`; `http://<Host>\Windchill\properties.html` | [10],[11] |
| Mô tả logger | `Windchill/codebase/loggers.html` | [27] |
| File log4j | `Windchill/codebase/WEB-INF/log4jMethodServer.properties`, `log4jServerManager.properties`, `log4jWebApp.properties` | [27] |
| Log properties | `wt.logs.enabled`, `wt.logs.dir` | [28] |
| Log level toàn bộ | `log4j.rootLogger` | [29] |
| Log level 1 logger | `log4j.logger.[TargetLoggerName]=[DesiredLogLevel]` | [29] |
| Ẩn stack trace | `wt.servlet.errorPage.omitStackTrace=true` (wt.properties) | [36] |
| Tắt access control | `wt.access.enforce=false` | [11] |
| Property ví dụ | `wt.fv.revaultQuerySize` (mặc định 1,000; bài tập đặt 250), `wt.fv.verbose`, `wt.workflow.engine.verbose`, `wt.cache.size`, `wt.home` | [11],[16],[23] |
| Backup khi đổi property | `.xconf-backup` (thư mục cài Windchill) | [12] |
| WCA xconf | `<Windchill_Home>/utilities/wca/conf/windchill/windchillconfigurator.xconf` | [21] |
| Xác thực xconf | `xconf.dtd` | [12] |
| Thư mục log | `logs` dưới thư mục cài Windchill (`wt.logs.dir`) | [32] |
| Tự xóa log | sau 15 ngày không mở (MBean `LogsDirViewer`) | [32] |
| SCC | `Windchill/utilities/SystemConfigurationCollector` (`PTC_Logs`) | [39] |
| Log Apache | `HTTPServer\logs`: `error_log` (UNIX) / `error.log` (Windows), `access.log`, mod_jk logs | [48] |
| Java process info mặc định | 3 ngày gần nhất; lọc host `*@<hostname>` | [49] |
| Vào Log File Viewer | `Site > Utilities > Server Status > Monitoring Tools > Log File Viewer` | [29],[32],[33] |
| Language Settings | `Quick Links > My Settings > Language Settings` | [57] |
| Creo View WebGL Preferences | tab Visualization + `Shift+P`; cấu hình bằng `wvs.properties` | [61] |
| Home page mặc định | Tasks, Updates, Checked Out Work | [62] |
| Tài khoản bài tập | `wcadmin`/`wcadmin`, `dbrown`/`ptc` | [11],[63] |

## Những điểm dễ nhầm

- `site.xconf` vs property file: sửa qua xconfmanager/JMX thì cập nhật site.xconf rồi mới propagate; không sửa tay property file. Sửa tay site.xconf thì phải chạy `xconfmanager -p`.
- `-t` chỉ BẮT BUỘC khi thêm property mới; sửa giá trị property đã có thì tùy chọn.
- `-s` đặt giá trị; `-p` propagate; `-d` hiển thị; `-F` bỏ qua cache/timestamp; `--reset` dùng hai dấu gạch ngang.
- Thứ tự trong site.xconf: thiết lập thủ công SAU `ConfigurationRef` của WCA thì thắng; TRƯỚC thì WCA thắng. Custom xconf nên nối vào CUỐI site.xconf.
- `jconsole.exe` không luôn kết nối được Windchill (service chạy user khác; remote JMX mặc định bị cấm) -> dùng `windchill wt.util.jmx.SMJconsole` (nối Server Manager).
- Đường dẫn MBean: qua SMJConsole là `com.ptc > Method Servers > MethodServer.[processID] > com.ptc`; nối thẳng Method Server chỉ là `com.ptc`.
- JMX-Administrators của Server Manager và Method Server độc lập nhau; thêm địa chỉ qua JConsole chỉ có hiệu lực tới khi restart trừ khi bấm `Save` ở node `Loader`.
- JConsole ít dùng để sửa property (xconfmanager phổ biến hơn); JConsole thường dùng để thiết lập/nhận alert.
- Log mặc định chỉ ERROR và FATAL. Không bật `log4j.rootLogger` ALL (quá nhiều dữ liệu); dùng `log4j.logger.[TargetLoggerName]=[DesiredLogLevel]`.
- Verbose property: bật ngắn hạn, có mục tiêu; để lâu tốn đĩa và giảm hiệu năng.
- Thư mục log (`logs` dưới thư mục cài) khác `WEB-INF` (file cấu hình log4j) khác `PTC_Logs` (con của SCC).
- `omitStackTrace=true` ẩn stack trace với user nhưng admin vẫn nhận nếu user chuyển báo cáo lỗi.
- SCC (thu thập cấu hình, gửi PTC Technical Support, chỉ site level) khác Windchill Performance Advisor (dữ liệu chẩn đoán + License Reporting, xác thực bằng SCN).
- Oracle: EM không gửi email nếu không có notification schedule hoặc có ô trống; alert critical mặc định (DB Down, Generic Alert Log Error Status, Tablespace Space Used) vẫn cần thiết lập email.
- SQL Server: xem log cần `securityadmin`; cấu hình Database Mail cần `sysadmin`; gửi mail cần `DatabaseMailUserRole` trong `msdb`.
- Log web: `error_log` (UNIX) vs `error.log` (Windows); `access.log` ghi mọi request, tĩnh lẫn động.
- Public tab đổi cho mọi user trừ người đã tự sửa home page; Private tab chỉ cho bản thân admin.
- Nguồn không nêu chi tiết "Java applet memory" dù có trong mục tiêu Module 3 [53].
