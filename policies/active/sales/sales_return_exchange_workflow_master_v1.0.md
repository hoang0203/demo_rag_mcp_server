---
doc_id: sales_return_exchange_workflow_master
department: sales
title: Quy trình vận hành đổi trả, thu hồi, kiểm định và xử lý đơn hàng hoàn (Master)
version: 1.0
effective_date: 2026-01-01
---

# Quy trình vận hành đổi trả, thu hồi, kiểm định và xử lý đơn hàng hoàn

## 1. Mục đích, phạm vi và nguyên tắc không chồng lấn
### 1.1. Mục đích và tính duy nhất (Single Source of Truth)
Tài liệu này là nguồn quy định gốc duy nhất của công ty về quy trình khởi tạo mã ủy quyền trả hàng (RMA — Return Merchandise Authorization), điều phối thu hồi hàng hóa từ khách hàng, tiêu chuẩn kiểm định kỹ thuật hàng hoàn (QC Inspection), phân loại nhập kho hoàn, thời hạn xuất hàng đổi mới hoặc hoàn tất chứng từ điều chỉnh tài chính và trách nhiệm chịu chi phí vận chuyển hai chiều. Mọi tài liệu hướng dẫn nội bộ khác chỉ được dẫn chiếu tới mã tài liệu `sales_return_exchange_workflow_master` và không được tự ý định nghĩa lại quy trình RMA hay thời hạn kiểm định tại đây.

### 1.2. Đối tượng và phạm vi áp dụng
- **Đội ngũ chủ trì và thực thi:** Bộ phận Vận hành Kinh doanh (Sales Operations / Sales Admin) làm đầu mối điều phối chính, phối hợp cùng Đội ngũ Kinh doanh (Sales), Bộ phận Kho vận (Warehouse & Logistics), Bộ phận Kiểm soát chất lượng (QC/Technical Inspection), Kế toán công nợ và Chăm sóc khách hàng (CS).
- **Phạm vi hàng hóa áp dụng:** Toàn bộ hàng hóa vật lý đã xuất kho giao cho khách hàng B2B, đại lý phân phối hoặc khách hàng dự án phát sinh yêu cầu đổi mới (Exchange) hoặc trả hàng hoàn tiền/cấn trừ công nợ (Return).
- **Phạm vi loại trừ (Không định nghĩa lại tại tài liệu này):** Các điều kiện thương mại được phép đổi/trả, thời hạn hiệu lực yêu cầu đổi trả (07 ngày làm việc) và quy tắc cấm hủy hàng đặt sản xuất riêng (`Custom Order`) được quy định độc lập tại `sales_commercial_policy_master`.

---

## 2. Phân loại mã lý do đổi trả (RMA Reason Codes) và chi phí vận chuyển
Mọi yêu cầu đổi trả hợp lệ sau khi đối chiếu điều kiện thương mại tại `sales_commercial_policy_master` bắt buộc được gán một trong **04 mã lý do vận hành** dưới đây để xác định luồng xử lý và bên chịu chi phí vận chuyển thu hồi:

| Mã lý do RMA | Mô tả tình huống thực tế | Hình thức xử lý áp dụng | Bên chịu chi phí vận chuyển hai chiều |
| :--- | :--- | :--- | :--- |
| **`RMA-DEF` (Lỗi kỹ thuật / Nhà sản xuất)** | Sản phẩm phát sinh lỗi phần cứng, sai thông số kỹ thuật hoặc không vận hành đúng cam kết ngay khi mở hộp/lắp đặt. | Đổi mới 1-1 cùng model (hoặc trả hàng hoàn tiền nếu hết hàng thay thế). | **Công ty chịu 100%** chi phí thu hồi và giao bù. |
| **`RMA-WRO` (Giao sai quy cách / Thiếu-thừa)** | Kho giao nhầm mã hàng, sai số lượng, sai phiên bản hoặc thiếu phụ kiện đi kèm so với Đơn đặt hàng (PO) và Phiếu xuất kho. | Thu hồi hàng giao sai và xuất bổ sung đúng mã hàng theo PO. | **Công ty chịu 100%** chi phí thu hồi và giao bù. |
| **`RMA-DMG` (Hư hỏng trong quá trình vận chuyển)** | Bao bì móp méo, vỡ hỏng vật lý được ghi nhận trên Biên bản giao nhận có xác nhận của đơn vị vận chuyển tại thời điểm bàn giao. | Đổi mới 1-1 ngay sau khi lập biên bản xác nhận hiện trường. | **Công ty chịu 100%** (và đối soát bồi hoàn với đơn vị vận chuyển). |
| **`RMA-EXC` (Ngoại lệ thương mại được duyệt đặc biệt)** | Trường hợp đổi sang dòng sản phẩm khác theo phê duyệt ngoại lệ của cấp quản lý kinh doanh ngoài tiêu chuẩn thông thường. | Đổi sang sản phẩm có giá trị tương đương hoặc cao hơn (bù chênh lệch). | **Khách hàng chịu 100%** phí vận chuyển hai chiều và phí kiểm định/đóng gói lại (nếu có). |

---

## 3. Quy trình 06 bước vận hành đổi trả và xử lý hàng hoàn
### Bước 1: Kiểm tra điều kiện thương mại và cấp mã RMA (RMA Issuance)
- Khi nhận được phiếu yêu cầu đổi/trả từ CS (`CS-xxxx`) hoặc nhân viên kinh doanh, bộ phận Sales Admin kiểm tra đối chiếu mã đơn hàng, ngày ký Biên bản giao nhận và tiêu chuẩn thương mại theo `sales_commercial_policy_master`.
- Nếu hồ sơ hợp lệ (kèm hình ảnh/video tình trạng hàng hóa và số Serial/IMEI nếu có), hệ thống ERP tạo mã ủy quyền trả hàng **`RMA-xxxx`** có hiệu lực trong vòng **05 ngày làm việc** và gửi phiếu hướng dẫn đóng gói cho khách hàng.
- Kho vận **từ chối tiếp nhận** mọi kiện hàng gửi hoàn về cổng kho mà không dán mã `RMA-xxxx` hợp lệ bên ngoài kiện hàng.

### Bước 2: Điều phối thu hồi hàng hóa (Reverse Pickup)
- Đối với các mã **`RMA-DEF`**, **`RMA-WRO`** và **`RMA-DMG`**: Sales Admin gửi lệnh điều phối sang bộ phận Giao nhận/Logistics đặt đơn vị vận chuyển chỉ định đến thu hồi tận nơi tại địa chỉ của khách hàng trong vòng **02 ngày làm việc** (nội thành) hoặc **04 ngày làm việc** (liên tỉnh) kể từ khi phát hành mã RMA.
- Khách hàng có trách nhiệm đóng gói lại đầy đủ sản phẩm chính, phụ kiện đi kèm, quà tặng khuyến mãi (nếu trả toàn bộ đơn) và chứng từ giao nhận ban đầu trước khi bàn giao cho nhân viên vận chuyển.

### Bước 3: Tiếp nhận tại cổng kho và đối soát ngoại quan (Dock Receiving)
- Ngay khi hàng hoàn về tới kho, thủ kho đối chiếu mã `RMA-xxxx`, số lượng kiện hàng, tình trạng niêm phong và ký biên bản nhận hàng hoàn trên hệ thống ERP trong vòng **04 giờ làm việc**.
- Hàng hóa sau tiếp nhận được đưa vào **Khu vực cách ly chờ kiểm định (`Quarantine Zone`)**, tuyệt đối không trộn lẫn vào tồn kho hàng bán mới (`Available Stock`).

### Bước 4: Kiểm định kỹ thuật và xác nhận tình trạng hàng (QC Inspection)
- Trong vòng **02 ngày làm việc** kể từ khi hàng về kho, bộ phận QC phối hợp Kỹ thuật kiểm tra chức năng, số Serial/IMEI, tem niêm phong bảo hành và mức độ nguyên vẹn của sản phẩm.
- Kết quả QC được phân loại thành **03 trạng thái kho** trên ERP:
  1. **`GRADE-A` (Đạt chuẩn tái nhập kho bán mới):** Hàng giao nhầm còn nguyên tem, nguyên hộp, chưa qua sử dụng $\rightarrow$ Chuyển vào kho hàng tiêu chuẩn (`Main Stock`).
  2. **`GRADE-B` (Cần tân trang / Bảo hành hãng):** Hàng lỗi kỹ thuật hoặc hỏng bao bì có thể sửa chữa/đổi trả nhà cung cấp $\rightarrow$ Chuyển vào kho xử lý bảo hành/tân trang (`RMA/Repair Warehouse`).
  3. **`GRADE-C` (Hư hỏng không đạt điều kiện hoàn trả):** Phát hiện dấu hiệu rơi vỡ, vào nước, cháy nổ do lỗi người dùng hoặc tráo đổi số Serial $\rightarrow$ Từ chối đổi trả, chụp ảnh lập biên bản QC và thông báo cho Sales Admin/CS phản hồi khách hàng.

### Bước 5: Xuất hàng đổi mới hoặc phát hành chứng từ điều chỉnh tài chính (Fulfillment / Credit Note)
- **Trường hợp Đổi hàng (`Exchange`):** Ngay sau khi QC xác nhận trạng thái `GRADE-A` hoặc `GRADE-B` hợp lệ (hoặc xuất ứng trước đối với khách hàng Enterprise mức `SEV-1` theo phê duyệt của Trưởng phòng Kinh doanh), Sales Admin phát hành lệnh xuất hàng thay thế trong vòng **01 ngày làm việc** và cập nhật số Serial mới lên hệ thống bảo hành.
- **Trường hợp Trả hàng hoàn tiền / Cấn trừ công nợ (`Return`):** Sales Admin đối soát biên bản nhập kho hàng hoàn và chuyển chứng từ sang Kế toán công nợ để xuất hóa đơn điều chỉnh giảm và phát hành **Phiếu ghi có (`Credit Note`)** hoặc hoàn tiền trong vòng **05 ngày làm việc** kể từ khi hoàn tất biên bản QC.

### Bước 6: Đóng hồ sơ RMA và lưu vết kiểm toán (RMA Closure)
- Hệ thống ERP tự động đóng mã `RMA-xxxx` sau khi xác nhận hoàn tất giao hàng bù (có Biên bản giao nhận mới) hoặc hoàn tất hạch toán `Credit Note`.
- Toàn bộ hình ảnh ngoại quan, biên bản QC, số Serial cũ/mới và chứng từ vận chuyển được lưu trữ gắn với đơn hàng gốc để phục vụ kiểm toán tồn kho định kỳ.

---

## 4. Cam kết thời gian xử lý toàn trình (End-to-End RMA SLA)
Tổng thời gian xử lý kể từ lúc hàng hoàn về đến cổng kho (`Dock Receiving`) cho đến khi xuất hàng đổi mới hoặc phát hành `Credit Note` không vượt quá:
- **Tối đa 03 ngày làm việc** đối với các trường hợp đổi hàng (`RMA-DEF`, `RMA-WRO`, `RMA-DMG`) có sẵn tồn kho thay thế.
- **Tối đa 07 ngày làm việc** đối với các trường hợp trả hàng hoàn tiền / cấn trừ công nợ hoặc hàng hóa cần giám định kỹ thuật chuyên sâu từ hãng sản xuất.

---

## 5. Phân định ranh giới với các tài liệu Master khác (Tham chiếu)
Để duy trì nguyên tắc không trùng lặp dữ liệu (Anti-Overlap) trong kho tri thức nội bộ, các nội dung liên quan dưới đây được quy định độc lập tại các tài liệu master khác:
- **Điều kiện thương mại được phép đổi/trả hàng, thời hạn 07 ngày gửi yêu cầu và quy định không hủy hàng đặt sản xuất riêng (`Custom Order`):** Xem tài liệu `sales_commercial_policy_master` (Phòng Kinh doanh).
- **Quy trình tiếp nhận phản hồi/khiếu nại ban đầu của khách hàng (`CS-xxxx`), phân loại mức độ nghiêm trọng (`SEV-1` đến `SEV-4`) và hạn mức đền bù thiện chí:** Xem tài liệu `cs_customer_care_workflow_master` (Phòng Chăm sóc khách hàng).
- **Quy định lưu trữ chứng từ kế toán, hóa đơn điều chỉnh giảm và thời hạn bảo quản hồ sơ giao dịch tài chính:** Xem tài liệu `it_data_privacy_master` (Phòng IT) và quy định lưu trữ kế toán hiện hành.