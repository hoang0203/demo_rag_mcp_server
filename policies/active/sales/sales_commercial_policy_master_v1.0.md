---
doc_id: sales_commercial_policy_master
department: sales
title: Chính sách bán hàng, khung chiết khấu thương mại, hạn mức công nợ và quy trình đơn hàng (Master)
version: 1.0
effective_date: 2026-01-01
---

# Chính sách bán hàng, khung chiết khấu thương mại, hạn mức công nợ và quy trình đơn hàng

## 1. Mục đích, phạm vi và nguyên tắc không chồng lấn
### 1.1. Mục đích và tính duy nhất (Single Source of Truth)
Tài liệu này là nguồn quy định gốc duy nhất của công ty về bảng giá niêm yết, khung chiết khấu thương mại theo phân khúc khách hàng, thẩm quyền phê duyệt giảm giá ngoài khung, điều kiện cấp hạn mức tín dụng (bán chịu), quy trình xác nhận đơn hàng và nguyên tắc đổi/trả hàng hóa thương mại. Mọi tài liệu đào tạo đội ngũ kinh doanh hoặc đề xuất thương mại khác chỉ được dẫn chiếu tới mã tài liệu `sales_commercial_policy_master` và không được tự ý định nghĩa lại tỷ lệ chiết khấu hay thẩm quyền duyệt giá tại đây.

### 1.2. Đối tượng và kênh bán hàng áp dụng
- **Đội ngũ thực thi:** Toàn bộ nhân sự thuộc khối Kinh doanh (B2B Enterprise Sales, SMB Sales, Channel/Distributor Sales, Account Management) và bộ phận Hỗ trợ kinh doanh (Sales Admin / Sales Ops).
- **Nhóm khách hàng áp dụng:** Khách hàng doanh nghiệp trực tiếp (End-User B2B), đại lý phân phối cấp 1, đại lý cấp 2 và khách hàng dự án ký hợp đồng thương mại trực tiếp với công ty.
- **Phạm vi loại trừ:** Các chương trình khuyến mãi ngắn hạn theo chiến dịch Marketing (< 30 ngày) được ban hành theo phụ lục phê duyệt riêng và không làm thay đổi khung chiết khấu chuẩn tại tài liệu này.

---

## 2. Cấu trúc giá niêm yết và khung chiết khấu thương mại
### 2.1. Nguyên tắc áp dụng giá niêm yết (List Price)
- Mọi báo giá gửi khách hàng bắt buộc khởi tạo từ **Bảng giá niêm yết hiện hành** được ban hành trên hệ thống CRM/ERP; nghiêm cấm nhân viên kinh doanh tự ý chỉnh sửa đơn giá gốc trước chiết khấu.
- Báo giá tiêu chuẩn có hiệu lực mặc định trong vòng **15 ngày lịch** kể từ ngày phát hành, trừ trường hợp có thỏa thuận khác được cấp có thẩm quyền phê duyệt bằng văn bản trên CRM.

### 2.2. Khung chiết khấu chuẩn theo nhóm khách hàng và giá trị đơn hàng
Tỷ lệ chiết khấu thương mại tiêu chuẩn được tính trên tổng giá trị đơn hàng trước thuế GTGT (VAT) theo ma trận dưới đây:

| Phân khúc khách hàng | Điều kiện doanh số cam kết / Quy mô đơn hàng | Tỷ lệ chiết khấu chuẩn tối đa | Điều kiện thanh toán đi kèm |
| :--- | :--- | :--- | :--- |
| **Khách hàng lẻ / Mua lần đầu (New B2B)** | Đơn hàng dưới **100.000.000 VNĐ** | Tối đa **5%** | Thanh toán **100%** trước khi giao hàng hoặc kích hoạt dịch vụ. |
| **Khách hàng doanh nghiệp vừa (SMB)** | Đơn hàng từ **100.000.000 VNĐ** đến dưới **500.000.000 VNĐ** | Tối đa **10%** | Tạm ứng tối thiểu **50%** khi ký hợp đồng; thanh toán phần còn lại trong vòng **15 ngày** sau nghiệm thu. |
| **Khách hàng doanh nghiệp lớn (Enterprise)** | Đơn hàng từ **500.000.000 VNĐ** trở lên | Tối đa **15%** | Tạm ứng tối thiểu **30%** khi ký hợp đồng; thanh toán phần còn lại trong vòng **30 ngày** sau nghiệm thu. |
| **Đại lý phân phối ủy quyền (Authorized Partner)** | Ký hợp đồng đại lý năm và đạt cam kết doanh số tối thiểu **02 tỷ VNĐ/năm** | Từ **18%** đến **25%** (theo hạng đối tác) | Áp dụng theo hạn mức công nợ được phê duyệt riêng tại Mục 3. |

### 2.3. Thẩm quyền phê duyệt chiết khấu vượt khung (Non-Standard Discount)
Mọi đề xuất giảm giá vượt quá trần chiết khấu chuẩn tại Mục 2.2 hoặc nới lỏng điều kiện thanh toán bắt buộc phải gửi luồng phê duyệt ngoại lệ (`Deal Desk Approval`) trên CRM trước khi gửi hợp đồng cho khách hàng:
- **Vượt khung từ trên 0% đến 03%:** Cần phê duyệt của **Trưởng phòng Kinh doanh (Sales Manager)**.
- **Vượt khung từ trên 03% đến 07%:** Cần phê duyệt đồng thời của **Giám đốc Kinh doanh (Sales Director)** và **Trưởng phòng Tài chính - Kế toán**.
- **Vượt khung trên 07% hoặc bán dưới giá vốn tiêu chuẩn:** Cần phê duyệt của **Giám đốc Điều hành (CEO)** và **Giám đốc Tài chính (CFO)**.

---

## 3. Quy định hạn mức tín dụng (Credit Limit) và kiểm soát nợ quá hạn
### 3.1. Điều kiện cấp hạn mức công nợ bán chịu
- Khách hàng giao dịch lần đầu bắt buộc thanh toán trước **100%**; chỉ xem xét cấp hạn mức công nợ sau khi hoàn tất tối thiểu **02 giao dịch** thanh toán đúng hạn liên tiếp trong vòng 06 tháng.
- Hồ sơ thẩm định hạn mức công nợ gồm: Giấy chứng nhận đăng ký doanh nghiệp, báo cáo tài chính kỳ gần nhất (đối với hạn mức trên 500.000.000 VNĐ) và đề xuất của bộ phận Kinh doanh được phòng Tài chính - Kế toán thẩm định rủi ro tín dụng.

### 3.2. Quy tắc khóa đơn hàng tự động khi vượt hạn mức hoặc quá hạn thanh toán
- **Vượt hạn mức tín dụng (Credit Limit Exceeded):** Hệ thống ERP tự động chặn xuất kho/kích hoạt đơn hàng mới nếu tổng dư nợ hiện tại cộng giá trị đơn hàng mới vượt quá hạn mức tín dụng đã cấp, trừ khi khách hàng thanh toán bổ sung phần chênh lệch trước khi giao hàng.
- **Quá hạn thanh toán (Overdue Block):**
  - Nếu khách hàng có bất kỳ khoản nợ nào quá hạn từ **01 đến 15 ngày**: Tạm ngưng áp dụng chiết khấu ưu đãi cho đơn hàng mới và yêu cầu thanh toán **100% trả trước** đối với đơn phát sinh.
  - Nếu khách hàng có khoản nợ quá hạn **trên 15 ngày**: Hệ thống tự động khóa (`Credit Hold`) toàn bộ đơn hàng mới và tạm ngưng các dịch vụ bổ sung chưa thanh toán cho đến khi khách hàng tất toán nợ quá hạn.

---

## 4. Quy trình xử lý đơn hàng, giao nhận và đổi/trả thương mại
### 4.1. Luồng xác nhận và thực hiện đơn hàng (Order-to-Fulfillment)
1. **Khởi tạo cơ hội & Báo giá (CRM):** Nhân viên kinh doanh tạo báo giá đúng bảng giá và khung chiết khấu chuẩn (hoặc hoàn tất duyệt `Deal Desk` nếu vượt khung).
2. **Ký kết hợp đồng / Đơn đặt hàng (PO):** Thu thập hợp đồng/PO có chữ ký và dấu hợp lệ của người đại diện theo pháp luật (hoặc người được ủy quyền hợp pháp) của khách hàng.
3. **Kiểm tra công nợ & Xác nhận tạm ứng:** Bộ phận Sales Admin phối hợp Kế toán công nợ đối soát khoản tiền tạm ứng theo điều khoản thanh toán trước khi đẩy lệnh sang bộ phận Kho vận / Triển khai.
4. **Giao hàng & Biên bản nghiệm thu:** Hoàn tất giao hàng/bàn giao dịch vụ và thu hồi Biên bản giao nhận / Nghiệm thu có xác nhận của hai bên trong vòng **03 ngày làm việc** để làm căn cứ xuất hóa đơn GTGT.

### 4.2. Quy định hủy đơn hàng và đổi/trả hàng hóa
- **Hủy đơn hàng trước khi xuất kho / kích hoạt:** Khách hàng được hủy đơn không phạt nếu thông báo bằng văn bản trước thời điểm lệnh xuất kho hoặc khởi tạo dịch vụ được xác nhận; đối với hàng hóa đặt sản xuất riêng (`Custom Order`), khách hàng không được hủy ngang sau khi đã xác nhận đặt hàng và mất toàn bộ tiền cọc nếu đơn phương hủy.
- **Đổi / Trả hàng hóa sau giao nhận:** Chỉ chấp nhận đổi mới hoặc hoàn trả trong vòng **07 ngày làm việc** kể từ ngày ký biên bản giao nhận nếu sản phẩm gặp lỗi kỹ thuật từ nhà sản xuất, giao sai quy cách/chủng loại so với PO hoặc hư hỏng trong quá trình vận chuyển do bên bán chịu trách nhiệm. Không chấp nhận trả hàng vì lý do chủ quan từ phía khách hàng khi hàng hóa còn nguyên vẹn và đúng cam kết hợp đồng.

---

## 5. Phân định ranh giới với các tài liệu Master khác (Tham chiếu)
Để duy trì nguyên tắc không trùng lặp dữ liệu (Anti-Overlap) trong kho tri thức nội bộ, các nội dung liên quan dưới đây được quy định độc lập tại các tài liệu master khác:
- **Công thức tính hoa hồng bán hàng (Sales Commission), thưởng đạt chỉ tiêu doanh số và cơ chế clawback khi khách hàng hủy hợp đồng:** Xem tài liệu `fin_sales_commission_master` (Phòng Tài chính - Kế toán / C&B).
- **Quy định thiết lập chỉ tiêu doanh số cá nhân (`IND_KPI`), ngưỡng sàn/trần và xếp loại đánh giá nhân viên kinh doanh:** Xem tài liệu `hr_kpi_evaluation_master` (Phòng HR).
- **Quy định bảo mật dữ liệu khách hàng (PII), phân quyền truy cập hệ thống CRM và cấm chia sẻ danh sách khách hàng ra bên ngoài:** Xem tài liệu `it_data_privacy_master` (Phòng IT).