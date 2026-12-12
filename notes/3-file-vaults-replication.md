​# Windchill: Configure File Vaults and Replication — Ghi chú học tập

Nguồn: PTC Learning Connector course 142 (bản tiếng Anh), file `notes/source/3-file-vaults-replication.txt`. Ảnh bị lược bỏ; video là Brightcove, không có transcript. Mã [n] là số bài trong nguồn (một số số bị bỏ qua trong nguồn, ví dụ [5], [16], [32], [49], [65]).

---

## MODULE: Introduction

### [1] Windchill: Configure File Vaults and Replication
- Trang bản quyền: Copyright © 2026 PTC Inc. Không được sao chép khi chưa có phép của PTC. Last revised: October 2026.

### [2] About this course
- Mục tiêu: dành cho chuyên gia kỹ thuật muốn tìm hiểu kiến trúc lưu trữ file (file vaulting) và nhân bản nội dung (content replication) của Windchill. Học viên cấu hình môi trường lưu trữ file ngoài (external file storage) và môi trường nhân bản dữ liệu phân tán (distributed data replication), đồng thời khám phá các lựa chọn lưu trữ file.
- Khóa học KHÔNG áp dụng cho Windchill+.
- Đối tượng: System Administrators.
- Điều kiện tiên quyết: khóa "Windchill: Install, Deploy, and Configure Windchill".
- Năng lực (competencies): khám phá kiến trúc lưu trữ file ngoài; xác định chiến lược vaulting; cấu hình file vault; tạo vaulting rule; khám phá kiến trúc nhân bản dữ liệu phân tán; nhận biết nhân bản dự đoán (predictive) và ad hoc; mô tả quá trình cài đặt file server; tạo replication rule; tạo replication schedule.
- Tài nguyên: bài PLM trên Wikipedia, Windchill Help Center, diễn đàn PTC Community của khóa học.
- Thông báo dịch: bản dịch do AI thực hiện, có thể có sai sót nhỏ.

### [3] Course scenario
- Bạn là quản trị hệ thống Windchill của công ty, muốn tăng khả năng truy cập dữ liệu Windchill bằng file vaulting và replication. Cần cấu hình môi trường external file storage + distributed data replication và các tùy chọn lưu trữ file.
- Cuối mỗi bài tập có video demo ngắn; nên làm bài tập trước rồi dùng video để ôn/làm rõ.

### [4] Set up the training environment
Task 1: Khởi chạy VM khóa học và Windchill
1. Mở tab VM lab, làm theo các bước để cấp VM (VM mất khoảng 10 phút để tạo).
2. Double-click biểu tượng desktop `WindchillClient` để khởi động Windchill; cửa sổ lệnh Windchill Client mở ra.
3. Chờ khoảng 10 phút, Google Chrome tự mở trang đăng nhập riêng cho PTC training.

---

## MODULE 1: File vaulting overview

### [6] Objectives
- Xác định các lựa chọn lưu trữ file; khám phá kiến trúc file vaulting; xác định các thành phần lưu trữ file; các loại file vault; mô tả cấu hình đa vault và đơn vault.

### [7] What is file vaulting?
- Định nghĩa: file vaulting lưu file Windchill trong các vùng chứa logic gọi là vault (vaults) trên hệ thống file bên ngoài, thay vì lưu dạng BLOB (binary large objects) trong database Windchill.
- Vault quản lý file trong folder và subfolder trên file system ngoài.
- Vault có thể đặt trên Windchill server hoặc bất kỳ server độc lập nào trong mạng.
- Metadata của object vẫn ở trong database, được liên kết với file nằm ngoài database.
- Ghi chú: cache vault (`defaultuploadvault`) được tạo trên hệ thống cục bộ khi khởi động hệ thống Windchill mới hoặc đã migrate. Nó cho phép upload file nhanh hơn với một số ứng dụng nếu chưa thiết lập cache vault tùy chỉnh. `defaultuploadvault` là replica vault được chỉ định làm cache mặc định (out-of-the-box), nơi các upload main mặc định diễn ra (có một số ngoại lệ). Cũng có thể chỉ định nó là default target của site, chủ yếu dùng cho predictive và ad hoc replication (ví dụ khi không có replication rule).

### [8] Storage options
- Hai cách lưu file Windchill: trong database Windchill; hoặc external file storage (vaults).
- Mặc định mọi nội dung Windchill (Word, mô hình Creo Parametric...) được lưu trong vaults. Vaulting giảm thời gian upload/download.
- Lưu dạng BLOB trong relational database là có thể nhưng hiệu năng giảm. Upload file lớn (greater than 100 megabytes) mất rất lâu (đến vài giờ cho file greater than 0.5 gigabytes) do giới hạn tốc độ ghi BLOB của database; upload có thể có vẻ bị treo.

### [9] File vaulting architecture
Quy trình ví dụ (kiến trúc vault cục bộ):
1. Client 1 tạo object trong Windchill và chỉ định các content file.
2. Windchill lưu (persist) object và upload content file lên vault.
3. Client 2 chọn nội dung để xem qua giao diện chuẩn (ví dụ trang Object Properties hoặc Checkout).
4. Nội dung được stream từ file vault đến client thông qua Windchill server.

### [10] File storage elements
Dùng cửa sổ Vault Configuration để định nghĩa:
- Site (còn gọi là cluster): nhóm các host có một URL, truy cập độc lập và như một đơn vị. Site chính tự tạo mặc định tên "main".
- Host: hệ thống trong mạng dùng lưu content file. Tạo host mới là liên kết site với một máy trong mạng.
- Vault: vùng chứa logic cho các folder.
- Folder: đại diện cho một vị trí lưu trữ vật lý trên host.
- Mount: liên kết giữa folder logic trên Windchill host và vị trí lưu trữ (host). Lưu trữ có thể trên Windchill server, network share, hoặc cloud (ví dụ Amazon S3).

### [11] Types of file vaults
Ba loại content file vault:
- Cache vault: lưu trữ cục bộ tạm thời cho content file mới, tạo mặc định khi cài Windchill. Hệ thống ban đầu lưu nội dung vào cache vault. Đóng vai "phòng chờ" (waiting room): file mới được upload vào cache vault cho đến khi được revault sang main vault theo vaulting rules.
- Main vault: nơi lưu trữ vĩnh viễn bản chính (main copy) của content file; dùng để tách biệt content file.
- Replica vault: nơi lưu trữ vĩnh viễn bản sao nhân bản (replicated copy), cho phép tải nhanh từ content server cục bộ.

### [12] File vaulting strategies
- Đơn vault: dùng một cấu hình vault và đặt property `wt.fv.forceContentToVault` = true. Mặc định property này là false trên bản on-premises.
- Đa vault: dùng nhiều vault và viết rule để upload nội dung vào vault phù hợp.
- Ghi chú: không cần vaulting rule khi ép nội dung vào một vault duy nhất.

### [13] Multiple vault configuration
- Dùng đa vault để tổ chức nội dung theo loại object và life cycle state cụ thể. Cần nhiều cấu hình và bảo trì hơn nhưng linh hoạt hơn.
- Ba trường hợp dùng:
  1. Chi phí lưu trữ khác nhau cho từng loại nội dung (điển hình ngành aerospace and defense: lưu trữ classified đắt hơn unclassified). Tách vault giúp tiết kiệm so với lưu tất cả vào classified.
  2. BẮT BUỘC dùng đa vault nếu triển khai replication. Không có đa vault thì không cấu hình được replica vault.
  3. Một số tổ chức tính phí nội bộ theo dung lượng mỗi phòng ban: nếu mỗi phòng ban có vault riêng, chỉ cần kiểm tra kích thước folder ở mức hệ điều hành, hoặc vault tới vị trí phòng ban sở hữu.
- Mỗi vault chứa folder tương ứng vị trí vật lý (thư mục file system, hoặc cloud như Amazon S3 hay Microsoft Azure Blob Storage). Theo vaulting rules, file upload được lưu ở vị trí file system được đại diện bởi vault và folder được gán.
- Nếu không cần tách nội dung, PTC khuyến nghị cấu hình lưu nội dung trong một vault (cache vault) trên Windchill server tại main site: đơn giản hóa cấu hình/bảo trì và thường cho hiệu năng giao dịch nội dung tốt hơn.

### [14] Implications of forcing contents into a single vault
- Đơn vault là cách khuyến nghị cho tổ chức không cần tách nội dung.
- Nếu `wt.fv.forceContentToVault` = true thì:
  - Admin cố tạo hơn một vault sẽ nhận thông báo lỗi không thể tạo hơn một vault.
  - Method Server KHÔNG khởi động nếu có hơn một vault; vì vậy phải xóa hết vault chỉ để lại một trước khi bật property.
  - Nếu có lên lịch revaulting trên vault hiện có, mọi content file được chuyển vào vault đó.
  - Khi upload, mọi content file vào vault duy nhất; vault này phải được đánh dấu Designated for Cache.
  - File vaulting policy rules bị bỏ qua.
- Property khác `wt.fv.useVaultsForAllContent`: nguồn ghi là mặc định true ở bài này; cho phép dùng đa vault và vaulting content file ở mức organization và site; ngăn nội dung nào được upload vào BLOB storage:
  - true: nội dung không có vaulting rule được vault vào default system vault.
  - false: nội dung không có vaulting rule được vault vào BLOB trong database.
- Lưu ý mâu thuẫn trong nguồn: [22] ghi mặc định của `wt.fv.useVaultsForAllContent` là false (xem [22]).

### [15] Knowledge check (QUIZ)
Q1: True or false? You can configure Windchill to store its files on an external file system. — True / False.
Đáp án suy từ nội dung bài: True ([7], [8]).

Q2: What is the primary function of the defaultuploadvault in Windchill? — (a) It encrypts files before storage. (b) It stores all metadata for uploaded files. (c) It manages user authentication for uploads. (d) It is where default main uploads will occur.
Đáp án suy từ nội dung bài: "It is where default main uploads will occur." ([7]).

Q3: Which vault type provides quick downloads from a local content server in Windchill? — Cache vault / Replica vault / Archive vault / Main vault.
Đáp án suy từ nội dung bài: Replica vault ([11]).

---

## MODULE 2: Implement file vaults

### [17] Objectives
- Thiết lập external storage; mô tả default system target vault; tạo vaulting rules; mô tả revaulting; khám phá bảo trì vault; thay đổi vị trí file trong vault.

### [18] Set up external storage
Các bước:
1. Xác định thư mục vật lý hoặc vị trí cloud để chứa nội dung.
2. Tạo vault: vào File Server Administration > Vault Configuration trong Windchill.
3. Tạo folder trong cùng tiện ích Vault Configuration. Đây là folder logic trong Windchill, không phải folder vật lý trên hệ điều hành.
4. Mount folder Windchill vào folder vật lý. Mounting là quá trình liên kết folder Windchill với vị trí vật lý; khi tạo/cập nhật mount, bạn chỉ định cách method server chạy trên host truy cập vị trí lưu trữ.
5. Tạo vaulting rules: ở cấu hình đa vault dùng công cụ Vaulting Rules; rule chọn vault phù hợp dựa trên object type và life cycle state. Ở cấu hình đơn vault đặt property `wt.fv.forceContentToVault=true`.
6. Kiểm thử: upload nội dung và xác minh được lưu ngoài database.

### [19] Exercise 1: Configure file vaults for external storage
Mục tiêu: tạo vault, tạo root folder, mount folder.
Task 1: Tạo vault
1. Double-click shortcut `WindchillClient`; chờ khoảng 8-12 phút.
2. Chrome mở; Click Sign In, nhập Username: `wcadmin`, Password: `wcadmin`.
3. Vào trang Utilities của Site context > File Server Administration > Vault Configuration.
4. Mở rộng node Sites. Khi cài Windchill, một site được tạo cho Windchill server cục bộ. Mở rộng node main (main server có thể chứa cache vault, main vaults, replica vaults).
5. Menu File > New > Vault. Name: `vault001`. Đảm bảo đã chọn checkbox Automatic folder creation (tự tạo folder dưới root folder khi cần). Click OK.
Task 2: Tạo root folder
1. Chọn node main (nếu cần). File > New > Folder. Name: `folder001`. Đảm bảo vault001 được chọn làm vault liên kết, OK.
2. Xem folder mới ở node Root Folders (có thể cần reload trang trên Chrome).
Task 3: Mount folder
1. Trong Windows File Explorer, gõ `D:\`, tạo thư mục `D:\VaultData` (phải trống).
2. Trong Vault Configuration chọn Sites > main > Root Folders > folder001.
3. Menu Object > Mount. Ở Root Path nhập `D:\VaultData`. OK. (Có thể là bất kỳ thư mục nào trên mạng; ở đây là ổ D cùng máy.)
4. Cảnh báo mount ảnh hưởng tất cả cluster node: click OK.
5. Vì chọn vault có automatic folder creation nên mount tự động được validate và folder tự động được enable.
6. Click Close. Trong `D:\VaultData` có ít nhất một folder tên dạng `folder001_Folder_1`, gần như trống ngoài một số dữ liệu validation, vì chưa có vaulting rule nào chuyển nội dung vào.

### [20] Automatic folder creation
- Tùy chọn Automatic Folder Creation tự tạo folder trong Windchill và trên hệ điều hành khi số file trong folder đạt một ngưỡng.
- Nên đặt "true" nếu hệ điều hành/file system bị suy giảm hiệu năng khi quá nhiều file nằm trong một folder.
- Admin tạo vault quản lý folder dựa trên ngưỡng "number of files".

### [21] Specify file threshold value for vaults
- Lý do: ở một số hệ điều hành, hiệu năng truy cập thư mục giảm khi số file vượt ngưỡng (ảnh hưởng đọc thư mục và thêm file).
- Hai property trong `wt.properties`:
  - `wt.fv.useFvFileThreshold=true` — bật/tắt giới hạn.
  - `wt.fv.fvFileThreshold=N` — N là số file tối đa mỗi thư mục (có hiệu lực nếu bật enforcement).
- Cài đặt mới: giới hạn mặc định 50,000 file mỗi folder.
- Khi folder ghi được (writable) hiện tại đạt giới hạn, Windchill tự chuyển nó sang read-only và chọn folder khả dụng kế tiếp làm writable.
- Folder cũng có thể thành read-only nếu hết dung lượng trong thư mục file system bên dưới.
- Vì hiệu năng, giới hạn có dải ±10%. Ví dụ giới hạn 10,000 thì folder thành read-only trong khoảng 9,000 đến 11,000 file.
- Nếu enforce giới hạn, thời gian xử lý cộng thêm vào mọi thao tác upload, làm giảm hiệu năng. Vì vậy khi cài đặt, admin nên tham khảo tài liệu hệ điều hành xem có nên dùng; nếu nên thì đặt giá trị phù hợp; nếu không thì tắt giới hạn và admin phải tự quản lý kích thước folder.

### [22] The default system target vault
- Nội dung không có vaulting rule áp dụng có thể lưu trong default system target vault.
- `wt.fv.useVaultsForAllContent` gửi mọi nội dung vào vault. Theo bài này mặc định là false. Nếu true, mọi nội dung (dù có domain administered hay không) được upload vào default system target vault dù không có vaulting rule.
- Nếu false, nội dung không có vaulting rule được lưu trong database dạng BLOB. Hệ thống vẫn sẵn sàng xử lý upload với cache vault ngay out of the box; và sẵn sàng revault vào default system vault khi `wt.fv.useVaultsForAllContent` = true.
- Khi một main vault được chỉ định là default system target của site và `wt.fv.useVaultsForAllContent` = true, vault đó là đích của các thao tác revaulting cho nội dung không thuộc revaulting rule.
- Có thể update vault hiện có và chọn checkbox Default system target nếu chưa chọn, nhưng không thể bỏ chọn trực tiếp. Vì phải luôn có default target cho site (replica hoặc cache vault) hoặc default system target (main vault), checkbox tự bỏ khi bạn chỉ định vault khác làm default target.
- Mâu thuẫn nguồn: [14] ghi mặc định true, [22] ghi mặc định false (nguồn không giải thích).

### [23] Every Windchill object belongs to a domain
- Windchill domain là tập luật áp dụng cho object; khác internet domain hay Windows domain. Thường do business administrator thiết lập vì ảnh hưởng lớn đến access control, nhưng cũng quyết định vault nào lưu content file trong cấu hình đa vault.
- Các loại domain thường dùng cho vaulting:
  - User domains (ví dụ `/User/Unaffiliated` và `/User` của từng organization): chứa luật cho object trong workspace hoặc notebook cá nhân; có thể đặt vaulting rule để content file của từng user vào vault khác nhau.
  - Default domains của project hoặc product: chứa luật cho phần lớn object người dùng trong folder của context (documents, parts, CAD documents). Vaulting rule trên default domain chỉ định nơi lưu content. Default domain gắn với context nên mỗi product có thể có vault khác.
  - Default domain có thể có sub-domain (folder domains): không có mặc định, do business administrator tạo; vaulting rule của chúng có thể lưu file vào folder cụ thể ở vault/vị trí khác.
  - System domains: quản lý object quản trị (life cycles, workflows). Ít content file hơn nhưng vẫn có (ví dụ workflow có thể có file đính kèm).
  - Nhiều domain không nên chỉnh sửa và thường không liên quan vaulting, như root domain và SessionIterationDomain. Có thể vault nhưng ít ảnh hưởng; không cần đặt vaulting cho SessionIterationDomain hay các domain cấp root.

### [24] Vaulting rules
- Vaulting rules xác định vault và folder mà content file sẽ được upload, dựa trên domain, class và life cycle state của object liên quan.
- Thông tin cần cho rule mới:
  - Object class (ví dụ `WTDocument`): đại diện loại content file; kiểm soát CÁI GÌ được lưu trong vault.
  - Life cycle state (ví dụ In Work, Released): kiểm soát KHI NÀO nội dung được lưu ngoài.
  - File vault: tương ứng thư mục vật lý nơi lưu file (Word, Excel...).
- Ghi chú: phải định nghĩa rõ vaulting rule cho từng domain; rule là domain-specific.

### [25] Exercise 2: Create vaulting rules
Mục tiêu: tạo rule ở Default và System domain cho class WTObject.
1. Đăng nhập `wcadmin` (site administrator). Trang File Server Administration > Vaulting Rules.
2. Click icon Open Domain Picker cạnh trường Domain. Mặc định chọn site context và domain của nó; cần rule cho context Drill - 750 Series.
3. Click icon Find bên phải trường context; Type list chọn Product; Search; chọn Drill - 750 Series; OK.
4. Chọn Default domain, OK. (Default domain này quản lý phần lớn object có content trong product Drill - 750.)
5. Click New. Mục Classes chọn `WTObject` (cha của mọi class object, nên rule ảnh hưởng mọi loại object trong domain).
6. Ở danh sách Main Vaults chọn `vault001`. Mặc định All states và all sites được chọn nên object vault bất kể life cycle state (all sites hơi thừa vì chỉ object do default domain Drill - 750 quản lý, tức một site). OK để lưu rule.
7. Click Open Domain Picker, chọn System domain, OK. New. Class `WTObject`, đảm bảo All states, chọn vault001, OK.
8. Ở cửa sổ Administrative Domains click Close.

### [26] The cache vault
- Cache vault mặc định được tạo cục bộ khi khởi động hệ thống Windchill mới/migrate. Ban đầu nằm ở thư mục tạm: `vaults\defaultuploadrootfolder` dưới thư mục cài Windchill. Admin có thể tạo cache vault tùy chỉnh lưu ở thư mục khác.
- Cần cache vault có quyền ghi (write-enabled) để tạo document hoặc CAD document trong Windchill.
- MBean `CacheVaultSynchronizer` điều khiển tần suất file trong central cache vault được revault về vị trí lưu trữ đã chỉ định. Mặc định ba giờ (three hours). Có thể dùng để ép đồng bộ ngay.
- Các bước truy cập MBean:
  1. Dùng JConsole kết nối tới tiến trình `MethodServerMain`.
  2. Tab MBeans.
  3. Điều hướng com.ptc > MethodServers > MethodServer.<PID>.
  4. Trong nhóm MethodServer mở rộng com.ptc > Monitors > CacheVaultSynchronizer.
  5. Chọn Operations rồi dùng:
     - `sysForceSync` — ép đồng bộ vault ngay.
     - `sysGetSyncHistory` — hiển thị lịch sử đồng bộ.
     - `sysCheckSyncInterval_Hours()` — hiển thị chu kỳ đồng bộ; mặc định ba giờ.
- Cần dọn file định kỳ vì cache vault tích lũy file unreferenced nhanh hơn các vault khác của site. Định nghĩa content cleanup rules để quản lý file unreferenced.

### [27] Exercise 3: Verify the file vault configuration
Task 1: Tạo document mới
1. Click Windchill trên thanh bookmark Chrome (Close nếu cần). Click Anna Chen (nếu đăng nhập bằng user/password: username `achen`, password `ptc`).
2. Cảnh báo: không đăng nhập hai user khác nhau trong các tab Chrome khác nhau (không được hỗ trợ, kết quả khó lường).
3. Browse > Recent Products > View All. Vào trang Folders của context Drill - 750 Series.
4. Click icon New Document. Type menu chọn Document. Browse cạnh File Name, chọn `W:\WCSA-FVAR-Lab-Files\Documents\Painting Procedures.doc`. Open. Finish để tạo document và upload file. Đóng trình duyệt.
Task 2: Ép đồng bộ vault
1. Trong File Explorer vào `D:\VaultData\folder001_Folder_1` (chỉ có folder mount validation).
2. Mở Windchill Shell, gõ `windchill wt.util.jmx.SMJconsole`. Nếu báo kết nối thất bại, click Insecure connection.
3. Tab MBeans; mở rộng com.ptc > MethodServers > MethodServer.<PID> > com.ptc > Monitors > CacheVaultSynchronizer; chọn Operations.
4. Ở khung phải click `sysCheckSyncInterval_Hours` để xem lịch mặc định: ba giờ. Mọi content file trước hết vault vào cache vault mặc định (để upload nhanh); hệ thống đồng bộ mỗi ba giờ rồi chuyển file về vault đích. Bài tập ép đồng bộ ngay: OK.
5. Click `sysForceSync` (lên lịch đồng bộ ngay), OK. Click `sysGetSyncHistory` xem lịch sử, OK. Đóng JConsole và Windows Shell.
Task 3: Xác minh file đã vault
1. Xem lại `D:\VaultData\folder001_Folder_1`: content file nằm trong folder và tên file bị mã hóa (encrypted), dạng `0000000003f995`.
2. Start > All > OpenOffice 4.1.16 > OpenOffice Writer (VM không có Microsoft Word). Kéo file vào Writer. Click Insert, rồi Yes để update links. Thấy document Painting Procedures xem được; đóng, bỏ thay đổi.
3. Chỉ để minh họa/giáo dục: truy cập trực tiếp content file từ file vault là thực hành rất tệ với người dùng Windchill.

### [28] Revaulting
- Khi vaulting rule được tạo, sửa hoặc xóa, cần chuyển file đến vị trí mới: quá trình này gọi là revaulting.
- Cần revaulting khi: sửa rule sang vault khác; xóa rule (tương đương chỉ định lưu object trong BLOB); khi domain hoặc life cycle state của object chứa content file thay đổi.
- Revaulting do thay đổi object có thể chạy nền, quản lý bằng property `wt.fv.revaultOnChange` (default=true).
- Revaulting tốn tài nguyên nên cần quản lý. Để chỉ định vault cho revaulting phải tạo schedule xác định thời điểm chạy. Đến giờ, quá trình revaulting chạy, nội dung tự động chuyển sang vault khác, từ vault sang BLOB, hoặc từ BLOB sang vault.
- Bốn chế độ lịch revaulting:
  - Immediate/Once: bắt đầu ngay, chạy một lần.
  - Immediate/Periodic: chạy theo chu kỳ chỉ định bằng spin box; thời gian gốc là lúc màn hình được đóng.
  - On Schedule/Once: bắt đầu khi đến lịch, chạy một lần.
  - On Schedule/Periodic: chạy định kỳ trên vault đã chọn.
- `wt.fv.revaultQuerySize`: kích thước tối đa của bucket dùng khi xử lý revaulting. Tăng giá trị thì giảm thời gian revaulting nhưng tăng bộ nhớ dùng trên method server; giảm thì ngược lại. Mặc định 1000.

### [29] Maintain vaults
- Bảo trì định kỳ vault và folder để xóa file unreferenced (không còn liên kết hợp lệ với object Windchill) và tạo thêm dung lượng đĩa.
- Khi yêu cầu xóa, file bị xóa vĩnh viễn khỏi host; hệ thống hiện thông báo gợi ý yêu cầu thông tin backup trước khi dọn.
- Không thể xóa vault có chứa folder; không thể xóa folder có chứa content file. Khi một folder bị xóa, mọi mount connection của nó cũng bị gỡ.
- PTC khuyến nghị purge file unreferenced của cache vault vào cuối mọi quy trình backup.

### [30] Change the location of files in vaults
Chuyển file từ folder của vault này sang folder ở vault khác mà không ảnh hưởng Windchill:
1. Trong cửa sổ External Storage Scheduling, xác minh không có revaulting đang chạy hoặc hủy mọi revaulting đang/sắp chạy.
2. Đặt folder hiện tại là read-only.
3. Copy mọi file từ folder hiện tại sang folder mới.
4. Cập nhật thông tin mount.
5. Kiểm thử: đổi tên folder cũ và thử truy cập nội dung các object Windchill lưu trong vault ngoài.
6. Update folder mới và bỏ trạng thái read-only.
7. Khôi phục các lịch đã hủy ở bước 1.

### [31] Knowledge check (QUIZ)
Q1: True or false? In Windchill, you cannot change the file location from one external vault to another. — True / False.
Đáp án suy từ nội dung bài: False ([30]).

Q2: Directory access is slowing down as more files are added to a vault folder. What property should you enable (set to true) to enforce a file limit per vault folder? — `wt.fv.defaultVaultLimit` / `wt.fv.fvFileThreshold` / `wt.fv.useFvFileThreshold` / `wt.fv.useVaultsForAllContent`.
Đáp án suy từ nội dung bài: `wt.fv.useFvFileThreshold` ([21]; `wt.fv.fvFileThreshold` chỉ đặt số N).

---

## MODULE 3: Content replication overview

### [33] Objectives
- Mô tả content replication; mô tả Windchill file server; phân biệt nội dung vault trung tâm (centrally) và vault từ xa (remotely); server-to-server replication; synchronize và replicate nội dung; ad hoc replication; local replication cho file server; user-initiated replication.

### [34] Windchill file servers
- Triển khai hỗ trợ người dùng từ xa có thể gồm một Windchill main server và một hay nhiều Windchill file server. File server là tập con về chức năng và kiến trúc của bản cài Windchill thông thường.
- Khác biệt chính: file server KHÔNG cần database hay LDAP server. Chỉ dùng để quản lý nội dung; không lưu/quản lý metadata. Chiến lược này tối đa hiệu năng, giữ toàn vẹn dữ liệu, backup/phục hồi nhanh, vẫn cho phép mirroring và failover.
- Ghi chú: file server cần LDAP server để cài đặt và hỗ trợ Info*Engine; không dùng LDAP ngoài giai đoạn cài đặt.

### [35] Content replication
- Định nghĩa: nhân bản (duplicate) nội dung primary và secondary gắn với object sang một hệ Windchill khác gọi là file server, trong khi metadata giữ trong một database duy nhất. File server cũng có thể có CAD worker chuyển file CAD thành biểu diễn nhẹ (lightweight) xem được bằng Creo View.
- Khác file vaulting: cho phép người dùng chọn Windchill site gần mình về mặt vật lý để giảm thời gian tải nội dung. Dữ liệu nhân bản luôn lưu trên file system của máy từ xa.
- Chỉ có lợi cho người dùng từ xa (remote users). Ước tính việc tải nội dung gây 80% vấn đề hiệu năng người dùng; đặt file lớn gần người dùng cải thiện hiệu năng toàn hệ thống.

### [36] Content replication architecture
- Nội dung stream từ replica site đến client qua Windchill server.
1. Client 1 tạo object và chỉ định content primary/secondary. Main site lưu metadata và upload nội dung lên file system ngoài. Nội dung được nén và publish đến replica site vào thời điểm đã lên lịch.
2. Khi Client 2 chọn nội dung xem, metadata lấy từ main site. Nếu preferred site của user là replica site, replica site cố stream nội dung trực tiếp từ vault của nó; nếu không có, client kéo nội dung từ main site.

### [37] Differences between file vaulting and content replication
- File vaulting: lưu file trong vault trên file system ngoài thay vì BLOB; vault trên main server hoặc server độc lập; cải thiện hiệu năng chung bằng giảm thời gian upload/download.
- Content replication: nhân bản nội dung primary/secondary sang file server, metadata trong một database; dữ liệu nhân bản luôn ở file system máy từ xa; cải thiện thời gian upload/download cho remote users.

### [38] Centrally vaulted content
- Main server lưu bản chính của mọi nội dung. Nội dung trên file server là bản replica, trừ nội dung mới upload có thể chưa được copy về main server. CAD worker chỉ chạy tại vị trí main, cung cấp biểu diễn Creo View nhẹ.
- Kiến trúc này đã được chứng minh cải thiện hiệu năng giao dịch cho remote users, cần công sức lập kế hoạch/bảo trì/backup ở mức vừa phải. Với đa số khách hàng, vault trung tâm trên main server là kiến trúc được khuyến nghị.

### [39] Remotely and centrally vaulted content
- Windchill cho phép vault nội dung main trên cả file server và main server, cho trường hợp cần một số nội dung main ở file server.
- File server cũng có CAD worker tạo representation cho Creo View. Vẫn có cách nhân bản nội dung main trên file server về main server.
- Nội dung main có thể được prime ở bất kỳ site nào (main hoặc remote) và nhân bản đến bất kỳ site nào. Cấu hình này có thể cho hiệu năng cao hơn nhưng làm phức tạp backup và recovery.

### [40] Proximity list
- Khi file server ưu tiên của user không khả dụng, hoặc nội dung yêu cầu không có ở đó (bước 1), Windchill giao nội dung từ server gần nhất. Nội dung được giao trực tiếp từ source file server đến preferred file server của user và được cache ở đó (bước 2); sau đó giao cho user từ preferred file server (bước 3).
- Hệ thống dùng proximity để tìm Windchill site gần nhất cho cả replication job và yêu cầu người dùng, nhằm đáp ứng trong thời gian ngắn nhất.
- File Server Administrator định nghĩa proximity list cho từng file server dựa trên dung lượng và tốc độ mạng; xác định bằng băng thông mạng (network bandwidth) và độ trễ (latency/distance). Ưu điểm: người dùng không cần hiểu topology mạng.

### [41] Set preferred file server
- User phải đặt preference Preferred File Server là replica site, kể cả local replication vault. Vì là preference cá nhân dễ đổi, nên giải thích cho user lợi ích và vị trí của local cache vault. User dùng menu Quick Links trên homepage Windchill để đặt replica server ưu tiên.

### [42] Exercise 4: Set a preferred file server
1. Đăng nhập `wcadmin`/`wcadmin`. Menu Quick Links (góc trên phải) > My Settings > Preferences.
2. Cuộn xuống, mở rộng preference Vaulting and Replication. Right-click Preferred File Server > Set Preference.
3. Main site là preferred server mặc định. Click menu Value: hệ thống hiện chỉ có main server, chưa có replica server nên không có lựa chọn khác. Click Cancel để giữ main.

### [43] Server-to-server replication
- Kiến trúc này thay đổi bản chất replication: thay vì tự upload mọi nội dung lên main site rồi phân phối về remote file server, replication được lên lịch cho từng remote site.
- Cập nhật nội dung trong triển khai Windchill được điều khiển bởi hai cơ chế:
  - Synchronization hay Synch (Pull).
  - Replication Schedules (Push).
- Synch tương tự revaulting, nhưng file nội dung chính có thể gửi đến main vault của bất kỳ server nào theo vaulting rules; server đó khi đó chứa file main cho business object.
- Replication: thay vì nhân bản dữ liệu prime ở main vault tại main site, replication được lên lịch cho từng remote site, copy bằng proximity list để tìm server gần nhất. Khi replication cho một site, hệ thống kiểm tra proximity list xem site có bản cập nhật chưa; nếu chưa, dùng server kế tiếp trong list đến khi nhân bản được file up-to-date gần nhất.

### [44] Content synchronization and replication: example
- Ba site: Main Site, Remote Site A, Remote Site B; mỗi site có cache vault, main vault, replica vault.
- User có preferred file server là Remote Site B upload nội dung mới (một iteration mới của nội dung có sẵn); nội dung ban đầu lưu ở cache vault Remote Site B. Giả sử vaulting rules định nghĩa main vault ở Remote Site A. Sau khi tạo iteration mới, nội dung được copy trực tiếp từ Remote Site B sang Remote Site A bằng Windchill synchronization action (bước 1) — synchronization "kéo" nội dung mới về main vault chỉ định.
- Khi synchronization chạy, nó thu thập mọi object upload lên cache vault trên toàn hệ thống file server và main server; có thể chuyển từ site này sang site khác. Tần suất tối thiểu của synchronization là một lần mỗi giờ (once per hour). Mặc định synchronization là sự kiện toàn hệ thống do admin chỉ định, gọi là system-wide synchronization frequency; giá trị out-of-the-box: mỗi ba giờ.
- Khi replication rule tại Remote Site A chạy, hành vi mặc định là copy nội dung từ Remote Site A đến Replica Vault trên main site. Hệ thống có thể cấu hình để giao nhanh và hiệu quả hơn: admin định nghĩa từng site trong proximity list, từ gần nhất/ưu tiên nhất đến xa nhất/ít ưu tiên nhất. Trong ví dụ, khi replication rule chạy, nội dung mới được copy từ Remote Site B đến main site thay vì từ Remote Site A.

### [45] Ad hoc replication
- Khi remote user yêu cầu object không có trên preferred file server và không nằm trong replication rule nào, nội dung được giao đến preferred file server và cache ở đó (bước 1) — gọi là ad hoc replication vì không cần admin định nghĩa rule hay job.
- Sau đó nội dung giao cho user từ preferred file server (bước 2).
- Cuối cùng Windchill tự động nhân bản các iteration mới của nội dung được yêu cầu trong một khoảng thời gian định sẵn (bước 3). Khi Predictive Replication được khởi tạo, một replication rule tạm thời nhẹ được tạo để nhân bản iteration mới của các object trong yêu cầu ban đầu; khả năng này gọi là Predictive Replication. Rule có hiệu lực trong khoảng thời gian định sẵn, mặc định ba tháng (three months).
- Ad hoc caching điều khiển bằng `wt.fv.master.adhocCaching.flag`:
  - 0: không ad hoc caching.
  - 1: chỉ ad hoc caching nếu đã có replication rule; nội dung ad hoc lưu theo rule.
  - 2: luôn ad hoc caching. Nội dung lưu theo rule nếu có rule; nếu không có rule thì lưu vào vault là default target của site.

### [46] Local replication for file server
- Là quá trình replication theo lịch hoặc tức thời, copy content file từ main vault sang local replica vault, dùng file system cục bộ.
- Sau khi replica vault được điền, bạn di chuyển thủ công replica vault đến target site nơi nó là cục bộ với một content server cụ thể. Cuối cùng cập nhật database để định nghĩa vị trí replica vault dưới target file server.
- Tránh chu kỳ replication dài qua mạng WAN. Dùng để điền sẵn replica vault lượng lớn content file trước khi triển khai file server.

### [47] User-initiated replication
- Cho phép Replication Manager (người dự đoán một nhóm remote dùng file server cụ thể sẽ cần nội dung) tự nhân bản nội dung chọn trước theo yêu cầu (ad hoc replication) và các iteration mới của nội dung đó được nhân bản trong một khoảng thời gian cố định.
- Các bước:
  1. Vào trang thông tin của object cần replicate.
  2. Menu Actions > Replicate (cũng có thể từ bảng Search Results hoặc Folder Contents).
  3. Chọn target file server site.
  4. (Tùy chọn) chọn All Dependents hoặc Required Dependents để xác định dependency cho CAD documents; chỉ áp dụng cho CAD Document object được chọn.
  5. OK để bắt đầu replication.
- Kết quả job (success, failure, errors...) xem trong cửa sổ Event Console. Object được nhân bản vào vault là default target của site.
- Ghi chú: nếu không thấy Replicate trong menu Actions thì tài khoản không thuộc nhóm Replication Managers.

### [48] Knowledge check (QUIZ)
Q1: True or false? The system uses proximity to find the closest Windchill site to deliver the requested content. — True / False.
Đáp án suy từ nội dung bài: True ([40]).

Q2: Which process pulls the cached content to its designated main vault? — Synchronization / Replication / Revaulting / None of the above.
Đáp án suy từ nội dung bài: Synchronization ([43], [44]).

Q3: Which statement accurately describes the role of databases and LDAP servers in a Windchill file server? — (a) must have its own database and LDAP server for daily operations; (b) stores all metadata in its local database for redundancy; (c) requires LDAP for both installation and ongoing content management; (d) does not require a database and only requires an LDAP server to install and support Info*Engine.
Đáp án suy từ nội dung bài: (d) ([34]).

---

## MODULE 4: Implement content replication

### [50] Objectives
- Xác định cách cài và đăng ký file server; cấu hình replica vault; tạo replication rules; tạo replication schedules; đặt preferred file server; xác định các cân nhắc hiệu năng replication.

### [51] File server installation
Bốn bước lớn cài replica site file server:
1. Đảm bảo đã dùng Product Solution Installer (PSI) cài main site và bật khả năng liên kết với file server replica site.
2. Trước khi cài file server, tạo security key trên main server, export key, copy sang file system của replica site; đồng thời phải khai báo key với replica site trong lúc cài file server. Nhờ public key của main site, replica service xác minh mọi URL xuất phát từ main site; cùng cách xác minh dùng trong quá trình replication để đảm bảo item nhân bản đến từ main site đã đăng ký.
3. Từ vị trí remote, đăng nhập main server và dùng tiện ích File Server Manager để tải phần mềm và key. Gồm File Server Installer Bundle: Web Server, Servlet Engine, Windchill Info*Engine, Windchill Services, PTC Solution Installer, Security Key; có thể kèm các bản cập nhật PTC service pack.
4. File server phải được đăng ký (register) với main site để main site biết replica site.

### [52] Register the file server
- Cả tiện ích Site Administration và File Server Management đều đăng ký được file server mới.
- Tên site file server phải duy nhất, không phân biệt hoa thường, không chứa dấu cách; phải được biết với cùng tên bởi mọi main site.
- URL file server nhập khi đăng ký là giá trị của property `wt.httpgw.url.anonymous` trong `wt.properties` trên file server.
- Phải chọn checkbox File Server khi tạo replication site bằng cửa sổ Site Administration.
- Khi đăng ký có thể liệt kê các file server khác hoặc main server theo thứ tự proximity so với file server hiện tại; site đầu tiên là gần nhất.

### [53] Exercise 5: Register the file server with the main server
1. Còn đăng nhập `wcadmin`. Site > Utilities > File Server Administration > Site Administration. Click icon New để đăng ký site mới.
2. Site Name: `replica`. URL: `http://ptc-replica.ptc.com/Windchill/servlet/WindchillGW` (URL của anonymous gateway của file server). URL này không hợp lệ: file server không tồn tại vì VM không cung cấp hai server; sẽ gây lỗi ở các bài tập sau.
3. Site Type: File Server. Context: tổ chức PTC Power Equipment. Principal: tìm và chọn Administrator, Organization user của context PTC Power Equipment.
4. Định nghĩa proximity list: ở Site Proximity chọn `main`; click Add (>>) để thêm main là site gần nhất của replica. (Không bắt buộc với triển khai một main + một replica; ở đây làm để minh họa.)
5. OK để lưu; quan sát thông báo thành công; đóng cửa sổ Site Management.

### [54] Configure the replica vault
1. Tạo replica host dưới replica site với tên DNS đầy đủ (fully qualified DNS name); cũng có thể dùng IP.
2. Tạo vault dưới replica site; có thể chỉ định làm cache vault; có thể chọn automatic folder creation để quản lý folder tự động.
3. Tạo folder (hoặc Root folder nếu đã chọn automatic folder creation cho vault).
4. Mount folder vào thư mục vật lý trên file server. Đường dẫn là tương đối so với file server.
- Ghi chú: mọi replication vault phải được mount vào thư mục vật lý trên file server.

### [55] Exercise 6: Configure the replica vault
Task 1: Tạo replication host
1. Còn đăng nhập `wcadmin`. Vault Configuration. Mở rộng node Sites, rồi node replica.
2. File > New > Host. Host Name: `ptc-replica.ptc.com`. Menu Site chọn `replica`. OK.
Task 2: Tạo replication vault
1. Chọn node replica. File > New > Vault. Site: `replica`. Name: `replicavault001`. Vault type: Replica Vault.
2. Chọn checkbox Default target for site (mọi object nhân bản của hệ thống được gán vào vault này). Đảm bảo Automatic folder creation được chọn, OK.
Task 3: Tạo replication folder
1. File > New > Folder (root folder). Name: `replicafolder001`. Menu Vault: `replicavault001`. OK.
Task 4 (tiêu đề nguồn ghi "Create a replication host", nội dung thực là mount folder)
1. Mở rộng Hosts, Replica Vaults, Root Folders để xem host, vault, root folder mới. Chọn `replicafolder001`.
2. Object > Mount. Root Path: `W:\replicated_contents`. OK.
3. Sẽ báo lỗi không xác định được trạng thái mount — dự kiến vì replica server không hợp lệ; không thể tạo mount này. OK để bỏ thông báo, rồi Cancel; đóng Vault Configuration.
4. Click File Server Management để xem file server và replication folder mới. (Tùy chọn) lặp lại Exercise 4: user giờ có thể đặt replica server làm preferred.

### [56] Cross-origin resource sharing (CORS)
- Vì lý do bảo mật, Windchill hạn chế http request và chuyển file từ website bên thứ ba. Nhưng file server làm đúng việc đó, nên phải cấu hình Windchill cho phép chuyển file từ replica servers.
- Cấu hình trong `<Windchill_Home>/codebase/WEB-INF/web.xml`. Mẫu văn bản cần thêm có trong Windchill Help Center (tìm "Cross-Origin Resource Sharing").
- Thêm URL và port của remote vào các tham số `cors.allowed.origins` và `antiClickJackingUri`, rồi restart Windchill.
- Không làm trong bài tập vì cấu hình sai web.xml có thể làm Windchill không dùng được và không hoàn thành các bài sau.

### [57] Create replication rules
- Replication rule xác định replica vault nhận content file, dựa trên object type, context, iteration, life cycle state của object.
- Quản lý tại File Server Administration > Content Replication Rules:
  1. Đặt tên rule và (tùy chọn) mô tả.
  2. Chọn context áp dụng (products, libraries hoặc Site).
  3. Chọn data type cần vault và target replication vault nhận nội dung.
  4. Có thể kích hoạt replication theo tiêu chí khác như object iterations, life cycle states, hoặc object creators.

### [58] Exercise 7: Create replication rules
1. Đăng nhập `wcadmin`. Site > Utilities > File Server Administration > Content Replication Rules. Click icon New.
2. Name: `Drill Replication`. Description: `Replicate all drill objects`. Next (bước Context Criteria).
3. Context list chọn Products; chọn checkbox Drill - 650 Series (có thể chọn folder cụ thể). Next (Selection Criteria).
4. Click Add cạnh Criteria để thêm object type. Trong Search Criteria click Find cạnh Object Type; trong cửa sổ Object Type chọn radio Content Holder (chọn mọi object type có content). OK.
5. Menu Criteria chọn Target Replica Vault*; click Add cạnh Criteria; click Find cạnh Target Replica Vault; chọn radio `replicavault001`; OK về cửa sổ New Rule. Finish.
- Theo rule này, mọi nội dung Drill - 650 Series được nhân bản đến replicavault001 ở replica site. Nhưng replica site không hợp lệ và không có mount nên replication sẽ không chạy.
- Lưu ý: bài tập 2 dùng Drill - 750 Series, bài này dùng Drill - 650 Series (đúng như nguồn).

### [59] Create replication schedules
- Có thể replicate ngay hoặc lên lịch bằng cách tạo schedule object cho một replica vault. Schedule object mô tả một thao tác, ví dụ "Replicate to vault B at 4:00 PM".
- Mỗi schedule object độc lập, nên phải tạo một object cho mỗi replica vault. Tạo schedule object đảm bảo đồng bộ diễn ra đều đặn.
- Quản lý qua Replication Scheduler: đặt tên (và mô tả tùy chọn); chọn target replication vault; đặt thời gian và tần suất.

### [60] Exercise 8: Create replication schedules
1. Đăng nhập `wcadmin`. Site > Utilities > File Server Administration > Replication Scheduler. Click icon New Replication Schedule.
2. Name: `Drill Replication Job`. Description: `Daily Replication Schedule`. Next (bước Gathering Rules).
3. Click Find cạnh Target Replica Vault; trong cửa sổ Vault chọn radio `replicavault001`; OK. Next (Scheduling Options).
4. Chọn Scheduled. Click icon Calendar cạnh Start At, chọn ngày mai. Frequency chọn radio Daily (1 day). Finish.

### [61] Replication Performance
- Windchill hỗ trợ replication song song (parallel) và đa luồng (multi-threaded): nhân bản đồng thời tới nhiều file server qua nhiều queue và nhiều thread mỗi thao tác.
- `wt.fv.master.NumOfQueues`: hỗ trợ nhiều replication queue trên nhiều method server trên nhiều server vật lý. Mặc định 3.
- `wt.fv.master.replicationThreadCount`: số thread mỗi replication, hữu ích cho tập dữ liệu lớn. Mặc định 1. Property này điều khiển số thread trong thread pool và số entry có thể submit vào pool; số entry tối đa trong pool có thể gấp đôi số thread. Thread pool được thiết kế xử lý batch, không phải từng item. Nếu số item cần nhân bản nhiều hơn `wt.fv.revaultQuerySize` (mặc định 1000) thì có thể thấy cải thiện khi tăng số thread.
- Trong kiểm thử khả năng mở rộng của PTC, multi-threaded replication đã nhân bản một replication job 75 GB đến 15 file server đồng thời.

### [62] Replication and visualization service
- Có thể đặt kích thước file tối thiểu để content replication xử lý, nhằm gồm cả viewable nhỏ. Cấu hình property và rule cho content replication với Windchill Visualization Service.
- Để replicate viewable: đặt `wt.fv.replicationFileSizeThreshold=0`.
- Property này trong `wt.properties` đặt kích thước file tối thiểu được xử lý bởi content replication (đơn vị byte). Mặc định 10,000, có thể loại các file rất nhỏ.
- Để viewable được replicate, chọn class `DerivedImage` hoặc `WTMarkUp` trong hộp thoại Content Replication Rules khi chỉ định rule; có thể thiết lập rule riêng cho từng class.

### [63] Replication properties
Bảng nguồn có cột Main Site / Remote Site; trong văn bản nguồn chỉ có dấu X mà không rõ cột nào (chi tiết nằm trong hình/bảng gốc), trừ `wt.fv.master.moveItemsBetweenReplicaVaults` có hai dấu X.

| Property | Mô tả |
|---|---|
| `wt.fv.master.verboseProperties` | In các property của main service khi method server khởi động. |
| `wt.fv.purgeNotReplicatedItemOlderThan` | Khoảng thời gian sau đó file nhân bản không thành công trở thành unreferenced. Mặc định 2 days; giá trị nhỏ hơn 2 days bị bỏ qua. |
| `wt.fv.master.replicatePrevCleanedObjects` | Nếu false, ngăn file đã được dọn bằng tùy chọn cleanup tự động bị nhân bản. Mặc định true. |
| `wt.fv.revaultQuerySize` | Số đối tượng tối đa được replicate và lấy trong một truy vấn database. |
| `wt.fv.replicationFileSizeThreshold` | Kích thước file tối thiểu đủ điều kiện replicate. |
| `wt.fv.master.moveItemsBetweenReplicaVaults` (hai dấu X) | Chỉ định một bản nội dung trên remote site. |
| `wt.fv.master.millisecsToWait` | Thời gian trễ trước khi main site gửi lại thông tin cấu hình replica. |
| `wt.fv.master.siteConfigDeliveryAttempts` | Số lần main site thử gửi lại thông tin cấu hình replica. |
| `wt.fv.master.replicationThreadCount` | Số thread cho replication; tối ưu cho tập dữ liệu rất lớn. Mặc định 1. |

- Chỉnh property là hoạt động thiết yếu khi cấu hình content replication. Nếu không đặt qua giao diện đồ họa hoặc mapping file, phải thêm/sửa property bằng tiện ích `xconfmanager`.
- Mọi property này có trong mọi file `wt.properties` trên main và remote site, nhưng nhiều property chỉ liên quan main site hoặc remote site. `wt.fv.replicationFileSizeThreshold` có thể không xuất hiện trong file nhưng vẫn tồn tại và có hiệu lực. Một số property điều khiển vị trí/hành vi file log, quan trọng khi xử lý sự cố.
- Nếu chưa lên kế hoạch chi tiết các content replication site, có thể chưa cung cấp được giá trị đúng cho vài property cho đến khi hoàn tất thiết lập.

### [64] Knowledge check (QUIZ)
Q1: The security key for the replica server is generated on which server? — Main / Replica / PTC License.
Đáp án suy từ nội dung bài: Main ([51] bước 2).

Q2: When configuring a replica vault, which step must you complete first? — Create vaults / Mount folders / Create a host / Create folders.
Đáp án suy từ nội dung bài: Create a host ([54], bước 1).

---

## MODULE: Conclusion

### [66] Glossary
- Bean: Java object có method thực thi được và property có giá trị.
- Cache: kỹ thuật tăng hiệu năng, tạm lưu dữ liệu trên phương tiện nhanh hơn (và đắt hơn) để truy xuất nhanh hơn.
- Cloud: dịch vụ có trên internet hoặc mạng cục bộ.
- Core: bộ xử lý bên trong bộ xử lý, thực thi một thread.
- Daemon: tiến trình Java/Unix chạy liên tục nền; trên Windows gọi là service.
- Design Time: tập tính năng lập trình viên xây vào ứng dụng.
- Directory Server: cơ sở dữ liệu phân cấp, thiết kế để truy xuất nhanh hơn là lưu nhanh; thường lưu user, group, password.
- Garbage Collection: tiến trình Java chạy định kỳ gỡ các item không còn dùng khỏi bộ nhớ, giảm heap size.
- Heap: lượng bộ nhớ mà một tiến trình dùng.
- LDAP: giao thức chuẩn giao tiếp với directory server (Windchill Directory Server, Microsoft Active Directory).
- Method: thao tác chạy trong một process (get/set property, thực hiện tác vụ).
- Process: chương trình thực thi trên máy tính.
- Queue: bảo vệ process khỏi đột biến lưu lượng bằng giữ mọi request trong bộ nhớ trước khi thực thi; luật queue chỉ cho thực thi một request mỗi lần.
- Replication: copy dữ liệu ở nhiều nơi; có thể làm hai nguồn lệch nhau, khi đó phải xác định bản đúng; cũng tốn tài nguyên hệ thống để copy và duy trì đồng bộ.
- Run Time: thông tin/dữ liệu chỉ biết khi ứng dụng đang chạy.
- Service: tiến trình Windows chạy liên tục nền.
- Thread: khả năng của process thực hiện một tác vụ tại một thời điểm; process đa luồng làm được nhiều tác vụ.

### [67] Summary
- Tóm tắt khóa: cấu hình external file storage; xác định và triển khai chiến lược file vaulting; tạo/quản lý vaulting rules; thiết lập và duy trì replication schedules để đồng bộ dữ liệu.

---

## Bảng thuật ngữ Anh–Việt

| Tiếng Việt | English term |
|---|---|
| Lưu trữ file (vaulting) | File vaulting |
| Vault (kho chứa logic) | Vault |
| Đối tượng nhị phân lớn | BLOB (binary large object) |
| Site / cụm | Site (cluster) |
| Máy chủ lưu trữ | Host |
| Thư mục logic | Folder |
| Gắn kết (mount) | Mount |
| Vault bộ đệm / tạm | Cache vault |
| Vault chính | Main vault |
| Vault bản sao nhân bản | Replica vault |
| Luật vaulting | Vaulting rule |
| Chuyển lại vault | Revaulting |
| Vault đích mặc định của hệ thống | Default system target vault |
| Mục tiêu mặc định của site | Default target for site |
| Miền (domain) Windchill | Domain |
| Trạng thái vòng đời | Life cycle state |
| Máy chủ file | Windchill file server |
| Nhân bản nội dung | Content replication |
| Danh sách khoảng cách gần | Proximity list |
| Máy chủ file ưu tiên | Preferred File Server |
| Đồng bộ (kéo) | Synchronization / Synch (Pull) |
| Lịch nhân bản (đẩy) | Replication Schedules (Push) |
| Nhân bản ad hoc | Ad hoc replication |
| Nhân bản dự đoán | Predictive Replication |
| Nhân bản cục bộ | Local replication |
| Nhân bản do người dùng khởi tạo | User-initiated replication |
| Quản lý nhân bản | Replication Manager |
| Tiến trình CAD worker | CAD worker |
| Chia sẻ tài nguyên khác nguồn | Cross-origin resource sharing (CORS) |
| File không còn tham chiếu | Unreferenced file |
| Ngưỡng số file | File threshold |
| Luật nhân bản | Replication rule |
| Máy chủ chính / site chính | Main server / main site |

## Lệnh/đường dẫn/property quan trọng

| Mục | Giá trị / ý nghĩa | Bài |
|---|---|---|
| `wt.fv.forceContentToVault` | true = ép đơn vault; mặc định false (on-premises); khi true: không tạo được >1 vault, Method Server không khởi động nếu >1 vault, rule bị bỏ qua, vault phải là Designated for Cache | [12], [14] |
| `wt.fv.useVaultsForAllContent` | true = nội dung không có rule vào default system vault; false = vào BLOB. Mặc định: [14] ghi true, [22] ghi false | [14], [22] |
| `wt.fv.useFvFileThreshold` | true để bật giới hạn file mỗi folder | [21] |
| `wt.fv.fvFileThreshold=N` | N file tối đa mỗi thư mục; mặc định 50,000; dải ±10% | [21] |
| `wt.fv.revaultOnChange` | default=true; revault nền khi object đổi | [28] |
| `wt.fv.revaultQuerySize` | kích thước bucket revaulting; mặc định 1000 | [28], [61], [63] |
| `wt.fv.master.adhocCaching.flag` | 0 / 1 / 2 | [45] |
| `wt.fv.master.NumOfQueues` | số replication queue; mặc định 3 | [61] |
| `wt.fv.master.replicationThreadCount` | số thread mỗi replication; mặc định 1 | [61], [63] |
| `wt.fv.replicationFileSizeThreshold` | byte tối thiểu; mặc định 10,000; đặt 0 để replicate viewable nhỏ | [62] |
| `wt.fv.purgeNotReplicatedItemOlderThan` | mặc định 2 days (nhỏ hơn bị bỏ qua) | [63] |
| `wt.fv.master.replicatePrevCleanedObjects` | mặc định true | [63] |
| `wt.fv.master.verboseProperties`, `wt.fv.master.moveItemsBetweenReplicaVaults`, `wt.fv.master.millisecsToWait`, `wt.fv.master.siteConfigDeliveryAttempts` | xem bảng [63] | [63] |
| `wt.httpgw.url.anonymous` | giá trị là URL file server (trong `wt.properties` trên file server) | [52] |
| `xconfmanager` | tiện ích thêm/sửa property nếu không dùng GUI/mapping file | [63] |
| `wt.properties` | file chứa property threshold, replication... | [21], [62], [63] |
| `<Windchill_Home>/codebase/WEB-INF/web.xml` | cấu hình CORS: `cors.allowed.origins`, `antiClickJackingUri`; restart Windchill | [56] |
| `vaults\defaultuploadrootfolder` | vị trí ban đầu của cache vault (dưới thư mục cài Windchill) | [26] |
| `defaultuploadvault` | tên cache vault mặc định | [7], [26] |
| `windchill wt.util.jmx.SMJconsole` | mở JConsole từ Windchill Shell | [27] |
| MBean `CacheVaultSynchronizer`: `sysForceSync`, `sysGetSyncHistory`, `sysCheckSyncInterval_Hours()` | đường dẫn com.ptc > MethodServers > MethodServer.<PID> > Monitors; mặc định ba giờ | [26], [27] |
| File Server Administration > Vault Configuration / Vaulting Rules / Content Replication Rules / Replication Scheduler / Site Administration / File Server Management | các tiện ích quản trị | [18], [25], [47]–[60] |
| Quick Links > My Settings > Preferences > Vaulting and Replication > Preferred File Server | đặt file server ưu tiên | [42] |
| Actions > Replicate | user-initiated replication (cần nhóm Replication Managers) | [47] |
| Tài khoản bài tập | `wcadmin`/`wcadmin`; `achen`/`ptc` | [19], [27] |
| Đường dẫn bài tập | `D:\VaultData`, `folder001_Folder_1`, `W:\WCSA-FVAR-Lab-Files\Documents`, `W:\replicated_contents`, `http://ptc-replica.ptc.com/Windchill/servlet/WindchillGW` | [19], [27], [53], [55] |
| Tên đối tượng bài tập | `vault001`, `folder001`, `replica`, `ptc-replica.ptc.com`, `replicavault001`, `replicafolder001`, `Drill Replication`, `Drill Replication Job` | [19], [53]–[60] |

## Những điểm dễ nhầm

1. Hai property gần giống tên: `wt.fv.useFvFileThreshold` (bật/tắt giới hạn) khác `wt.fv.fvFileThreshold` (giá trị N, mặc định 50,000); khác nữa với `wt.fv.replicationFileSizeThreshold` (kích thước byte tối thiểu để replicate, mặc định 10,000).
2. `wt.fv.useVaultsForAllContent`: nguồn ghi mặc định true ở [14] nhưng false ở [22]. Cần kiểm tra bản Help Center khi dùng thực tế.
3. `wt.fv.forceContentToVault` mặc định false; khi true thì vaulting rule bị bỏ qua và Method Server không khởi động nếu còn >1 vault.
4. Cache vault = "phòng chờ" tạm thời; main vault = bản chính vĩnh viễn; replica vault = bản sao vĩnh viễn để tải nhanh. `defaultuploadvault` là cache vault mặc định, nhưng [7] cũng gọi nó là replica vault được chỉ định làm cache.
5. Synchronization (Pull: kéo về main vault chỉ định, tối thiểu mỗi một giờ, mặc định ba giờ) khác Replication (Push: theo schedule cho từng remote site) khác Revaulting (chuyển file khi rule/domain/state đổi). Chu kỳ CacheVaultSynchronizer mặc định ba giờ.
6. Replication yêu cầu đa vault (không có replica vault nếu chỉ có một vault); đơn vault là khuyến nghị nếu không cần tách nội dung hay replication.
7. Ad hoc caching: flag 0/1/2; Predictive Replication tạo rule tạm thời nhẹ, mặc định ba tháng.
8. Folder "logic" trong Windchill khác thư mục vật lý; mount mới liên kết chúng. Không xóa được vault còn folder, không xóa được folder còn content file; xóa folder thì mount bị gỡ.
9. Dải ±10% của giới hạn file: giới hạn 10,000 thì read-only trong khoảng 9,000 đến 11,000 file.
10. File server không cần database/LDAP vận hành, nhưng cần LDAP lúc cài đặt để hỗ trợ Info*Engine.
11. Security key tạo ở main server (không phải replica).
12. Thứ tự cấu hình replica vault: host trước, rồi vault, folder, mount.
13. Exercise 2 dùng Drill - 750 Series, Exercise 7 dùng Drill - 650 Series (đúng như nguồn). Task 4 của Exercise 6 có tiêu đề "Create a replication host" nhưng nội dung thực là mount folder.
14. Các bài tập replica dùng URL/server không hợp lệ nên lỗi mount và replication không chạy là DỰ KIẾN trong VM.
15. Khóa học không áp dụng cho Windchill+.
16. Vaulting rule là domain-specific; phải định nghĩa riêng cho từng domain (kể cả Default và System như bài tập 2).
