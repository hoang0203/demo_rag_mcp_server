---
doc_id: cs_customer_care_workflow_master
department: customer_service
title: Quy trình tiếp nhận, phân loại, giải quyết khiếu nại và chăm sóc khách hàng sau bán (Master)
version: 1.0
effective_date: 2026-01-01
---

# Quy trình tiếp nhận, phân loại, giải quyết khiếu nại và chăm sóc khách hàng sau bán

## 1. Mục đích, phạm vi và nguyên tắc không chồng lấn
### 1.1. Mục đích và tính duy nhất (Single Source of Truth)
Tài liệu này là nguồn quy định gốc duy nhất của công ty về kênh tiếp nhận phản hồi/khiếu nại khách hàng, phân loại mức độ nghiêm trọng của khiếu nại (Severity), cam kết thời gian phản hồi và xử lý theo SLA chăm sóc khách hàng, quy trình 06 bước giải quyết khiếu nại, cơ chế đền bù thiện chí trong phạm vi chăm sóc khách hàng và hoạt động chăm sóc duy trì mối quan hệ sau giao dịch. Mọi tài liệu hướng dẫn vận hành ca trực hoặc kịch bản phản hồi khác chỉ được dẫn chiếu tới mã tài liệu `cs_customer_care_workflow_master` và không được tự ý định nghĩa lại cấp độ khiếu nại hay mốc thời gian SLA tại đây.

### 1.2. Đối tượng và phạm vi áp dụng
- **Đội ngũ thực thi:** Toàn bộ nhân viên Chăm sóc khách hàng (Customer Care Specialist / CS Agent), Trưởng nhóm Chăm sóc khách hàng (CS Team Lead) và bộ phận Vận hành trải nghiệm khách hàng (Customer Experience Ops).
- **Đối tượng khách hàng áp dụng:** Khách hàng doanh nghiệp (B2B), đại lý phân phối và khách hàng cá nhân/đơn vị thụ hưởng dịch vụ đang sử dụng sản phẩm hoặc dịch vụ của công ty.
- **Phạm vi loại trừ:** Các yêu cầu hỗ trợ kỹ thuật nội bộ của nhân viên công ty xử lý theo `it_helpdesk_ticket_workflow_master`; các đề xuất chiết khấu giá, báo giá mới hoặc cấp hạn mức công nợ bán chịu thực hiện theo `sales_commercial_policy_master`; các sự cố rò rỉ dữ liệu hoặc tấn công mạng kích hoạt ngay theo `it_data_privacy_master`.

---

## 2. Kênh tiếp nhận phản hồi và phân loại mức độ khiếu nại (Severity)
### 2.1. Kênh tiếp nhận chính thức và ghi nhận tương tác
- **Kênh tiếp nhận tập trung:** Tổng đài chăm sóc khách hàng (Hotline CS), hộp thư hỗ trợ chính thức (`cs@...`), cổng tương tác khách hàng/CRM và kênh tin nhắn chính thức của doanh nghiệp.
- **Nguyên tắc ghi nhận 100% tương tác:** Mọi cuộc gọi, email hoặc tin nhắn phản hồi/khiếu nại từ khách hàng đều phải được ghi nhận thành phiếu chăm sóc khách hàng (`CS-xxxx`) trên hệ thống CRM/Ticketing trong vòng **15 phút** kể từ lúc phát sinh để đảm bảo truy vết và đo lường SLA.
- **Không xử lý ngoài hệ thống:** Nhân viên CS không tiếp nhận hoặc cam kết xử lý khiếu nại qua tài khoản mạng xã hội cá nhân hoặc tin nhắn cá nhân không được lưu vết trên hệ thống quản lý khách hàng.

### 2.2. Phân loại mức độ khiếu nại (SEV-1 đến SEV-4) và cam kết SLA

| Cấp độ khiếu nại | Tiêu chí nhận diện điển hình | Thời gian phản hồi đầu tiên (First Response SLA) | Thời gian cập nhật tiến độ định kỳ | Thời gian giải quyết mục tiêu (Resolution SLA) |
| :--- | :--- | :--- | :--- | :--- |
| **SEV-1 – Nghiêm trọng** | Dịch vụ cung cấp cho khách hàng ngừng hoạt động hoàn toàn, gây thiệt hại vận hành trực tiếp hoặc có nguy cơ khiếu nại pháp lý/truyền thông diện rộng. | Trong vòng **15 phút** | Mỗi **30 phút** cho đến khi khôi phục | Trong vòng **04 giờ** |
| **SEV-2 – Cao** | Chức năng/hạng mục trọng yếu của khách hàng bị suy giảm nghiêm trọng, giao chậm hàng hóa/dịch vụ ảnh hưởng trực tiếp tiến độ nghiệm thu của khách hàng. | Trong vòng **30 phút** | Mỗi **02 giờ** làm việc | Trong vòng **08 giờ** làm việc (01 ngày làm việc) |
| **SEV-3 – Trung bình** | Khiếu nại về chất lượng tư vấn, sai lệch thông tin chứng từ/hóa đơn nhỏ, hoặc lỗi vận hành có phương án xử lý tạm thời không làm gián đoạn chuỗi cung ứng. | Trong vòng **02 giờ** làm việc | Mỗi **04 giờ** làm việc | Trong vòng **24 giờ** làm việc (03 ngày làm việc) |
| **SEV-4 – Thấp** | Góp ý cải tiến dịch vụ, yêu cầu hướng dẫn sử dụng, câu hỏi thông tin tiến độ đơn hàng thông thường không phát sinh lỗi hay tổn thất. | Trong vòng **04 giờ** làm việc | Theo từng mốc trao đổi | Trong vòng **48 giờ** làm việc (05 ngày làm việc) |

### 2.3. Tạm dừng đồng hồ SLA hợp lệ
Đồng hồ tính thời gian giải quyết (`Resolution SLA`) chỉ được chuyển sang trạng thái chờ (`Pending Customer` / `Pending Third-Party`) khi cần khách hàng cung cấp thêm thông tin, chứng từ, xác nhận lịch làm việc hoặc chờ xác nhận từ bên vận chuyển/đối tác ngoài hệ thống công ty và đã gửi thông báo rõ ràng cho khách hàng.

---

## 3. Quy trình 06 bước tiếp nhận và giải quyết khiếu nại khách hàng
### Bước 1: Tiếp nhận, lắng nghe và xác nhận sơ bộ (Acknowledge)
- Nhân viên CS tiếp nhận thông tin với thái độ chuẩn mực, ghi nhận đầy đủ mã khách hàng, mã đơn hàng/hợp đồng, mô tả sự việc, bằng chứng đính kèm và mức độ ảnh hưởng thực tế.
- Gửi phản hồi xác nhận đã tiếp nhận phiếu (`CS-xxxx`) và thông báo khung thời gian xử lý dự kiến cho khách hàng đúng chuẩn `First Response SLA`.

### Bước 2: Phân loại mức độ (SEV) và phối hợp điều tra nguyên nhân (Triage & Root Cause)
- Gán đúng cấp độ `SEV-1` đến `SEV-4` theo tiêu chí tại Mục 2.2 và liên kết các phiếu liên quan nếu nhiều khách hàng cùng phản ánh một vấn đề.
- Nếu sự việc liên quan đến nghiệp vụ chuyên môn của bộ phận khác (Kho vận, Kỹ thuật/IT, Sản xuất, Kế toán công nợ hoặc Kinh doanh), CS tạo tác vụ phối hợp nội bộ (`Internal Escalation`) kèm toàn bộ hồ sơ sự việc; các bộ phận liên quan có trách nhiệm cung cấp đánh giá nguyên nhân trong thời hạn phù hợp để đảm bảo kịp mốc `Resolution SLA`.

### Bước 3: Đề xuất phương án xử lý và trao đổi với khách hàng (Action Plan & Alignment)
- CS tổng hợp phương án khắc phục trực tiếp, mốc thời gian hoàn tất và phương án hỗ trợ/giảm nhẹ ảnh hưởng (nếu có) để trao đổi minh bạch với khách hàng.
- Với các trường hợp `SEV-1` và `SEV-2`, CS Team Lead rà soát nội dung phản hồi trước khi gửi nhằm đảm bảo thống nhất thông điệp và cam kết.

### Bước 4: Thực thi khắc phục và giám sát tiến độ (Execution & Monitoring)
- Đầu mối phụ trách thực hiện phương án đã thống nhất; CS theo dõi sát mốc thời gian cập nhật tiến độ tại Mục 2.2 và chủ động báo trước cho khách hàng nếu phát sinh yếu tố khách quan làm thay đổi mốc thời gian dự kiến.
- Khi thời gian xử lý chạm **75% ngưỡng Resolution SLA** mà chưa hoàn tất, hệ thống cảnh báo tự động tới CS Team Lead để kích hoạt hỗ trợ ưu tiên.

### Bước 5: Xác nhận kết quả với khách hàng và đóng phiếu (Confirmation & Closure)
- Sau khi hoàn tất xử lý, CS thông báo chi tiết kết quả khắc phục và nguyên nhân gốc rễ (đối với `SEV-1` / `SEV-2`) cho khách hàng kiểm tra và xác nhận.
- Phiếu được chuyển sang trạng thái `Resolved` khi khách hàng xác nhận hài lòng hoặc sau **48 giờ làm việc** kể từ lúc gửi thông báo hoàn tất mà khách hàng không phản hồi khiếu nại tiếp; sau **24 giờ làm việc** kể từ khi `Resolved`, hệ thống chuyển sang `Closed` và gửi khảo sát mức độ hài lòng (CSAT).

### Bước 6: Lưu trữ bài học kinh nghiệm và phòng ngừa tái diễn (Post-Mortem & Prevention)
- Đối với mọi khiếu nại mức `SEV-1` và `SEV-2`, CS phối hợp bộ phận liên quan lập báo cáo nguyên nhân gốc rễ và biện pháp phòng ngừa (`CAPA`) trong vòng **03 ngày làm việc** sau khi đóng phiếu.
- Các lỗi lặp lại từ **03 lần trở lên** trong vòng 30 ngày được tổng hợp để đề xuất cải tiến quy trình hoặc sản phẩm/dịch vụ.

---

## 4. Thẩm quyền xử lý thiện chí và chăm sóc khách hàng sau bán
### 4.1. Hạn mức hỗ trợ thiện chí trong chăm sóc khách hàng (Goodwill Support)
Nhằm duy trì trải nghiệm tích cực khi phát sinh sai sót dịch vụ thuộc trách nhiệm của công ty, thẩm quyền phê duyệt các khoản hỗ trợ/đền bù thiện chí phi tài chính hoặc dịch vụ bổ sung được phân cấp như sau:
- **CS Agent:** Được chủ động gửi quà tặng/voucher dịch vụ giá trị nhỏ hoặc ưu tiên xử lý/giao lại theo danh mục chuẩn tối đa **500.000 VNĐ/phiếu** cho các sự cố `SEV-3` / `SEV-4`.
- **CS Team Lead:** Được phê duyệt gói hỗ trợ thiện chí/dịch vụ bù đắp từ trên **500.000 VNĐ đến 3.000.000 VNĐ/phiếu** đối với các khiếu nại `SEV-2` / `SEV-3`.
- **Trưởng bộ phận Chăm sóc khách hàng (Head of CS) / Giám đốc Vận hành:** Phê duyệt các phương án hỗ trợ đặc biệt trên **3.000.000 VNĐ/phiếu** hoặc trường hợp `SEV-1` có tác động lớn đến khách hàng trọng điểm.

### 4.2. Chương trình chăm sóc định kỳ sau bán hàng (Post-Sales Care)
- **Kích hoạt và nghiệm thu đầu kỳ (Onboarding Check-in):** Thực hiện liên hệ kiểm tra trải nghiệm sử dụng ban đầu trong vòng **03 đến 07 ngày làm việc** sau khi bàn giao đơn hàng hoặc kích hoạt dịch vụ thành công.
- **Chăm sóc định kỳ và đo lường CSAT/NPS:** Thực hiện khảo sát mức độ hài lòng sau mỗi lần đóng phiếu hỗ trợ (`CSAT`) và đánh giá mức độ sẵn sàng giới thiệu định kỳ mỗi quý (`NPS`) để kịp thời nhận diện rủi ro rời bỏ (Churn Risk) và chuyển thông tin chăm sóc tiếp theo cho bộ phận phụ trách tài khoản khách hàng.

---

## 5. Phân định ranh giới với các tài liệu Master khác (Tham chiếu)
Để duy trì nguyên tắc không trùng lặp dữ liệu (Anti-Overlap) trong kho tri thức nội bộ, các nội dung liên quan dưới đây được quy định độc lập tại các tài liệu master khác:
- **Khung chiết khấu thương mại, phê duyệt giảm giá ngoài khung, cấp hạn mức tín dụng/khóa công nợ và đổi/trả hàng hóa thương mại:** Xem tài liệu `sales_commercial_policy_master` (Phòng Kinh doanh).
- **Quy trình tiếp nhận và xử lý sự cố/yêu cầu kỹ thuật nội bộ của nhân viên công ty:** Xem tài liệu `it_helpdesk_ticket_workflow_master` (Phòng IT).
- **Khung phân loại dữ liệu khách hàng (`PII`), quy tắc chia sẻ thông tin bảo mật và ứng cứu sự cố rò rỉ dữ liệu:** Xem tài liệu `it_data_privacy_master` (Phòng IT).
- **Chỉ tiêu đánh giá hiệu suất (`IND_KPI` / `CMP_KPI`) và xếp loại định kỳ của nhân sự chăm sóc khách hàng:** Xem tài liệu `hr_kpi_evaluation_master` (Phòng HR).