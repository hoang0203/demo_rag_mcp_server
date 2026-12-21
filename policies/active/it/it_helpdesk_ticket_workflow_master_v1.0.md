---
doc_id: it_helpdesk_ticket_workflow_master
department: it
title: Quy trình tiếp nhận, phân loại và xử lý yêu cầu hỗ trợ IT Helpdesk (Master)
version: 1.0
effective_date: 2026-01-01
---

# Quy trình tiếp nhận, phân loại và xử lý yêu cầu hỗ trợ IT Helpdesk

## 1. Mục đích, phạm vi và nguyên tắc không chồng lấn
### 1.1. Mục đích và tính duy nhất (Single Source of Truth)
Tài liệu này là nguồn quy định gốc duy nhất của công ty về kênh tiếp nhận yêu cầu hỗ trợ công nghệ thông tin (IT Ticket), phân loại loại hình yêu cầu (Sự cố vs. Yêu cầu dịch vụ), ma trận ưu tiên (Priority Matrix), cam kết thời gian phản hồi và xử lý (SLA), luồng leo thang (Escalation) và quy tắc đóng phiếu yêu cầu. Mọi tài liệu hướng dẫn nội bộ khác chỉ được dẫn chiếu tới mã tài liệu `it_helpdesk_ticket_workflow_master` và không được tự ý định nghĩa lại thời hạn SLA hay cấp độ ưu tiên tại đây.

### 1.2. Đối tượng và phạm vi áp dụng
- **Người gửi yêu cầu (End-User / Requester):** Toàn bộ nhân sự chính thức, nhân sự thử việc, thực tập sinh và cộng tác viên được cấp tài khoản hệ thống của công ty.
- **Đội ngũ thực thi (IT Support Tiers):** Bộ phận IT Helpdesk tuyến 1 (`Tier 1`), Quản trị hệ thống/Mạng tuyến 2 (`Tier 2`), Kỹ thuật ứng dụng/Dữ liệu tuyến 3 (`Tier 3`) và các nhà cung cấp bên thứ ba theo hợp đồng bảo trì.
- **Phạm vi loại trừ:** Các sự cố an toàn thông tin nghiêm trọng (rò rỉ dữ liệu mật, mã độc tống tiền, xâm nhập trái phép) không xử lý theo quy trình ticket thông thường mà kích hoạt ngay quy trình ứng cứu khẩn cấp tại `it_data_privacy_master`.

---

## 2. Kênh tiếp nhận và quy chuẩn tạo phiếu yêu cầu (Ticket Creation)
### 2.1. Kênh tiếp nhận chính thức
- **Cổng dịch vụ IT nội bộ (IT Service Portal):** Kênh bắt buộc cho mọi yêu cầu hỗ trợ thông thường, cấp phát phần mềm, thay đổi quyền truy cập và báo lỗi thiết bị.
- **Đường dây nóng (IT Hotline) / Kênh chat khẩn cấp:** Chỉ sử dụng khi người dùng mất hoàn toàn kết nối mạng/hệ thống không thể truy cập IT Service Portal, hoặc gặp sự cố mức độ `P1 - Nghiêm trọng`. Sau khi tiếp nhận qua điện thoại, nhân viên IT Helpdesk bắt buộc tạo ticket đại diện trên hệ thống ngay trong vòng **15 phút** để theo dõi SLA.
- **Từ chối xử lý qua kênh cá nhân:** IT Helpdesk không tiếp nhận và không cam kết SLA đối với các yêu cầu gửi qua tin nhắn cá nhân, trao đổi hành lang hoặc email không đi qua hệ thống tạo ticket tập trung.

### 2.2. Phân loại nhóm yêu cầu (Ticket Categorization)
Mọi ticket khi khởi tạo phải được phân vào một trong ba nhóm chính:
1. **Sự cố (Incident):** Sự gián đoạn ngoài ý muốn hoặc suy giảm chất lượng của một dịch vụ/thiết bị IT đang hoạt động (ví dụ: hỏng laptop, mất kết nối VPN, lỗi đăng nhập SSO, treo phần mềm kế toán).
2. **Yêu cầu dịch vụ (Service Request):** Yêu cầu tiêu chuẩn đã được định nghĩa sẵn quy trình phê duyệt (ví dụ: cài đặt phần mềm trong danh mục cho phép, cấp quyền truy cập thư mục dùng chung, đặt lại mật khẩu, mượn thiết bị trình chiếu).
3. **Yêu cầu thay đổi (Change Request):** Yêu cầu điều chỉnh cấu hình hệ thống, nâng cấp hạ tầng hoặc mở cổng kết nối có khả năng ảnh hưởng đến nhiều người dùng (yêu cầu đánh giá rủi ro và phê duyệt của Trưởng bộ phận IT trước khi thực hiện).

---

## 3. Ma trận mức độ ưu tiên (Priority) và cam kết thời gian (SLA)
### 3.1. Quy tắc xác định mức độ ưu tiên
Mức độ ưu tiên của ticket được xác định dựa trên giao điểm giữa **Mức độ ảnh hưởng (Impact)** và **Tính khẩn cấp (Urgency)**:

| Mức ưu tiên | Tiêu chí nhận diện điển hình | Thời gian phản hồi đầu tiên (Response SLA) | Thời gian khắc phục mục tiêu (Resolution SLA) |
| :--- | :--- | :--- | :--- |
| **P1 – Nghiêm trọng (Critical)** | Ngừng trệ toàn bộ hệ thống lõi (ERP, Email, Mạng văn phòng, SSO) hoặc ảnh hưởng trực tiếp toàn công ty / một phòng ban vận hành trọng yếu mà không có giải pháp thay thế. | Trong vòng **15 phút** | Trong vòng **02 giờ** |
| **P2 – Cao (High)** | Ảnh hưởng nghiêm trọng đến một nhóm nhân sự (từ 03 người trở lên) hoặc khiến một nhân sự chủ chốt không thể thực hiện nghiệp vụ chính (ví dụ: hỏng máy trạm chính, lỗi kết nối dữ liệu trong kỳ khóa sổ). | Trong vòng **30 phút** | Trong vòng **04 giờ** làm việc |
| **P3 – Trung bình (Medium)** | Sự cố đơn lẻ của một cá nhân nhưng vẫn còn phương án làm việc tạm thời (Workaround), hoặc các yêu cầu dịch vụ tiêu chuẩn (cấp quyền, cài phần mềm có sẵn). | Trong vòng **02 giờ** làm việc | Trong vòng **08 giờ** làm việc (01 ngày làm việc) |
| **P4 – Thấp (Low)** | Yêu cầu tư vấn hướng dẫn sử dụng, tối ưu hóa cấu hình không khẩn cấp, yêu cầu cấp phát/nâng cấp thiết bị phụ trợ theo kế hoạch. | Trong vòng **04 giờ** làm việc | Trong vòng **24 giờ** làm việc (03 ngày làm việc) |

### 3.2. Quy tắc tạm dừng đồng hồ SLA (SLA Clock Pause)
Đồng hồ tính thời gian xử lý (`Resolution SLA`) chỉ được phép tạm dừng (`Pending` / `On Hold`) trong các trường hợp hợp lệ sau:
- Đang chờ người gửi yêu cầu cung cấp thêm thông tin, ảnh chụp màn hình lỗi hoặc xác nhận lịch hẹn từ xa (`Pending User Info`).
- Đang chờ cấp quản lý trực tiếp hoặc chủ sở hữu dữ liệu (Data Owner) phê duyệt quyền truy cập (`Pending Approval`).
- Đang chờ linh kiện thay thế từ nhà cung cấp bên thứ ba đã có mã vận đơn/xác nhận bảo hành (`Pending Vendor`).

---

## 4. Quy trình 06 bước xử lý yêu cầu từ lúc tiếp nhận đến khi đóng phiếu
### Bước 1: Tiếp nhận và kiểm tra tính hợp lệ (Intake & Validation)
- Hệ thống tự động cấp mã định danh ticket (`INC-xxxx` hoặc `SR-xxxx`) và gửi xác nhận cho người dùng.
- Nhân viên IT Helpdesk (`Tier 1`) kiểm tra thông tin mô tả lỗi, thiết bị liên quan và trạng thái phê duyệt (nếu là yêu cầu cấp quyền dữ liệu mức `CONFIDENTIAL` trở lên phải có phê duyệt của Trưởng bộ phận theo quy định tại `it_data_privacy_master`).

### Bước 2: Phân loại, gán mức ưu tiên và điều phối (Triage & Routing)
- Nhân viên `Tier 1` chuẩn hóa danh mục lỗi, xác nhận mức ưu tiên (`P1` đến `P4`) và tự nhận xử lý nếu thuộc phạm vi hỗ trợ tuyến 1.
- Nếu yêu cầu vượt quá thẩm quyền kỹ thuật của `Tier 1`, thực hiện chuyển tuyến (`Functional Escalation`) sang `Tier 2` (Hạ tầng/Mạng) hoặc `Tier 3` (Ứng dụng/Dữ liệu) kèm đầy đủ nhật ký kiểm tra sơ bộ.

### Bước 3: Chẩn đoán và xử lý kỹ thuật (Diagnosis & Resolution)
- Ưu tiên hỗ trợ từ xa qua công cụ điều khiển máy trạm đã được công ty cấp phép (có sự đồng ý hiển thị trên màn hình của người dùng) trước khi hỗ trợ trực tiếp tại bàn làm việc.
- Mọi thao tác cài đặt phần mềm, can thiệp cấu hình hoặc truy cập từ xa phải được ghi chú đầy đủ vào nhật ký xử lý nội bộ (Work Notes) trên ticket.

### Bước 4: leo thang cảnh báo khi sắp quá hạn SLA (Hierarchical Escalation)
- Khi thời gian xử lý đạt **75% ngưỡng Resolution SLA** mà chưa có phương án khắc phục dứt điểm, hệ thống tự động gửi cảnh báo cho Trưởng nhóm IT Helpdesk.
- Đối với ticket mức **P1** quá **01 giờ** chưa xác định được nguyên nhân gốc rễ, Trưởng nhóm IT Helpdesk bắt buộc báo cáo trực tiếp cho Trưởng bộ phận IT để huy động nguồn lực ứng cứu liên nhóm.

### Bước 5: Nghiệm thu và xác nhận của người dùng (Verification & Resolved)
- Sau khi khắc phục xong, kỹ thuật viên chuyển trạng thái ticket sang `Resolved` và mô tả rõ nguyên nhân cùng cách xử lý để người dùng kiểm tra lại.
- Người dùng xác nhận kết quả trong vòng **24 giờ làm việc** kể từ lúc nhận thông báo `Resolved`.

### Bước 6: Đóng phiếu tự động và khảo sát chất lượng (Closure & CSAT)
- Nếu người dùng xác nhận đã xử lý thành công hoặc không có phản hồi khiếu nại sau **48 giờ làm việc** kể từ thời điểm chuyển sang `Resolved`, hệ thống tự động đóng ticket (`Closed`).
- Ticket đã đóng (`Closed`) không thể mở lại trực tiếp; nếu lỗi tái phát sau thời điểm đóng phiếu, người dùng tạo ticket mới và dẫn chiếu mã ticket cũ để bộ phận IT theo dõi lỗi lặp lại (`Problem Management`).

---

## 5. Phân định ranh giới với các tài liệu Master khác (Tham chiếu)
Để duy trì nguyên tắc không trùng lặp dữ liệu (Anti-Overlap) trong kho tri thức nội bộ, các nội dung liên quan dưới đây được quy định độc lập tại các tài liệu master khác:
- **Khung phân loại dữ liệu (`PUBLIC`, `INTERNAL`, `CONFIDENTIAL`, `RESTRICTED`), quy tắc cấp quyền truy cập và ứng cứu sự cố rò rỉ dữ liệu:** Xem tài liệu `it_data_privacy_master` (Phòng IT).
- **Danh mục phần mềm được phép cài đặt, tiêu chuẩn cấu hình máy trạm, chính sách mật khẩu và kết nối VPN:** Xem tài liệu `it_workstation_network_master` (Phòng IT).
- **Quy trình cấp phát, bàn giao, thu hồi và bồi thường hư hỏng/mất mát tài sản phần cứng (laptop, màn hình, thiết bị ngoại vi):** Xem tài liệu `adm_asset_management_master` (Phòng Hành chính - Quản trị).