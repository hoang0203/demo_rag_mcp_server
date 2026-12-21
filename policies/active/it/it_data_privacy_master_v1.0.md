---
doc_id: it_data_privacy_master
department: it
title: Chính sách phân loại, bảo mật dữ liệu và kiểm soát truy cập thông tin (Master)
version: 1.0
effective_date: 2026-01-01
---

# Chính sách phân loại, bảo mật dữ liệu và kiểm soát truy cập thông tin

## 1. Mục đích, phạm vi và nguyên tắc không chồng lấn
### 1.1. Mục đích và tính duy nhất (Single Source of Truth)
Tài liệu này là nguồn quy định gốc duy nhất của công ty về cấp độ phân loại dữ liệu, nguyên tắc cấp quyền truy cập, yêu cầu mã hóa, lưu trữ, chia sẻ dữ liệu nội bộ/bên ngoài và quy trình ứng phó khi xảy ra sự cố rò rỉ dữ liệu. Mọi tài liệu đào tạo hoặc hướng dẫn vận hành kỹ thuật khác chỉ được dẫn chiếu tới mã tài liệu `it_data_privacy_master` và không được tự ý định nghĩa lại tiêu chuẩn phân loại hay quy định lưu trữ dữ liệu tại đây.

### 1.2. Đối tượng và phạm vi tài sản dữ liệu áp dụng
- **Đối tượng tuân thủ:** Toàn bộ nhân sự chính thức, nhân sự thử việc, thực tập sinh, cộng tác viên, chuyên gia tư vấn và nhà thầu/đối tác bên thứ ba có quyền truy cập vào hệ thống công nghệ thông tin, kho dữ liệu (Data Warehouse), cơ sở dữ liệu sản xuất hoặc tài liệu lưu trữ của công ty.
- **Phạm vi tài sản dữ liệu:** Bao gồm toàn bộ dữ liệu số hóa và tài liệu vật lý được tạo lập, thu thập, xử lý, truyền tải hoặc lưu trữ trên máy trạm cá nhân, máy chủ nội bộ, hạ tầng đám mây (Cloud), ứng dụng SaaS, hệ thống email, công cụ nhắn tin doanh nghiệp và thiết bị lưu trữ di động.

---

## 2. Khung phân loại dữ liệu (Data Classification) và quy tắc xử lý
Mọi tài sản dữ liệu của công ty bắt buộc được gán nhãn và bảo vệ theo **04 cấp độ bảo mật** dưới đây:

| Cấp độ phân loại | Mã nhãn | Định nghĩa & Ví dụ điển hình | Yêu cầu bảo vệ bắt buộc |
| :--- | :--- | :--- | :--- |
| **Cấp 1: Công khai** | `PUBLIC` | Thông tin đã được phê duyệt phát hành rộng rãi ra công chúng (thông cáo báo chí, mô tả tuyển dụng công khai, tài liệu giới thiệu sản phẩm). | Đảm bảo tính toàn vẹn nội dung; chỉ người có thẩm quyền truyền thông mới được cập nhật nguồn gốc. |
| **Cấp 2: Nội bộ** | `INTERNAL` | Tài liệu vận hành thông thường dành cho toàn thể nhân sự (sổ tay văn hóa, biểu mẫu hành chính chung, thông báo sự kiện nội bộ). | Chỉ lưu trữ trên hệ thống quản trị nội bộ đã xác thực SSO; không đăng tải lên nền tảng công cộng khi chưa được duyệt. |
| **Cấp 3: Hạn chế / Mật** | `CONFIDENTIAL` | Dữ liệu kinh doanh nhạy cảm, hợp đồng thương mại, báo cáo tài chính chưa công bố, dữ liệu khách hàng (PII), hồ sơ lương thưởng & đánh giá KPI cá nhân (`hr_kpi_evaluation_master`). | Bắt buộc phân quyền theo vai trò (RBAC), mã hóa khi truyền tải (TLS 1.2+) và lưu trữ (AES-256), cấm tải về thiết bị cá nhân không được quản lý. |
| **Cấp 4: Tuyệt mật** | `RESTRICTED` | Mã nguồn lõi, khóa bí mật (API Keys, Private Keys, DB Credentials), dữ liệu tài chính chiến lược M&A, dữ liệu định danh đặc biệt và nhật ký kiểm toán bảo mật. | Áp dụng nguyên tắc đặc quyền tối thiểu (Least Privilege) + xác thực đa yếu tố (MFA), lưu trữ trong trình quản lý bí mật (Secret Manager/Vault), ghi log toàn bộ phiên truy cập. |

---

## 3. Kiểm soát truy cập, lưu trữ và chia sẻ dữ liệu
### 3.1. Nguyên tắc cấp quyền và rà soát định kỳ
- **Nguyên tắc Need-to-Know và Least Privilege:** Nhân sự chỉ được cấp quyền truy cập tối thiểu cần thiết để thực hiện đúng nhiệm vụ chuyên môn hiện tại; không cấp quyền quản trị (`Admin` / `Superuser`) mặc định cho tài khoản vận hành hàng ngày.
- **Vòng đời tài khoản (Joiner – Mover – Leaver):**
  - Khi nhân sự điều chuyển bộ phận (`Mover`), quyền truy cập của vị trí cũ phải được thu hồi trong vòng **24 giờ** kể từ thời điểm quyết định điều chuyển có hiệu lực.
  - Khi nhân sự chấm dứt hợp đồng lao động (`Leaver`), bộ phận IT phải vô hiệu hóa toàn bộ tài khoản SSO, VPN, email và thu hồi token truy cập chậm nhất vào **17:30 ngày làm việc cuối cùng** (hoặc **ngay lập tức** trong vòng 30 phút đối với trường hợp sa thải kỷ luật).
- **Rà soát quyền định kỳ (Access Review):** Trưởng bộ phận và chủ sở hữu dữ liệu (Data Owner) phải rà soát danh sách người dùng có quyền truy cập dữ liệu mức `CONFIDENTIAL` và `RESTRICTED` định kỳ **mỗi quý (03 tháng/lần)**.

### 3.2. Quy định sử dụng công cụ AI công cộng và truyền dữ liệu ra bên ngoài
- **Cấm nạp dữ liệu nhạy cảm lên AI công cộng:** Nghiêm cấm sao chép, tải lên hoặc nhập dữ liệu thuộc nhóm `CONFIDENTIAL` hoặc `RESTRICTED` (bao gồm dữ liệu khách hàng, mã nguồn nội bộ, thông tin lương/KPI, khóa API, cấu trúc cơ sở dữ liệu sản xuất) vào các công cụ AI tạo sinh công cộng chưa ký thỏa thuận bảo mật doanh nghiệp (Enterprise DPA) với công ty.
- **Chia sẻ dữ liệu với đối tác bên ngoài:** Việc truyền dữ liệu mức `CONFIDENTIAL` trở lên cho bên thứ ba bắt buộc phải có Thỏa thuận bảo mật thông tin (NDA) hoặc Hợp đồng xử lý dữ liệu (DPA) còn hiệu lực, sử dụng kênh truyền mã hóa có đặt mật khẩu/thời hạn hết hạn liên kết và được Trưởng bộ phận cùng đại diện bộ phận IT phê duyệt.
- **Thiết bị lưu trữ ngoài:** Cấm sử dụng USB cá nhân, ổ cứng di động không mã hóa hoặc dịch vụ lưu trữ đám mây cá nhân (Google Drive cá nhân, Dropbox cá nhân) để sao lưu tài liệu công việc.

---

## 4. Lưu trữ vòng đời dữ liệu (Data Retention) và hủy dữ liệu an toàn
### 4.1. Thời hạn lưu trữ tiêu chuẩn theo nhóm dữ liệu
Dữ liệu chỉ được lưu giữ trong khoảng thời gian phục vụ mục đích nghiệp vụ hợp pháp hoặc tuân thủ quy định pháp luật hiện hành:
- **Nhật ký truy cập hệ thống và bảo mật (Security & Audit Logs):** Lưu trữ trực tuyến tối thiểu **12 tháng** và lưu trữ lạnh (Cold Archive) tối thiểu **24 tháng** để phục vụ điều tra sự cố.
- **Dữ liệu giao dịch tài chính, kế toán, hợp đồng và hồ sơ nhân sự/tiền lương:** Lưu trữ theo thời hạn bắt buộc của pháp luật kế toán, thuế và lao động hiện hành (tối thiểu từ **05 năm đến 10 năm** tùy loại chứng từ).
- **Dữ liệu khách hàng và dữ liệu vận hành tạm thời:** Xóa hoặc ẩn danh hóa (Anonymization/Masking) trong vòng **30 ngày** kể từ khi hoàn tất mục đích xử lý hoặc nhận được yêu cầu xóa dữ liệu hợp lệ từ chủ thể dữ liệu.

### 4.2. Quy chuẩn tiêu hủy dữ liệu khi hết hạn hoặc thanh lý thiết bị
- **Dữ liệu số:** Thực hiện xóa ghi đè an toàn (Secure Erase) hoặc hủy khóa giải mã (Crypto-shredding) đối với các phân vùng lưu trữ đám mây và cơ sở dữ liệu sao lưu.
- **Thiết bị phần cứng và tài liệu giấy:** Ổ cứng máy chủ/máy trạm trước khi thanh lý hoặc tái cấp phát phải được xóa dữ liệu đạt chuẩn kỹ thuật của bộ phận IT; tài liệu giấy mức `CONFIDENTIAL` trở lên bắt buộc hủy bằng máy cắt vụn (cross-cut shredder).

---

## 5. Ứng phó sự cố bảo mật dữ liệu và chế tài xử lý
### 5.1. Nghĩa vụ báo cáo khẩn cấp khi phát hiện sự cố
Mọi nhân sự khi phát hiện hoặc nghi ngờ xảy ra sự cố an toàn thông tin (mất laptop/điện thoại công việc, gửi nhầm email chứa dữ liệu mật ra ngoài, lộ mật khẩu/API key, phát hiện truy cập trái phép hoặc mã độc) phải báo cáo ngay cho đội Ứng cứu sự cố của bộ phận IT trong vòng **01 giờ** kể từ thời điểm phát hiện. Nghiêm cấm hành vi tự ý xóa nhật ký hệ thống hoặc che giấu sự cố.

### 5.2. Phân loại mức độ sự cố và thời hạn xử lý

| Mức độ sự cố | Tiêu chí nhận diện | Thời hạn phản hồi ban đầu (SLA) | Cơ quan/Cấp quản lý tiếp nhận báo cáo |
| :--- | :--- | :--- | :--- |
| **Mức 1: Nghiêm trọng (Critical)** | Rò rỉ dữ liệu `RESTRICTED` hoặc dữ liệu định danh khách hàng quy mô lớn; hệ thống lõi bị chiếm quyền điều khiển hoặc mã hóa tống tiền. | Trong vòng **15 phút** | Trưởng bộ phận IT, Ban Giám đốc (CEO/CTO) và Bộ phận Pháp chế. |
| **Mức 2: Cao (High)** | Lộ dữ liệu `CONFIDENTIAL` phạm vi hẹp; tài khoản đặc quyền bị xâm nhập nhưng đã cô lập kịp thời. | Trong vòng **01 giờ** | Trưởng bộ phận IT và Trưởng phòng ban chủ quản dữ liệu. |
| **Mức 3: Trung bình / Thấp (Medium/Low)** | Gửi nhầm tài liệu `INTERNAL` nội bộ sai nhóm nhận; mất thiết bị đã bật mã hóa toàn ổ đĩa và khóa từ xa thành công. | Trong vòng **04 giờ** | Đội vận hành IT và Quản lý trực tiếp. |

### 5.3. Xử lý vi phạm
Hành vi cố ý làm rò rỉ dữ liệu, chia sẻ trái phép khóa truy cập hoặc không tuân thủ quy định tại tài liệu này sẽ bị xem xét xử lý kỷ luật lao động tương ứng mức độ thiệt hại (từ khiển trách, hạ bậc xếp loại tuân thủ `CMP_KPI` trong kỳ đánh giá đến sa thải và truy cứu trách nhiệm bồi thường thiệt hại theo pháp luật).

---

## 6. Phân định ranh giới với các tài liệu Master khác (Tham chiếu)
Để duy trì nguyên tắc không trùng lặp dữ liệu (Anti-Overlap) trong kho tri thức nội bộ, các nội dung liên quan dưới đây được quy định độc lập tại các tài liệu master khác:
- **Quy định kỹ thuật cấu hình VPN, mật khẩu, quản lý thiết bị đầu cuối (MDM) và cài đặt phần mềm trên máy trạm:** Xem tài liệu `it_workstation_network_master` (Phòng IT).
- **Quy tắc trừ điểm nhóm tuân thủ (`CMP_KPI`) và hạ bậc xếp loại hiệu suất khi vi phạm kỷ luật bảo mật:** Xem tài liệu `hr_kpi_evaluation_master` (Phòng HR).
- **Quy trình chấm dứt hợp đồng lao động, bàn giao tài sản vật lý và thanh toán cuối kỳ khi nghỉ việc:** Xem tài liệu `hr_offboarding_termination_master` (Phòng HR).