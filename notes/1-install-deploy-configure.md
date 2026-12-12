​# Windchill: Install, Deploy, and Configure Windchill - Ghi chú học tập

Nguồn: PTC Learning Connector course 126 (bản tiếng Anh), file `notes/source/1-install-deploy-configure.txt`. Hình ảnh bị lược bỏ; video là Brightcove, không có transcript. Mã [n] là số bài trong nguồn (một số số bị bỏ qua trong nguồn: 4, 26, 36, 61, 75 là trang tiêu đề module).

---

# MODULE: Introduction

## [1] Windchill: Install, Deploy, and Configure Windchill
- Trang bản quyền: Copyright © 2026 PTC Inc.; Last revised: October 2026. Không có nội dung kỹ thuật.

## [2] About this course
- Tổng quan: học kiến trúc nền tảng (platform architecture) và quy trình cài đặt Windchill; cấu hình file license; tóm tắt cách quản lý các dịch vụ (services) của Windchill.
- Khóa này KHÔNG áp dụng cho Windchill+ (not valid for Windchill+).
- Đối tượng: Windchill System Administrators cần/hướng dẫn cài đặt, cấp license và cấu hình Windchill.
- Điều kiện tiên quyết: khóa "Windchill: Overview".
- Năng lực (competencies): Windchill Architecture and Systems; Deployment and Configuration Options; Windchill Installation and Licensing; Manage Windchill Services.
- Bản dịch được làm bằng AI, có thể có sai sót nhỏ.
- Cuối mỗi bài tập (exercise) có video demo ngắn; nên làm bài tập trước rồi dùng video để đối chiếu.

## [3] Set up the training environment
- Task 1: Khởi chạy máy ảo (VM) của khóa học và start Windchill.
  1. Mở tab VM lab, làm theo các bước để provision VM (khoảng 10 phút để tạo).
  2. Double-click icon WindchillClient trên desktop; cửa sổ lệnh Windchill Client mở ra.
  3. Chờ khoảng 10 phút, Google Chrome tự mở trang đăng nhập riêng của PTC training.
- Thông tin thêm:
  - Link Windchill trên bookmarks bar của Chrome dẫn tới trang landing để sign in.
  - Windchill Client KHÔNG phải sản phẩm chính thức của PTC; chỉ tồn tại trong VM của PTC University. Nó là một batch script chờ Windchill sẵn sàng nhận kết nối client rồi mở Chrome.
  - Chrome là client dùng trong lớp; Firefox và Edge cũng có trong VM.
  - Muốn đăng nhập nhiều user cùng lúc: dùng trình duyệt khác (Firefox/Edge) hoặc cửa sổ incognito (Chrome) / private (Firefox, Edge).

---

# MODULE 1: Windchill Architecture and Systems

## [5] Objectives
- Admin cần đánh giá các thành phần kiến trúc cơ bản và các điều kiện tiên quyết. Sau phần này: thảo luận các thành phần kiến trúc Windchill; định nghĩa system requirements và prerequisites.

## [6] Windchill Architecture
- Windchill là kiến trúc đa tầng (multi-tier): có thể triển khai nhỏ trên một server duy nhất (tổ chức nhỏ), hoặc cấu hình High Availability trên hệ thống cụm (clustered) cho tổ chức lớn, phục vụ hàng nghìn người dùng toàn cầu.
- Ba lớp thường được biểu diễn:
  - Client Layer (lớp client): sản phẩm để truy cập Windchill, ví dụ CAD tương thích Windchill, Microsoft Word, Arbortext Editor, trình duyệt.
  - Application Layer (lớp ứng dụng): web server và application servers. Application servers chứa business logic, cung cấp giao diện tích hợp với hệ thống khác (vd. ERP) và chịu trách nhiệm lưu trữ nội dung (content storage). Web server cho phép kết nối web. Hai thành phần này là lõi công nghệ (technology core).
  - Database Layer (lớp CSDL): database server và LDAP (Lightweight Directory Access Protocol) server. Tầng database thường lưu metadata trong RDBMS như Oracle hoặc SQL Server.
- Kiến trúc hỗ trợ người dùng từ nhiều phòng ban, nhà cung cấp, đối tác sản xuất, cộng đồng khách hàng.
- Các thành phần server mức cao: Windchill client; web server; Windchill application server; database server; LDAP server; optional servers. Các thành phần này nằm ở application và database tiers.

## [7] The Windchill Client
- Client = PC, workstation hoặc phần mềm của cá nhân dùng để truy cập Windchill.
- Để đăng nhập: client cần truy cập mạng và trình duyệt web. Công cụ khác như phiên Creo Parametric hoặc Workgroup Manager cũng có thể là client thay trình duyệt. Windchill yêu cầu trình duyệt như Google Chrome, Mozilla Firefox, Microsoft Edge.
- Client cần: URL, Windchill server, user ID và password hợp lệ. Tùy chọn: email client để nhận notification, subscription, discussion email.
- Lần đầu đăng nhập có thể phải chấp nhận cảnh báo bảo mật.
- Luồng: người dùng nhập URL ứng dụng web Windchill từ trình duyệt, hoặc dùng Creo / workgroup manager; đều đi qua web server và servlet engine. Web server nhận request của client, phân tích (parse) URL và trả nội dung.

## [8] Web Server
- Web server cung cấp truy cập ứng dụng qua trình duyệt hoặc ứng dụng web-enabled. Nó host nội dung tĩnh (HTML, hình ảnh, JavaScript, stylesheet...) và cung cấp truy cập nội dung động do application server tạo qua servlet engine.
- Có thể cài web server trên application server trong cài đặt nguyên khối (monolithic).
- Ngoài ra web server có thể:
  - cài theo cấu hình reverse proxy để tăng bảo mật hoặc cân bằng tải (load balancing);
  - cài và cấu hình theo cụm (clustered): hai hoặc nhiều web server đứng sau load balancing switch (dự phòng/redundancy).

## [9] The Windchill Server
- Application Server gồm hai thành phần: Server Manager; Method Server với Tomcat Servlet Engine nhúng (embedded).
- Server Manager (trình quản lý server):
  - Ứng dụng Java do PTC phát triển, chạy trên mỗi application server trong một cấu hình.
  - Quản lý một hoặc nhiều method server, thông tin xác thực phiên người dùng (user session credentials) và các chức năng quản trị nền như: đồng bộ các cache giữa nhiều method server trên cùng host; đồng bộ cache qua các tiến trình server manager "chị em" trên các host vật lý khác trong cụm.
- Method Server:
  - Ứng dụng Java do PTC phát triển; xử lý mọi giao dịch của client và tương tác với database, LDAP server và có thể nhiều hệ thống khác. Thực hiện mọi việc tạo nội dung động cho người dùng hoặc hệ thống back-end.
- Tomcat servlet engine:
  - Đi kèm Windchill, nhúng trong method server. Xử lý request servlet và JSP nhận từ web server, tạo response và trả lại web server.
  - Có thể cấu hình nhiều method server process trên mỗi host để tăng khả năng mở rộng vật lý. Khi có nhiều method server, thường cấu hình một cái là background method server.
- Background method server (method server nền): bản triển khai chuyên biệt của method server, chỉ dành cho các tác vụ hệ thống back-end:
  - Lan truyền tác vụ workflow (Workflow queue processing)
  - Gửi/nhận dữ liệu với message queues
  - Tạo dữ liệu visualization (xử lý WVS publishing jobs)
  - Lập chỉ mục (indexing) dữ liệu mới tạo và đã sửa
  - Lý do: cho phép chuyển xử lý giao dịch back-end sang một tiến trình vật lý riêng, tách khỏi xử lý người dùng thông thường.

## [10] Database Server
- Là kho CSDL cho metadata Windchill, tạo tầng lưu trữ bền vững (persistence tier). File nội dung (content files) cũng có thể lưu trong database, nhưng thường được tham chiếu và lưu nơi khác trên mạng, gọi là Vault.

## [11] LDAP
- Windchill hỗ trợ dịch vụ thư mục LDAP tương thích V3 (một hoặc nhiều) cho hai mục đích: lưu quản trị user và group; lưu thông tin cấu hình riêng của ứng dụng.
- Không có giới hạn cụ thể về số instance LDAP tích hợp cho quản trị user/group.
- Hỗ trợ nhiều cấu hình LDAP; ví dụ: xác thực trên LDAP doanh nghiệp (corporate) nhưng giữ tài khoản riêng của ứng dụng trong LDAP cục bộ.

## [12] Optional Servers
Phần lớn là tùy chọn - không dùng tính năng thì không cần server. Ví dụ:
- Indexing server: dùng Solr cho tìm kiếm toàn văn (full-text search) metadata và nội dung đối tượng. Indexing server và visualization worker là hai thành phần có thể down mà không chặn truy cập của người dùng, dù một số tính năng sẽ không dùng được.
- Enterprise directory server (vd. Microsoft Active Directory) để xác thực user; người dùng giữ một login/password cho mọi ứng dụng doanh nghiệp. Nếu không có, có thể lưu user Windchill trong directory server hoặc Administrative Directory.
- Visualization workers: quét file nội dung Windchill và tạo biểu diễn xem nhẹ (lightweight viewable); Creo View đọc được để xem, review, thảo luận, markup mà không cần ứng dụng tác giả gốc.
- Windchill Business Reporting: dùng ứng dụng báo cáo bên thứ ba làm việc với dữ liệu Windchill.
- File Servers and Replication: giải quyết hiệu năng upload/download nội dung lớn qua WAN.
- ThingWorx Navigate: sản phẩm client và server tùy chọn dựa trên ThingWorx, tích hợp Windchill, cung cấp ứng dụng đơn giản theo vai trò truy cập dữ liệu Windchill PLM.

## [13] Knowledge check (QUIZ)
Q1 [chọn nhiều]: Windchill Application Server là sự kết hợp của các thành phần nào? Lựa chọn: Web Server; Method Server; Tomcat; Client; Server Manager.
- Đáp án suy từ nội dung bài: Method Server, Tomcat, Server Manager (căn cứ [9]: Server Manager + Method Server với Tomcat nhúng). Web Server và Client thuộc các thành phần khác ([6], [7], [8]).

Q2 [chọn nhiều]: Nội dung file ứng dụng được lưu ở đâu trong Windchill? Lựa chọn: Database; Vault; LDAP; Application Server; Web Server.
- Đáp án suy từ nội dung bài: Vault (căn cứ [10]); Database cũng có thể lưu content files ("may also be stored in the database") nên chưa chắc chỉ chọn Vault. [6] cũng nói application server chịu trách nhiệm content storage. Chưa chắc.

## [14] System Requirements
- Các nhóm: Operating system, Prerequisite software, Database, Minimum sizing, Browser requirements.
- Cần xác minh kích thước tối thiểu và phần mềm hệ điều hành lõi trước khi cài; rà soát các prerequisite để cài và truy cập ứng dụng. Điều này quan trọng để dựng môi trường production thành công.

## [15] Operating System Requirements
- Hỗ trợ Microsoft Windows Server và Red Hat Enterprise Linux cho triển khai doanh nghiệp.
- Khi cài Windchill trên hệ điều hành kiểu Linux dùng cổng chuẩn (standard ports): Apache và LDAP phải được cài bằng tài khoản ROOT.
- Phiên bản hỗ trợ: PTC Release Advisor, https://www.ptc.com/en/support/release-advisor.
- Windows bản desktop được hỗ trợ cho phát triển và kiểm thử Windchill nhưng KHÔNG dùng trong production.

## [16] Prerequisite Software
- Trước khi cài: bảo đảm Java và web server được hỗ trợ đã có trên server. Phần mềm tiên quyết: Java, tổ hợp web server/Servlet Engine, LDAP, và database.
- Nếu cài qua PTC Solution Installer (PSI) thì không cần cài web server (PSI tự lo).
- Có thể nối Windchill với các thành phần sẵn có (xác thực user, lưu dữ liệu); phải cung cấp chi tiết khi cài.

## [17] Database Requirements
- Hỗ trợ Oracle và Microsoft SQL Server.

## [18] LDAP Requirements
- Cần Default LDAP (có thể là Microsoft Active Directory hoặc LDAP server tương thích V3 khác) để quản lý user Windchill.
- Hỗ trợ Active Directory và mọi dịch vụ thư mục doanh nghiệp tương thích LDAP v3 làm LDAP directory server.

## [19] Client Requirements
- Thành phần client bắt buộc: trình duyệt web và Java plugin (theo nguồn). Trình duyệt hỗ trợ: Microsoft Edge, Mozilla Firefox, Google Chrome, Apple Safari.

## [20] Hardware Size Requirements
- Sizing guide chỉ là ước lượng tài nguyên phần cứng. Bảng sau là mức tối thiểu khuyến nghị theo số weighted active users (nguồn trình bày dạng cột: số user, Cores, Memory; ở đây hiểu cột đầu là số weighted active users; đơn vị Memory là GB theo [25]).

Application Server Sizing

| Weighted active users | Cores | Memory (GB) |
|---|---|---|
| 50 | 2 | 8 |
| 100 | 2 | 12 |
| 200 | 3 | 17 |
| 300 | 4 | 17 |
| 400 | 6 | 17 |
| 500 | 7 | 22 |
| 600 | 8 | 27 |

Database Server Sizing

| Weighted active users | Cores | Memory (GB) |
|---|---|---|
| 50 | 3 | 8 |
| 100 | 5 | 8 |
| 200 | 5 | 8 |
| 300 | 6 | 8 |
| 400 | 6 | 9 |
| 500 | 8 | 14 |
| 600 | 9 | 14 |

- Sizing phụ thuộc workload khách hàng và cân nhắc kiến trúc. Chi tiết: technical brief "Hardware Sizing Guidelines" trên PTC Support.
- Môi trường monolithic: cộng số CPU (core) và memory của application tier với database tier.
- Nên nhờ PTC Global Services và PTC Enterprise Deployment Center để có khuyến nghị tinh chỉnh.

## [21] Determine Weighted Active Users
- Sizing của PTC dựa trên "weighted active user" (người dùng hoạt động có trọng số): xác định số người dùng đồng thời (concurrent) và áp hệ số trọng số trung bình theo vai trò. Ví dụ: người dùng tạo và upload tài liệu có hệ số chuẩn 1.0; người dùng thường làm việc với dữ liệu CAD cỡ vừa có hệ số 3.0. Lý do: bù khác biệt lớn giữa giao dịch đơn giản và phức tạp, tức khác biệt tải server.
- Công thức:
  - A = (3 x Y) + Z (A: số weighted active users)
  - Y = W x 0.30 (Y: số CAD user đang hoạt động)
  - Z = X x 0.20 (Z: số non-CAD user đang hoạt động)
  - W = số CAD user hệ thống cần hỗ trợ; X = số non-CAD user hệ thống cần hỗ trợ.
- Cách khác: technical brief "Windchill Server Hardware Sizing Guidelines" (concurrent users so với weighted active users).

## [22] Exercise 1: Examine the Windchill PLM Release Matrix
Task 1 (dùng trình duyệt ngoài VM):
1. Vào https://www.ptc.com/en/support/release-advisor.
2. Click Accept All Cookies nếu được hỏi.
3. Sign in bằng cùng PTC username/password dùng cho khóa học.
4. Chọn Windchill trong Product Family list.
5. Chọn Windchill PLM trong Product list.
6. Chọn phiên bản Windchill (nếu không biết, kéo xuống cuối danh sách chọn bản mới nhất).
7. Click Add, rồi Next.
8. Click link Release Matrix gần đầu màn hình.
9. Cuộn tới PTCProduct Interoperability: phiên bản sản phẩm PTC khác tích hợp được với Windchill PLM (vd. Creo, Codebeamer, Navigate).
10. Cuộn tới Operating Systems: Windchill Server chỉ hỗ trợ trên nền tảng server (Red Hat Linux, Windows Server); desktop (Windows desktop, macOS) được hỗ trợ làm Windchill client.
11. Cuộn tới Application Compatibility: phiên bản sản phẩm bên thứ ba được hỗ trợ (trình duyệt, database, indexing engine, Java, servlet engine, web server).
12. Đóng trình duyệt.
- Tài khoản PTC miễn phí dùng được Release Advisor; không cần mua sản phẩm PTC.

## [23] Design challenge
- Công ty A cần server cho 1,200 user tổng: 800 non-CAD, 400 CAD. Xác định số CPU và RAM cho Windchill Application Server, dùng Reference/Calculations sheet.

## [24] Reference/Calculations Sheet
- Điền W, X; Y = W x 0.30; Z = X x 0.20; A = (3 x Y) + Z. Cùng giải thích trọng số 1.0 / 3.0 như [21].

## [25] Design challenge: Answer
- W = 400, X = 800. Y = 400 x 0.3 = 120. Z = 800 x 0.20 = 160. A = (3 x 120) + 160 = 520.
- Theo bảng [20], 520 weighted active users cần: application server 7 cores và 22 GB RAM; database server 8 cores và 14 GB RAM.
- Đáp án chi tiết hơn: technical brief Hardware Sizing Guidelines hoặc PTC Enterprise Development Center (nguồn viết "Development" ở đây, "Deployment" ở [20]).

---

# MODULE 2: Deployment and Configuration Options

## [27] Objectives
- Thảo luận các tùy chọn triển khai (deployment options); định nghĩa các tùy chọn cấu hình (configuration options).

## [28] Highlights
- Khi mua Windchill có quyết định cơ bản về cách triển khai và quản lý. Ba lựa chọn chính: on-premise, cloud do bên thứ ba, hoặc dịch vụ Windchill+.
- Khi chọn kiến trúc triển khai, cân nhắc các tùy chọn cấu hình phù hợp.

## [29] On-Premise Deployment
- Host và quản lý phần mềm Windchill trên server tại cơ sở của bạn; bạn chịu trách nhiệm hạ tầng, hỗ trợ ứng dụng và hiệu năng.
- Có thể tự triển khai hoặc thuê PTC Global Services (hoặc đối tác PTC được chứng nhận) quản lý triển khai trên server công ty.
- Phù hợp công ty có tổ chức IT mạnh và muốn tự kiểm soát nội bộ.

## [30] Third-Party Cloud Deployment
- Windchill được triển khai, host và quản lý trên server bên thứ ba, thường là public cloud như Microsoft Azure, AWS hoặc "Infrastructure as a Service" khác.
- Tự triển khai hoặc dùng PTC Global Services / đối tác chứng nhận.
- Phù hợp để giảm chi phí hạ tầng, linh hoạt thêm/bớt phần cứng theo nhu cầu, trả tiền theo mức dùng.

## [31] Windchill+
- PTC cung cấp deployment dạng managed-services: host giải pháp Windchill trong môi trường an toàn trên commercial cloud và thực hiện quản lý ứng dụng, tinh chỉnh hiệu năng, cập nhật liên tục.
- Lợi ích: tăng tốc triển khai, giảm chi phí và yêu cầu IT, bảo đảm hiệu năng liên tục.
- Phù hợp công ty khó triển khai/duy trì ứng dụng doanh nghiệp, hoặc lo ngại gánh nặng IT và chuyên môn.
- PTC (vendor) chịu trách nhiệm bảo trì ứng dụng, hỗ trợ, bảo mật, tuân thủ (compliance), khôi phục thảm họa (disaster recovery) và nâng cấp (upgrades).

## [32] Monolithic (Single-Tier) Configuration
- Cài đơn giản nhất: mọi thành phần kiến trúc trên cùng một hệ điều hành/phần cứng vật lý.
- Chủ yếu cho khách hàng nhỏ và môi trường development/testing.
- Trong production thường bị quá tải do các tiến trình cạnh tranh tài nguyên, đặc biệt giữa Oracle và Windchill software stack. PTC thường không khuyến nghị cho khách hàng có hơn 100 named users.

## [33] Multi-Tiered
- Khách hàng tách các lớp để đáp ứng yêu cầu bảo mật, phân tách trách nhiệm ứng dụng, khả năng mở rộng từng thành phần.
- Có thể scale theo chiều dọc (vertically) và ngang (horizontally).
- PTC khuyến nghị tách web và application server khỏi database server cho MỌI cấu hình production.
- Thường tách application tier khỏi web server, dùng reverse proxy hoặc web server độc lập trong DMZ để bảo mật hơn: người dùng truy cập server được bảo vệ trước khi tới application servers.

## [34] Clustered Configuration
- Cluster: nhóm máy tính truy cập độc lập hoặc như một đơn vị; quản lý chung và tham gia quản lý workload. Dùng chủ yếu cho scalability, failover, load balancing. Khi một node/application server lỗi, các server khác trong cụm gánh tải.
- Chủ yếu cho khách hàng lớn. Cấu hình điển hình gồm năm phân đoạn: load balancing router; một hoặc nhiều Windchill server bổ sung; LDAP server; Primary Cache server; persistence storage server.
- Load balancing router nhận request từ client và phân phối cho một trong các Windchill server; với mạng còn lại nó trông như một Windchill server duy nhất.
- Các Windchill server trong cụm giống server Windchill tự trị đơn giản, nhưng chia sẻ database và cơ chế caching với thành viên khác. Một server có thể chỉ định là "Primary Cache", chịu trách nhiệm đồng bộ cache trên mọi client cache. Tiến trình server manager quản lý caching trên mỗi node. Các server dùng chung một tên DNS để hướng client tới cụm thay vì từng server riêng cho các request sau.
- Quan hệ web server - application server có thể one-to-one hoặc one-to-many; cụm lớn có thể dùng hai web server với ba hoặc nhiều application server gắn với cả hai. Lựa chọn thường do yêu cầu bảo mật khách hàng, không phải do nhu cầu vật lý. Cụm dùng một database duy nhất lưu dữ liệu persistence cho cả cụm.
- Giống application server, database cũng có thể theo cụm để tăng độ tin cậy.
- Cài Critical Patch Set (CPS) trên cụm: cách khuyến nghị là áp CPS cho một node rồi clone node đó sang các hệ thống khác.

## [35] What are the advantages of a cluster configuration over a single server?
- Ưu điểm chính: tăng hiệu năng, khả năng mở rộng, độ tin cậy.
  - Hiệu năng: các tiến trình server Windchill ít cạnh tranh hơn trên một node.
  - Mở rộng: tải tăng thì thêm Windchill server.
  - Tin cậy: một server lỗi thì request chuyển sang các server còn lại.

---

# MODULE 3: Windchill Installation and Licensing

## [37] Objectives
- Xem tổng quan quy trình cài; thảo luận lập kế hoạch cài; khám phá các loại cài đặt (installation types); định nghĩa prerequisites; xem PTC Solution Installer; triển khai Windchill License.

## [38] Windchill Installation Process Overview
Cài đặt là quy trình ba bước:
1. Installation Planning and Prerequisite: mô tả giải pháp định cài, máy sẽ cài (mọi server), yêu cầu client, database dùng, thư mục staging; kiểm tra cấu hình prerequisite.
2. Run the Installers: dùng PSI để cài giải pháp và module bổ sung. PSI là chương trình cài đặt đơn lẻ; cho chọn sản phẩm Windchill và platform components rồi hỏi thông tin cần thiết.
3. Advance Configuration: lấy và cấu hình license; tùy nhu cầu cấu hình thêm, ví dụ cài Windchill File Server ở site từ xa hoặc cấu hình Windchill service thành Windows service.
- Tham khảo mục Advanced Configuration trong Windchill Installation and Configuration guide.

## [39] Installation Planning
Trước khi cài:
- Có mục tiêu rõ về giải pháp (cả giải pháp hay một sản phẩm).
- Biết loại cài đặt: update, upgrade hay fresh installation.
- Chọn database trước khi cài và dùng database mới hay có sẵn. PSI có thể tạo database cho bạn. Nếu dùng database có sẵn phải đảm bảo cấu hình/yêu cầu nhất định. PSI sẽ hỏi thông tin database.
- Rà soát software matrices, xác minh system requirements.
Sau khi xác định giải pháp và database:
- Xác định máy dùng cho triển khai.
- Rà soát software matrices (lặp lại trong nguồn).
- Rà soát các platform component và tính năng bắt buộc/tùy chọn muốn dùng.
- Đặt quyền phù hợp, quyền quản trị và (nếu có) security clearance để hoàn tất cài.
- Tham khảo Windchill Installation and Configuration guide.

## [40] Knowledge check (QUIZ)
Q1 [chọn nhiều]: Thành phần nào bắt buộc để cài Windchill? Lựa chọn: JDK; Database; LDAP Server; Apache.
- Đáp án suy từ nội dung bài: JDK, Database, LDAP Server (căn cứ [16], [18]: Java, LDAP, database là prerequisite). Apache: [16] nêu tổ hợp web server/Servlet Engine là prerequisite nhưng nói nếu cài qua PSI thì PSI lo web server; vì vậy Apache chưa chắc.

## [41] Installation Prerequisites
Tối thiểu trước khi chạy PSI:
- Set permission levels: phải có quyền administrator.
- Set thư mục cài đặt trên Windows để server chạy được như Windows service.
- Chọn staging directory phù hợp: PSI dùng vùng staging chung nơi image đã tải trước. Có thể là vị trí trên máy local hoặc mapped network drive.
  - Cài multi-tier: chạy PSI trên database server trước, rồi trên application server. Phải tạo staging area trên mỗi server, hoặc dùng network drive map tới từng máy với quyền read và write cho cả hai.
- Tắt các tính năng bảo mật có thể cản PSI:
  - Trên Windows server phải tắt Windows Firewall và Internet Explorer Enhanced Security Configuration. Tắt IE ESC để tiếp tục cài mà không phải cài từng thành phần trước; tắt Windows Firewall để tránh vấn đề quyền truy cập trên các port Windchill dùng khi cài.
- Cấu hình Windchill cho Arbortext Publishing Engine (PE).
- Chuẩn bị Enterprise LDAP cho Data Load: nếu kết nối enterprise LDAP qua PSI và muốn load base data, xác minh KHÔNG có group out-of-the-box sau ở bất kỳ repository nào khi chỉ định "Base Distinguished Name of Enterprise User Entries": Administrators; Attribute Administrators; Experience Manager Administrators; Replication Managers; Type Administrators; Workflow Administrators; Workflow Authors.
- Chuẩn bị Enterprise LDAP Active Directory (chi tiết không có trong nguồn).
- Cấu hình tuân thủ IPv6: giải pháp IPv6 compliant gửi/nhận gói IPv6 với IPv6 client; dùng địa chỉ IPv6 và tính năng có sẵn qua API. Nhiều ứng dụng bên thứ ba chưa hỗ trợ IPv6 nên site dùng IPv6 phải có Windchill server dual-stack (IPv4/IPv6) để tích hợp ứng dụng IPv4.
- UNIX settings: cần X Windows session hiển thị được xterm; cài ứng dụng xterm; shell limit số file descriptor mở tối đa tối thiểu 4,096.
- Verify Server Time and Date: một số sản phẩm bên thứ ba dùng timestamp của solution server; cần giờ chính xác để cài đúng.

## [42] PTC Solution Installer
- PSI là ứng dụng desktop nhỏ đơn giản hóa cài đặt giải pháp Windchill; dùng cho fresh install, update, upgrade. Chọn sản phẩm Windchill và platform components, PSI hỏi thông tin cần thiết. Tùy độ phức tạp, có thể cần bước cấu hình thủ công.
- PSI sẽ hỏi: PTC Solution và optional products; platform components/tính năng bắt buộc và tùy chọn; cấu hình/cài đặt bổ sung (ngôn ngữ, cài đặt admin, thư mục cài và staging, data và LDAP).

## [43] Exercise 2: Explore the PSI User Interface
Task 1:
1. Duyệt tới `W:\WCSA-ICOV-Lab-Files\MED-60702-CD-131_13-1-2-0_PTC-Solution-Installer`.
2. Double-click `setup.vbs`.
3. Chọn ngôn ngữ mặc định, OK. (Tùy chọn: xem tài liệu liên kết.) Next.
4. Chấp nhận license agreement, Next. Chọn "I have read the above statement".
5. Màn hình Install Type Options: chọn New Product Installation, Next (nút Next xám cho tới khi chọn loại cài).
6. Màn hình Select Product: chọn Windchill PDMLink và Windchill ProjectLink, Next. (Một số sản phẩm có thể cài standalone bằng checkbox Standalone Product.) Next.
7. Màn hình optional products: chọn Windchill Platform Structures; Windchill Information Modeler; Creo View Desktop; Thumbnail Generator and Viewable Compression Utilities. Next.
8. Xác minh: Java Development Kit (JDK) - Configure to an existing local installation; HTTP Server - Install and Configure; Database Software - Oracle. Next.
9. Xác minh danh sách sản phẩm; trên cùng màn hình summary chọn checkbox Enable Remote File Server Support (tính năng tùy chọn). Next.
10. Database configuration options: Database - Use Existing Database; Database Installation User - Create New User. Next.
11. Installation Name: `PTCPLM`. Next.
12. Màn hình installation directory locations, kiểm tra:
    - Base Installation Directory: `C:\ptc\Windchill_13.1`
    - Installation Directory for Windchill: `C:\ptc\Windchill_13.1\Windchill`
    - Select Java 11 Directory for Windchill: `C:\Program Files\Java\jdk-21.0.10` (đúng như nguồn ghi: nhãn "Java 11" nhưng đường dẫn jdk-21.0.10)
    - Installation Directory for PTC HTTP Server: `C:\ptc\Windchill_13.1\HTTPServer`
    - Installation Directory for Oracle Configuration Utility: `C:\ptc\Windchill_13.1\ocu`
    - Next.
13. Nếu gặp cửa sổ "Validation Failed": đặt System environment variable `WT_HOME` = `C:\ptc\Windchill_13.1\Windchill-Test`; dừng rồi chạy lại `setup.vbs`; thay giá trị field "*Installation Directory for Windchill" bằng `C:\ptc\Windchill_13.1\Windchill-Test`.
14. Web server and servlet engine: nhập `ptc-training.ptc.com` vào Web Server DNS Registered Host Name (nếu cần); HTTP Port Number = `8080`. Next.
15. Preferred language: chọn French và German. Next.
16. LDAP configuration: Base Distinguished Name for LDAP Users = `o=ptc`; LDAP Server Host Name = `ptc-training.ptc.com`; LDAP Password = `admin`. Next. Cuộn xuống xem thêm thuộc tính LDAP, giữ mặc định, Next. (Nếu dùng Enterprise LDAP server thì bật tùy chọn và nhập chi tiết tương ứng.)
17. Chọn dataset để load. Data loading khởi tạo và điền database Windchill bằng base data hoặc demonstration data. Base data của mọi sản phẩm Windchill đã cài PHẢI được load trước khi dùng Windchill. Với training giữ mặc định, Next.
18. Database information: bảo đảm checkbox Enable Multibyte character set storage được chọn; Oracle hostname `ptc-training.ptc.com`; 'SYSTEM' Account Password `manager`; User Name `installpds1`; password `installpds1` (nhập 2 lần). Không tiếp tục được nếu credential sai hoặc installer không kết nối được database; nếu cần, start database listener service từ Windows Services. Next.
19. Licensing: chọn Configure Licensing later, Next.
20. Administrative user settings: Site Administrator User Name `wcadmin1`; Site Administrator Password `wcadmin1`. Next.
21. Enter Administrative Settings For Your Solution: Initial Organization Name `PTC`; Organization Internet Domain Name `ptc-training.ptc.com`. Nếu cài Windchill+ development system, organization internet domain phải là `ptcmscloud.com`. Next.
22. Chỗ tạo product icons: giữ mặc định, Next.
23. PSI điền vị trí staging area từ nơi nó được chạy; có thể thêm/copy mọi installer cần vào staging. PSI không tìm thấy installer cho các thành phần liệt kê - cần copy installer vào staging directory (trừ installer của PSI).
24. Click Cancel and Quit (bài này chỉ khám phá UI, không cài thật).
- Kết quả: đi qua workflow PSI; cấu hình các thiết lập chính (database, web server, LDAP, ngôn ngữ, tài khoản admin).

## [44] Installation of Log Files
- Log nằm ở `<installation directory>/installer/logs`. Thường 2 file mỗi phiên cài:
  - `<installer short name>_InstallLog.xml`
  - `<installer short name>_PtcInstall.log`
- Chạy lại cùng installer vào cùng thư mục: log cũ được backup và đổi tên thêm số thứ tự bắt đầu từ 000. Ví dụ lần đầu: `WNC_InstallLog.000.xml`, `WNC_PtcInstall.000.log`.
- Cho tới khi click Install trên panel Installation Summary, log ghi vào thư mục tạm do hệ điều hành điều khiển:
  - Windows: biến môi trường `%TMP%` (thường mặc định `Local Settings\Temp` của user trong User Profile; ví dụ `d:\User Profiles\<userid.domain>\Local Settings\Temp`).
  - UNIX: tạm ghi vào `/var/tmp` hoặc `/tmp` (tùy JVM). Nếu installer không có quyền ghi vào thư mục tạm, nó ghi `<installer short name>_InstallLog.xml` vào thư mục `<HOME>` của user, còn `<installer short name>_PtcInstall.log` được giữ trong bộ nhớ cho đến khi cả hai được ghi vào `<Windchill>/installer/logs`. Nếu cài thất bại trước khi click Install và installer không có quyền ghi vào thư mục tạm, KHÔNG có file `_PtcInstall.log`.
- Khi có sự cố: ghi lại vị trí log và sẵn sàng gửi cho PTC Technical Support.

## [45] Recover an Installation
- Nếu cài thất bại và chạy lại PSI trên cùng máy, có thể phục hồi (recover) từ điểm lỗi sau khi sửa nguyên nhân.
Các bước:
1. Chạy PSI.
2. Màn hình đầu có logo PTC: chọn ngôn ngữ installer, Next.
3. Xem Before You Begin, Next.
4. Xem license, người phù hợp chấp nhận, Next.
5. Thông báo "Recover Failed Installation": Yes để recover lần cài thất bại gần nhất; nếu có nhiều lần thì No và sang màn hình tiếp.
6. Nếu chọn Yes ở bước 5: kiểm tra thông tin cài và sửa thông tin gây lỗi. Nếu chọn No: chọn Recover, Next.
7. Chọn installation cần hoàn tất, Next.
8. Kiểm tra thông tin cài và sửa thông tin gây lỗi.

## [46] Review the Installation Summary
- Có thể xem chi tiết cài đặt trong và sau khi cài. Panel PSI cho xem giá trị bạn chỉ định và giá trị mặc định; trang summary cho biết dung lượng đĩa ước tính. Có thể lưu để tham khảo.
- Hai file lưu trên máy local: `\installer\PTCSolnInstaller-installer.properties` và bản HTML `\installer\Summary.html` (nguồn viết "summary.html" ở phần văn bản và "Summary.html" ở đường dẫn).

## [47] Knowledge check (QUIZ)
Q1: Đúng hay sai? Người dùng Windchill có thể thay đổi ngôn ngữ hiển thị UI của Windchill. Lựa chọn: True; False.
- Đáp án suy từ nội dung bài: chưa chắc. Nguồn chỉ nói ở [43] bước chọn "preferred language" (French, German) khi cài; không có nội dung nào nói trực tiếp người dùng tự đổi ngôn ngữ UI.

## [48] Windchill License
- Windchill cần license hợp lệ để chạy. File license bị khóa theo server qua serverID duy nhất, bất kể cấu hình (Monolithic / Cluster).
- License chứa mọi entitlement. User được cấp license qua thành viên license group; truy cập tính năng bị giới hạn theo số license đã mua.

## [49] Obtain a Windchill License File
- License có thể lấy và quản lý online hoặc thủ công.
- Online: có thể import tự động khi cài bằng PSI bằng cách cung cấp PTC credentials và activation ID. Khi có kết nối online, lúc khởi động và mỗi 24 giờ Windchill đồng bộ với hệ thống PTC backend và kiểm tra license hợp lệ; thay đổi entitlement được quản lý tự động.
- Thủ công: import file license bằng Windchill License Management utility; thay đổi subscription/entitlement phải quản lý thủ công.
- Admin phải thêm user vào license group tương ứng để cấp entitlement; user mới dùng được tính năng theo định nghĩa license.
- Triển khai license lên server: online qua License Management utility tích hợp, hoặc offline bằng cách lấy và tải file license trong ứng dụng Manage Licensing.

## [50] License Types
- Perpetual license: mua xong không cần gia hạn; hỗ trợ mô hình Named license.
- Subscription license: hiệu lực trong thời hạn cố định; hết hạn thì gia hạn thêm một kỳ cố định; hỗ trợ cả hai mô hình Named và Active Daily User.

## [51] PTC Subscription
- Subscription là cách truy cập license phần mềm PTC theo mô hình trả theo mức dùng (pay-as-you-go) thay vì một khoản mua trả trước lớn.
- Trong thời gian subscription còn có: bản phát hành mới, bảo trì liên tục, cập nhật bảo mật; nếu PTC thông báo lỗ hổng ảnh hưởng Windchill, phải làm theo khuyến nghị PTC (workaround, maintenance release, patch); khả năng thay đổi capabilities; eLearning tự học theo yêu cầu; hỗ trợ có trợ giúp (remote desktop diagnostics, kỹ sư đa ngôn ngữ, eSupport); hỗ trợ chủ động, kết nối thông minh.
- Benefits liệt kê: New releases (Long-Term Support Release là phương tiện ưu tiên để đưa chức năng mới của Windchill), Ongoing maintenance, Security updates, eLearning content, Assisted support.

## [52] License Model
- Mọi user phải được admin cấp license qua thành viên license group tương ứng. Hai mô hình: Named User License và Active Daily User License.
- Named User Licenses: số user được cấp bị giới hạn bằng số named user license đã mua. Ví dụ: số license PDMLink là 10 thì admin chỉ thêm được 10 user vào group; vượt số lượng thì không thêm user vào group PDMLink được.
- Active Daily User License (ADU): không giới hạn số user được cấp entitlement; giới hạn áp dụng lúc user truy cập ứng dụng. Nếu vượt giới hạn ADU, user nhận thông báo lỗi thiếu license phù hợp. Ví dụ: user thuộc group ADU và còn license count thì đăng nhập được; nhưng nếu số user vượt số entitled count của tính năng ADU thì user không đăng nhập được.

## [53] License Management Utility
- Cho phép: activate licenses; renew a license; track license consumption; save license settings; view license notifications; generate reports.
- Vị trí: Site > Utilities > License Management.

## [54] View License Information
- Sau khi activate thành công, các tính năng license đã mua hiển thị ở tab License Information của License Management utility. Nếu online, Windchill đồng bộ với PTC backend mỗi 24 giờ để kiểm tra thay đổi entitlement; thay đổi xem ở bảng License Details.
- Bảng License Details hiển thị: tên, tổng số lượng, số lượng còn lại sau tiêu thụ, ngày hết hạn của tính năng license.
- Nếu available count = 0 nghĩa là đã vượt số license; admin không thêm được user vào license group đó.

## [55] License Notification
- Tab License Notifications xem mọi thông báo liên quan license.
- Thành viên Administrators group nhận thông báo lúc đăng nhập khi: license file sẽ hết hạn trong 30 ngày; Windchill chưa cấu hình license hợp lệ; license đã cấu hình đã hết hạn.
- Có icon chuông (bell icon) trên trang trình duyệt Windchill báo sắp hết hạn, như nhắc nhở thường trực để admin gia hạn. Click chuông để tới tab License Notifications.

## [56] License Report
- Tạo license usage report ở tab Report: chọn khoảng thời gian trong danh sách Select Period và click Generate.
- Báo cáo `LicensingReport.html` gồm:
  - General Information: Reporting Period; Registered Users (số user có quyền truy cập theo cấu hình JNDI adapter); Total Active Users (số active user định nghĩa trong bảng WTUser); Active Users in the past 30 days; Deleted Users; Disconnected Users.
  - License Usage Summary: license group đang hoạt động, số user mỗi group, tổng license, số license đã dùng.
  - Detailed License Usage: loại license mỗi active user dùng.
  - Active Daily License Usage Summary Info: số user đồng thời tối đa trong một ngày theo license group trong một tuần.
  - Detailed Active User License Usage: số lần dùng theo user theo license group trong một tuần.
  - License Feature Usage: tên license, tên feature, tổng license count, available count, loại license, ngày hết hạn, đã hết hạn hay chưa, tên license group, kích thước license group.

## [57] The License Management UI
- Tab Settings của License Management utility: kích hoạt license bằng một trong hai cách.
- Retrieve license online (kích hoạt tự động): click tùy chọn; trang làm mới với các trường:
  - PTC Username; PTC Password.
  - Retry Attempts: số lần tối đa Windchill server thử liên hệ PTC backend để kiểm tra thay đổi entitlement; giá trị 1 đến 20; mặc định 5.
  - Retry Interval: khoảng thời gian (phút) giữa các lần thử; giá trị 1 đến 30; mặc định 5 phút.
  - Lưu settings và click nút Get License. PTC backend xử lý yêu cầu và trả response; license tự kích hoạt trong Windchill và thêm bản ghi mới vào bảng ở tab License Information.
- Import license from a file (kích hoạt thủ công): yêu cầu file license cho host của bạn. Vào eSupport > tab Tools trên website PTC; trong License Management chọn PTC Licensing Tool để mở PTC License and Delivery portal và nhập thông tin. Portal xử lý, file capability response được tải về vị trí mặc định; sau đó upload file capability response để kích hoạt license trong Windchill.

## [58] Manage Licenses for Test and Development Systems
- Instance không production (Test, Development) cũng cần license file; quy trình lấy giống nhau.
- Có thể thiết lập nhiều instance Test/Dev và lấy license file cho từng cái. Có thể đổi số lượng phân bổ, chia license đã mua cho số instance Dev/Test tùy ý; nhưng mức tiêu thụ (consumption) không được vượt tổng số lượng đã mua.
- Khi rehost môi trường Windchill: hệ thống được gán host ID mới cho licensing. Nếu đã thiết lập online retrieval, sẽ tự nhận license file mới; nếu không, phải lấy từ PTC License and Delivery Portal.

## [59] License Validation
- Windchill đồng bộ với PTC backend và kiểm tra license hợp lệ. Nếu license không hợp lệ hoặc subscription hết hạn, Windchill shut down. License file có sẵn 30-day grace period (thời gian ân hạn 30 ngày).
- Ví dụ: mua MPMLink 12 tháng thì file license cấp là 13 tháng. Nếu không gia hạn, Windchill sẽ shut down khi hết kỳ. Ngoài ra có grace period sáu giờ (six hours) để lấy và bật file license; nếu admin không làm được thì Windchill shut down. Trong môi trường cluster, Windchill shut down trên tất cả các node.
- PTC License Management portal được gọi là "PTC backend system"; ở đây có thể tạo capability response thủ công và quản lý vòng đời license.
- (Lưu ý: nguồn nêu cả "30-day grace period" lẫn "grace period of six hours"; nguồn không giải thích thêm sự khác biệt ngoài ví dụ 13 tháng/12 tháng.)

## [60] Knowledge check (QUIZ)
Q1: Bạn muốn cấp nhóm user nào vào Active Daily User license group? Lựa chọn: Light Users Group; Heavy Users Group.
- Đáp án suy từ nội dung bài: chưa chắc. Nguồn [52] chỉ nói ADU không giới hạn số user được cấp entitlement, giới hạn áp lúc truy cập; nguồn không nói rõ nhóm light hay heavy.

---

# MODULE 4: Manage Windchill Services

## [62] Objectives
- Xác định các thành phần Windchill và dịch vụ hệ điều hành tương ứng.

## [63] Windchill Services
- Mỗi thành phần tạo một hoặc nhiều tiến trình hệ điều hành khi cài. Thành phần chính: Web Server (vd. Apache); LDAP Server; Database (Oracle hoặc SQL Server); Windchill Servers (Server Manager và Method Server).
- Apache và LDAP Server khi start mỗi cái chỉ khởi tạo một process/service.
- Oracle tạo nhiều service; để Windchill chạy cần start thành công: Oracle listener service; Oracle instance service.
- SQL Server cần: Database Engine service; SQL Server Agent service; SQL Service Browser service.
- Thành phần Windchill = Server Manager và Method Server.
- Môi trường production thường có thành phần tùy chọn như Solr indexing engine và Cognos Reporting Server. VM của khóa có cài Solr indexing engine.

## [64] Start/Stop the Apache Web Server
- Windows: dừng Apache bằng `net stop "Windchill-Apache"` trong Windchill Shell. Nếu Apache đã cấu hình chạy như Windows service, dùng Windows Control Panel Services để start/stop.
- UNIX: `Apachectl start` hoặc `Apachectl stop`.

## [65] Exercise 3: Stop Windchill Services
Task 1: Stop Windchill Server
1. Click Windchill Shell trên taskbar Windows.
2. Gõ `windchill stop`, Enter.
3. Kiểm tra thông báo thành công Server Manager đã dừng.
Task 2: Stop Third-Party Services
1. Trong Windchill Shell gõ `services.msc`, Enter để mở Services.
2. Dừng service OpenDJ Server (nếu có hộp thoại Services response, click OK).
3. Dừng service Windchill-Apache (hoặc trong Windchill Shell: `net stop "Windchill-Apache"`).
4. Dừng service OracleOraDB19Home1TNSListener (nếu được hỏi dừng cả Windchill-Start thì đồng ý và tiếp tục).
5. Dừng service OracleServiceWIND; chờ cửa sổ Service Control biến mất (mất một hai phút). Không đóng Services app.
- Kết quả: dừng Windchill server bằng Windchill Shell; dừng LDAP, Apache và các thành phần Oracle.

## [66] Start/Stop the LDAP Server
- Script start/stop LDAP nằm trong thư mục cài LDAP. Windchill Directory Server không còn đi kèm hay được cài cùng Windchill, nên cần LDAP server bên thứ ba. Khóa tiếp tục dùng thư mục WindchillDS cho mục đích training và cài LDAP server bên thứ ba là OpenDJ.
- Windows dùng hai batch file: `<Install Directory>\WindchillDS\bat\start-ds` và `<Install Directory>\WindchillDS\bat\stop-ds`.

## [67] Start/Stop the Oracle Server
- Windows: start/stop listener và instance service qua Control Panel Services.
- UNIX: `lsnrctl start`, `lsnrctl stop` cho listener.
- Oracle có hai script UNIX hỗ trợ DBA: `dbstart` và `dbshut`. `dbstart` có thể thêm vào script khởi tạo hoặc run-level của server UNIX để chạy mỗi lần boot. `dbstart` và `dbshut` không tồn tại trên Windows.

## [68] Start/Stop SQL Server
- Dùng Windows Services panel. Ba service cần chạy:
  - SQL Server (WINDCHILL): database engine service (instance service), cấu hình khi cài Windchill.
  - SQL Server Agent (WINDCHILL): Windows service chạy các tác vụ quản trị theo lịch gọi là jobs và alerts.
  - SQL Server Browser: Windows service lắng nghe request tới tài nguyên SQL Server và cung cấp cho client thông tin về các instance SQL Server trên máy.
- Cách khác: tiện ích SQL Server Configuration Manager.

## [69] Start/Stop Windchill
- Sau khi start các service khác (đặc biệt Oracle và LDAP Server), start Server Manager và Method Server bằng lệnh `windchill start`; dừng cả hai bằng `windchill stop`. Cả hai lệnh phải chạy từ Windchill Shell.
- Cách khác: JMX client như JConsole - nhưng không phải cách ưu tiên hay phổ biến.

## [70] Exercise 4: Start Windchill Services
Task 1: Start Apache
1. Trong Windchill Shell: `net start "Windchill-Apache"`, Enter.
2. Nếu lỗi: đóng Windchill Shell, right-click icon Windchill Shell trên taskbar, right-click lần nữa vào tùy chọn Windchill Shell và Run as administrator, rồi lặp lại lệnh.
3. Xác nhận thông báo thành công.
Task 2: Start Windchill DS: trong Windows Services, start OpenDJ Service.
Task 3: Start Oracle: start OracleOraDB19Home1TNSListener, rồi OracleServiceWIND (có thể mất một hai phút); khi cửa sổ Service Control biến mất, đóng Services app.
Task 4: Start Windchill: trong Windchill Shell gõ `windchill start`, Enter (start Server Manager và Method Server). (Tùy chọn) mở Task Manager xem các process Java. Có thể mất vài phút.
Task 5: Sign in
1. Double-click icon WindchillClient trên desktop.
2. Chờ Chrome mở (có thể đến 15 phút).
3. Click Sign In (nếu cần click Close trước).
4. Đăng nhập username `wcadmin`, password `wcadmin`.
5. Vào Site > Utilities > Server Status và kiểm tra uptime của các server.
- Lưu ý: tài khoản site admin ở bài tập cài [43] là `wcadmin1`, còn đăng nhập môi trường VM ở đây là `wcadmin`.

## [71] Run Apache as a Windows Service
- Lý do: tích hợp nhiều thành phần thì quản lý riêng từng service tốn công; cách dễ nhất là chạy chúng như Windows service và cấu hình tự start lúc boot server.
- Apache mặc định chạy như ứng dụng trên Windows. Hai cách chuyển thành Windows service:
  - Với Ant (từ thư mục gốc Apache): `ant -f config.xml installService -DserviceName=<ServiceName>`
  - Không dùng Ant (từ thư mục Apache/bin): `httpd -k install -n <ServiceName>`
- `<ServiceName>` là tên duy nhất tham chiếu service Apache. Sau khi tạo, nó xuất hiện trong Services của Windows Control Panel.
- Gỡ cài đặt:
  - Với Ant (từ Apache root): `ant -f config.xml uninstallService -DserviceName=<ServiceName>`
  - Không Ant (từ Apache/bin): `httpd -k uninstall -n <ServiceName>`

## [72] Run Windchill as a Windows Service
- Chạy từ Windchill Shell (service tự start khi lệnh chạy):
  `ant -buildfile <Windchill_Home>\opt\ntservice\WindchillService.xml install -DserviceName=<ServiceName>`
- Windchill_Home = thư mục cài Windchill; ServiceName = tên duy nhất của Windchill service. Sau đó start/stop từ Windows Services panel dưới tên đã đặt.
- Gỡ service từ Windchill shell:
  `ant -buildfile <Windchill_Home>\opt\ntservice\WindchillService.xml uninstall -DserviceName=<ServiceName>`
- Lưu ý khi chạy như Windows service:
  - Môi trường hỗ trợ service đang chạy khác với môi trường nơi service được launch từ cửa sổ console.
  - Service chạy dưới default system account không truy cập được tài nguyên mạng dùng chung (shared network resources); phải sửa quyền để cho phép.
  - Server launcher cần Java Runtime Environment (JRE) được cài chính thức (formally installed): cài bằng JRE installer, cập nhật Windows registry.
  - Nếu copy thư mục JRE từ nguồn khác thì các registry key JavaSoft (hoặc IBM) không tồn tại, service launcher không tìm thấy JVM.

## [73] Automate Windchill Startup
- Có thể tạo batch file hoặc startup script tự động start/shutdown mọi Windchill server. Ví dụ batch file Windows dùng lệnh NetBIOS; lệnh `net start` chạy từ command line hoặc trong batch để start Windows OS services; ví dụ dùng `start` và `call` để gọi batch file khác. (Nội dung batch file nằm trong hình.)
- Phải start các database service TRƯỚC khi start Windchill services.

## [74] Automate Windchill Shutdown
- Lệnh `net stop` có thể tạo batch file tự động shutdown mọi service.
- Rất quan trọng: dừng Windchill servers trước khi tắt database services. Nếu không có thể gây ngắt kết nối bất thường và làm hỏng (corrupt) hệ thống Windchill.
- Vì không có lệnh shutdown Apache, dùng lệnh gốc của Windows `task kill` (nguồn viết "task kill"; thực tế lệnh Windows là taskkill, nhưng nguồn ghi "task kill") để kết thúc service Apache.

---

# MODULE: Conclusion

## [76] Summary
- Khóa đã: khám phá kiến trúc nền tảng Windchill, quy trình cài, cấu hình license file, quản lý thành phần/dịch vụ.
- Kỹ năng: Understand Windchill Architecture (kiến trúc đa tầng và thành phần); Installation Planning (prerequisites và kế hoạch); Configure Windchill (cấu hình license file và quản lý user entitlement); Manage Windchill Services (start/stop các thành phần); Deployment Options (đánh giá on-premise, cloud, Windchill+).
- Lưu ý: tiêu đề khóa trong Summary là "Windchill: Installation and Configuration Overview".

---

# Bảng thuật ngữ Anh–Việt

| English | Tiếng Việt / giải thích |
|---|---|
| Multi-tier architecture | Kiến trúc đa tầng |
| Client Layer / Application Layer / Database Layer | Lớp client / lớp ứng dụng / lớp CSDL |
| High Availability | Tính sẵn sàng cao |
| Web server | Máy chủ web (host nội dung tĩnh, chuyển tiếp nội dung động) |
| Reverse proxy | Proxy ngược |
| Server Manager | Trình quản lý server (quản lý method server, session credential, đồng bộ cache) |
| Method Server | Máy chủ phương thức (xử lý giao dịch client, database, LDAP) |
| Background method server | Method server nền (workflow queue, message queue, WVS publishing, indexing) |
| Servlet engine (Tomcat) | Bộ máy servlet, nhúng trong method server |
| Vault | Kho lưu file nội dung (content files) |
| Persistence tier | Tầng lưu trữ bền vững |
| LDAP | Dịch vụ thư mục; lưu user/group và cấu hình ứng dụng |
| Indexing server (Solr) | Máy chủ lập chỉ mục, tìm kiếm toàn văn |
| Visualization worker | Tiến trình tạo biểu diễn xem nhẹ cho Creo View |
| Weighted active users | Người dùng hoạt động có trọng số |
| Monolithic / Single-tier | Nguyên khối / một tầng |
| Multi-tiered | Nhiều tầng |
| Clustered | Dạng cụm |
| Primary Cache | Server cache chính trong cụm |
| Load balancing router | Bộ định tuyến cân bằng tải |
| DMZ | Vùng đệm mạng (nguồn chỉ dùng thuật ngữ DMZ) |
| Critical Patch Set (CPS) | Bộ vá quan trọng |
| On-premise | Tại chỗ |
| Third-party cloud / IaaS | Cloud bên thứ ba / hạ tầng như một dịch vụ |
| Managed-services | Dịch vụ được quản lý (Windchill+) |
| PTC Solution Installer (PSI) | Trình cài đặt giải pháp PTC |
| Staging directory | Thư mục staging chứa image cài đặt |
| Data loading / base data | Nạp dữ liệu / dữ liệu cơ sở |
| Dual-stack (IPv4/IPv6) | Hỗ trợ đồng thời IPv4 và IPv6 |
| Recover a failed installation | Phục hồi cài đặt thất bại |
| Perpetual license | License vĩnh viễn (Named) |
| Subscription license | License thuê bao theo kỳ (Named và ADU) |
| Named User License | License theo user có tên; giới hạn khi cấp vào group |
| Active Daily User (ADU) license | License user hoạt động hằng ngày; giới hạn khi truy cập |
| License group | Nhóm license; thành viên nhóm = được entitle license |
| Entitlement | Quyền sử dụng tính năng theo license |
| Capability response file | File phản hồi capability dùng để kích hoạt license thủ công |
| Grace period | Thời gian ân hạn |
| Rehosting | Chuyển host (gán host ID mới) |
| Windchill Shell | Cửa sổ lệnh có môi trường Windchill để chạy `windchill start/stop` |
| JMX client (JConsole) | Client JMX; cách không ưu tiên để start/stop Windchill |

# Lệnh/đường dẫn/property quan trọng

| Mục | Giá trị | Bài |
|---|---|---|
| Release Advisor | https://www.ptc.com/en/support/release-advisor | [15], [22] |
| Công thức sizing | A = (3 x Y) + Z; Y = W x 0.30; Z = X x 0.20 | [21] |
| Giới hạn named user cho monolithic | PTC thường không khuyến nghị > 100 named users | [32] |
| File descriptors UNIX | tối thiểu 4,096 | [41] |
| PSI chạy | `setup.vbs` (thư mục `W:\WCSA-ICOV-Lab-Files\MED-60702-CD-131_13-1-2-0_PTC-Solution-Installer`) | [43] |
| Biến môi trường | `WT_HOME` (đặt thành `C:\ptc\Windchill_13.1\Windchill-Test` khi Validation Failed) | [43] |
| Thư mục cài mẫu | `C:\ptc\Windchill_13.1`, `...\Windchill`, `...\HTTPServer`, `...\ocu` | [43] |
| HTTP Port (bài tập) | 8080 | [43] |
| Log cài đặt | `<installation directory>/installer/logs`; `<installer short name>_InstallLog.xml`, `<installer short name>_PtcInstall.log`; backup `_InstallLog.000.xml` | [44] |
| Log tạm | Windows `%TMP%`; UNIX `/var/tmp` hoặc `/tmp` | [44] |
| File summary | `\installer\PTCSolnInstaller-installer.properties`, `\installer\Summary.html` | [46] |
| License Management | Site > Utilities > License Management (tab: Settings, License Information, License Notifications, Report) | [53] |
| Retry Attempts / Retry Interval | 1-20 (mặc định 5) / 1-30 phút (mặc định 5) | [57] |
| Đồng bộ license | khi khởi động và mỗi 24 giờ | [49], [54] |
| Cảnh báo hết hạn | trong 30 ngày | [55] |
| Báo cáo license | `LicensingReport.html` (Select Period > Generate) | [56] |
| Server Status | Site > Utilities > Server Status | [70] |
| Start/stop Windchill | `windchill start` / `windchill stop` (từ Windchill Shell) | [69] |
| Apache Windows | `net stop "Windchill-Apache"` / `net start "Windchill-Apache"` | [64], [70] |
| Apache UNIX | `Apachectl start` / `Apachectl stop` | [64] |
| LDAP (Windows) | `<Install Directory>\WindchillDS\bat\start-ds`, `...\stop-ds`; service OpenDJ Server | [65]-[66] |
| Oracle service (VM) | OracleOraDB19Home1TNSListener, OracleServiceWIND | [65], [70] |
| Oracle UNIX | `lsnrctl start`/`stop`; `dbstart`, `dbshut` | [67] |
| SQL Server services | SQL Server (WINDCHILL), SQL Server Agent (WINDCHILL), SQL Server Browser; hoặc SQL Server Configuration Manager | [68] |
| Mở Services | `services.msc` | [65] |
| Apache thành service (Ant) | `ant -f config.xml installService -DserviceName=<ServiceName>` (từ Apache root) | [71] |
| Apache thành service (không Ant) | `httpd -k install -n <ServiceName>` (từ Apache/bin) | [71] |
| Gỡ Apache service | `ant -f config.xml uninstallService -DserviceName=<ServiceName>`; `httpd -k uninstall -n <ServiceName>` | [71] |
| Windchill thành service | `ant -buildfile <Windchill_Home>\opt\ntservice\WindchillService.xml install -DserviceName=<ServiceName>` (gỡ: `uninstall`) | [72] |

# Những điểm dễ nhầm

1. Application Server = Server Manager + Method Server (Tomcat nhúng); Web Server và Client không thuộc application server [9].
2. Content files: thường ở Vault, nhưng có thể lưu trong database; metadata mới là thứ lưu trong RDBMS [10].
3. Weighted active user: Y = W x 0.30 (CAD), Z = X x 0.20 (non-CAD), CAD nhân trọng số 3. Ví dụ 400 CAD + 800 non-CAD = 520 [21], [25].
4. Bảng sizing đọc là cột (users, cores, memory); monolithic thì cộng app tier và db tier [20].
5. Monolithic không khuyến nghị > 100 named users; production luôn nên tách database khỏi web/application server [32], [33].
6. Cluster: Primary Cache lo đồng bộ cache; server manager quản lý cache từng node; CPS thì áp cho một node rồi clone [34].
7. Windchill Directory Server không còn đi kèm; cần LDAP bên thứ ba (khóa dùng OpenDJ nhưng giữ thư mục WindchillDS) [66].
8. Dừng Windchill trước khi dừng database; khởi động database/LDAP trước khi `windchill start` [69], [73], [74].
9. Named license: giới hạn khi thêm user vào group; ADU: không giới hạn người được cấp, giới hạn khi đăng nhập [52].
10. Perpetual chỉ hỗ trợ Named; Subscription hỗ trợ Named và ADU [50].
11. License khóa theo serverID; rehost thì có host ID mới [48], [58].
12. Có hai khái niệm thời hạn trong [59]: license file dài hơn kỳ mua (ví dụ 13 tháng cho 12 tháng, "30-day grace period") và grace period sáu giờ để lấy/bật file license; hết hạn thì tắt Windchill (cụm: tắt mọi node).
13. Cài trên Linux với cổng chuẩn: Apache và LDAP phải cài bằng ROOT [15]. Windows desktop chỉ cho dev/test, không cho production [15].
14. Windows Firewall và IE Enhanced Security Configuration cần tắt khi chạy PSI trên Windows server [41]. Multi-tier: chạy PSI trên database server trước, rồi application server [41].
15. Trong bài tập [43] tài khoản site admin là `wcadmin1`, còn [70] đăng nhập `wcadmin`; nhãn "Java 11 Directory" đi kèm đường dẫn `jdk-21.0.10`.
16. `dbstart`/`dbshut` chỉ có trên UNIX, không có trên Windows [67].
17. Chạy Windchill như Windows service: cần JRE cài chính thức (có registry key) và account có quyền truy cập tài nguyên mạng nếu cần [72].
18. Khóa không áp dụng cho Windchill+ [2]; nhưng Windchill+ vẫn được nêu như một lựa chọn triển khai [31].
