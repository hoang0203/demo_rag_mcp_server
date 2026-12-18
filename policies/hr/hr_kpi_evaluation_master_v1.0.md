---
doc_id: hr_kpi_evaluation_master
department: hr
title: Chính sách thiết lập mục tiêu, đánh giá hiệu suất và tính điểm KPI (Master)
version: 1.0
effective_date: 2026-01-01
---

# Chính sách thiết lập mục tiêu, đánh giá hiệu suất và tính điểm KPI

## 1. Mục đích, phạm vi và nguyên tắc không chồng lấn
### 1.1. Mục đích và tính duy nhất (Single Source of Truth)
Tài liệu này là nguồn quy định gốc duy nhất của công ty về chu kỳ đánh giá hiệu suất, cấu trúc trọng số KPI, phương pháp quy đổi tỷ lệ hoàn thành chỉ tiêu, điều kiện loại trừ hoặc điều chỉnh mục tiêu giữa kỳ và quy trình khiếu nại kết quả KPI. Mọi tài liệu hướng dẫn nội bộ khác chỉ được dẫn chiếu tới mã tài liệu `hr_kpi_evaluation_master` và không được tự ý định nghĩa lại công thức tính điểm hay thang xếp loại tại đây.

### 1.2. Đối tượng áp dụng và loại trừ
- **Nhóm áp dụng đánh giá KPI định kỳ:** Toàn bộ nhân sự làm việc theo Hợp đồng lao động (HĐLĐ) xác định thời hạn hoặc không xác định thời hạn tại tất cả các phòng ban, bao gồm cấp nhân viên, chuyên viên, trưởng nhóm và quản lý cấp trung.
- **Nhóm áp dụng đánh giá thử việc (không tính hệ số KPI thưởng quý/năm):** Nhân sự đang trong thời gian thử việc thực hiện đánh giá mục tiêu thử việc theo biểu mẫu riêng; chỉ chính thức bước vào chu kỳ tính KPI kể từ tháng dương lịch đầu tiên sau khi ký HĐLĐ chính thức.
- **Nhóm không thuộc phạm vi tính KPI theo tài liệu này:** Thực tập sinh, cộng tác viên thời vụ, nhân sự thuê ngoài theo hợp đồng dịch vụ/khoán việc và cấp Giám đốc điều hành (C-level) chịu sự điều chỉnh theo cơ chế khoán mục tiêu riêng của Hội đồng Thành viên / Hội đồng Quản trị.

---

## 2. Chu kỳ đánh giá và cơ cấu trọng số KPI
### 2.1. Chu kỳ thiết lập, theo dõi và nghiệm thu
Công ty áp dụng song song hai chu kỳ đánh giá KPI tùy thuộc vào đặc thù khối chức năng:
- **Chu kỳ Tháng (Monthly KPI):** Áp dụng cho khối Kinh doanh (Sales), Vận hành trực tiếp (Operations), Chăm sóc khách hàng (CS) và Kho vận. Thời hạn chốt bộ chỉ tiêu chậm nhất vào **ngày làm việc thứ 03** của tháng và nghiệm thu chậm nhất vào **ngày làm việc thứ 05** của tháng kế tiếp.
- **Chu kỳ Quý (Quarterly KPI):** Áp dụng cho khối Văn phòng, Công nghệ thông tin (IT/Data), Tài chính - Kế toán, Nhân sự (HR) và Marketing. Thời hạn chốt bộ chỉ tiêu chậm nhất vào **ngày làm việc thứ 05** của tháng đầu quý và nghiệm thu chậm nhất vào **ngày làm việc thứ 07** của tháng đầu quý kế tiếp.

### 2.2. Cấu trúc nhóm chỉ tiêu và quy tắc phân bổ trọng số
Mỗi bản giao KPI cá nhân trong một kỳ đánh giá phải bao gồm tối thiểu **03 chỉ tiêu** và tối đa **06 chỉ tiêu**, có tổng trọng số bắt buộc bằng **100%**, phân bổ theo 03 nhóm cấu thành dưới đây:

| Nhóm chỉ tiêu | Mã nhóm | Phạm vi trọng số cho phép | Ý nghĩa đo lường |
| :--- | :--- | :--- | :--- |
| Chỉ tiêu mục tiêu cấp phòng ban / tổ chức | `ORG_KPI` | Từ **20%** đến **40%** | Gắn kết kết quả cá nhân với mục tiêu chung của bộ phận hoặc công ty. |
| Chỉ tiêu chuyên môn cốt lõi cá nhân | `IND_KPI` | Từ **50%** đến **70%** | Đo lường sản lượng, chất lượng, tiến độ và hiệu quả công việc trực tiếp đảm nhiệm. |
| Chỉ tiêu tuân thủ quy trình, kỷ luật & văn hóa | `CMP_KPI` | Cố định **10%** | Đo lường mức độ tuân thủ SLA nội bộ, bảo mật dữ liệu, quy trình vận hành và kỷ luật lao động. |

- **Quy tắc trọng số tối thiểu:** Không một chỉ tiêu đơn lẻ nào trong nhóm `IND_KPI` được có trọng số nhỏ hơn **10%** (tránh chia nhỏ vụn vặt làm loãng trọng tâm) hoặc lớn hơn **40%** (tránh rủi ro phụ thuộc vào một đầu việc duy nhất).

---

## 3. Phương pháp tính điểm hoàn thành từng chỉ tiêu và điểm KPI tổng hợp
### 3.1. Công thức tính tỷ lệ hoàn thành cho từng chỉ tiêu ($R_i$)
Tùy theo tính chất chỉ tiêu, tỷ lệ hoàn thành thô ($R_{i,\text{raw}}$) của chỉ tiêu thứ $i$ được xác định theo một trong hai công thức sau:

1. **Chỉ tiêu thuận chiều (Càng cao càng tốt — ví dụ: doanh số, tỷ lệ giao hàng đúng hạn, độ phủ kiểm thử):**
   $$R_{i,\text{raw}} = \frac{\text{Giá trị thực đạt}}{\text{Giá trị mục tiêu (Target)}} \times 100\%$$

2. **Chỉ tiêu nghịch chiều (Càng thấp càng tốt — ví dụ: tỷ lệ lỗi hệ thống, thời gian xử lý sự cố trung bình, tỷ lệ hàng hoàn):**
   $$R_{i,\text{raw}} = \left(2 - \frac{\text{Giá trị thực tế phát sinh}}{\text{Ngưỡng mục tiêu tối đa (Target)}}\right) \times 100\%$$
   *(Trường hợp giá trị thực tế phát sinh vượt quá 2 lần ngưỡng mục tiêu tối đa, $R_{i,\text{raw}}$ được tính bằng $0\%$).*

### 3.2. Ngưỡng sàn (Floor) và ngưỡng trần (Cap) của từng chỉ tiêu
Để đảm bảo tính cân bằng giữa các chỉ tiêu trong cùng bảng KPI, tỷ lệ hoàn thành sau chuẩn hóa ($R_i$) của mỗi chỉ tiêu được áp dụng giới hạn biên như sau:
- **Ngưỡng sàn kích hoạt (Threshold / Floor = $60\%$):** Nếu $R_{i,\text{raw}} < 60\%$, chỉ tiêu đó được coi là không đạt ngưỡng tối thiểu và ghi nhận **$R_i = 0\%$**.
- **Vùng ghi nhận tuyến tính ($60\% \le R_{i,\text{raw}} \le 120\%$):** Ghi nhận đúng bằng tỷ lệ thực đạt ($R_i = R_{i,\text{raw}}$).
- **Ngưỡng trần tối đa (Cap = $120\%$):** Nếu $R_{i,\text{raw}} > 120\%$, tỷ lệ ghi nhận cho chỉ tiêu đó bị chặn trần ở mức tối đa **$R_i = 120\%$** (nhằm ngăn ngừa việc dồn toàn bộ nguồn lực vào một chỉ tiêu vượt mức để bù đắp cho việc bỏ bê các chỉ tiêu bắt buộc khác).

### 3.3. Công thức tính điểm KPI tổng hợp kỳ đánh giá ($S_{\text{KPI}}$)
Điểm KPI tổng hợp của nhân sự trong kỳ đánh giá bằng tổng tích của tỷ lệ hoàn thành sau chuẩn hóa ($R_i$) và trọng số ($W_i$) của từng chỉ tiêu:
$$S_{\text{KPI}} = \sum_{i=1}^{n} \left(R_i \times W_i\right)$$
Trong đó $\sum_{i=1}^{n} W_i = 100\%$, và điểm tổng hợp $S_{\text{KPI}}$ có giá trị nằm trong khoảng từ **$0\%$ đến tối đa $120\%$**.

---

## 4. Thang xếp loại hiệu suất và điều kiện hạ bậc kỷ luật
### 4.1. Bảng quy đổi điểm KPI sang mức xếp loại

| Điểm KPI tổng hợp ($S_{\text{KPI}}$) | Xếp loại | Ý nghĩa đánh giá hiệu suất |
| :--- | :--- | :--- |
| Từ **110%** đến **120%** | **S (Xuất sắc)** | Vượt xa kỳ vọng toàn diện, có đóng góp nổi bật cho mục tiêu phòng ban. |
| Từ **95%** đến dưới **110%** | **A (Tốt)** | Hoàn thành toàn diện và vượt một phần mục tiêu được giao. |
| Từ **80%** đến dưới **95%** | **B (Đạt yêu cầu)** | Đáp ứng đầy đủ tiêu chuẩn công việc ở mức ổn định. |
| Từ **65%** đến dưới **80%** | **C (Cần cải thiện)** | Chưa đáp ứng kỳ vọng, cần lập kế hoạch cải thiện hiệu suất (PIP). |
| Dưới **65%** | **D (Không đạt)** | Không hoàn thành nhiệm vụ cơ bản trong kỳ đánh giá. |

### 4.2. Quy tắc chặn trần xếp loại khi vi phạm tuân thủ hoặc chỉ tiêu trọng yếu
- **Vi phạm nhóm tuân thủ (`CMP_KPI`):** Nếu nhân sự có biên bản kỷ luật lao động bằng văn bản (khiển trách trở lên) hoặc vi phạm nghiêm trọng quy định bảo mật thông tin trong kỳ đánh giá, điểm nhóm `CMP_KPI` tự động về **$0\%$** và xếp loại tổng hợp của kỳ đó **không được vượt quá mức B**, bất kể tổng điểm toán học đạt từ 95% trở lên.
- **Liệt chỉ tiêu cốt lõi:** Nếu bất kỳ chỉ tiêu nào có trọng số $W_i \ge 30\%$ bị ghi nhận $R_i = 0\%$ (dưới ngưỡng sàn 60%), nhân sự đó không được xếp loại **S** hoặc **A** trong kỳ đánh giá tương ứng.

---

## 5. Điều chỉnh KPI giữa kỳ, các trường hợp miễn trừ và quy trình khiếu nại
### 5.1. Điều kiện được phép điều chỉnh chỉ tiêu giữa kỳ
Bộ KPI đã phê duyệt đầu kỳ không được tự ý thay đổi, ngoại trừ các trường hợp bất khả kháng sau và phải được đề xuất trước khi kết thúc **2/3 thời gian** của kỳ đánh giá:
1. Công ty thay đổi chiến lược kinh doanh, cơ cấu tổ chức hoặc tạm dừng dự án mà chỉ tiêu KPI đang gắn trực tiếp vào.
2. Nhân sự được điều chuyển vị trí công tác, kiêm nhiệm thêm phạm vi công việc mới hoặc thay đổi quản lý trực tiếp từ 50% thời gian của kỳ trở lên.
3. Yếu tố ngoại cảnh vĩ mô hoặc sự cố hệ thống từ phía nhà cung cấp bên thứ ba gây gián đoạn vận hành được Ban Giám đốc xác nhận bằng văn bản.

### 5.2. Tác động của thời gian nghỉ làm việc đến đánh giá KPI
- **Nghỉ phép năm và nghỉ việc riêng có hưởng lương:** Không làm giảm chỉ tiêu KPI đã giao trong kỳ (do nhân sự đã chủ động sắp xếp bàn giao công việc theo quy trình tại `hr_annual_leave_master`).
- **Nghỉ hưởng chế độ BHXH dài ngày hoặc nghỉ không lương kéo dài:** Nếu tổng số ngày nghỉ thai sản, nghỉ ốm dài ngày có xác nhận BHXH hoặc nghỉ không lương chiếm **trên 50% số ngày công chuẩn** của kỳ đánh giá, nhân sự được miễn đánh giá xếp loại KPI của kỳ đó (ghi nhận trạng thái `EXEMPT - Miễn đánh giá`). Nếu chiếm từ **25% đến 50%** số ngày công chuẩn, Trưởng bộ phận và HRBP điều chỉnh giảm tỷ lệ định lượng của nhóm `IND_KPI` tương ứng với thời gian làm việc thực tế.

### 5.3. Quy trình nghiệm thu và khiếu nại kết quả KPI
- **Bước 1 (Tự đánh giá & trích xuất dữ liệu):** Nhân sự hoàn tất tự đánh giá và đính kèm bằng chứng số liệu trên hệ thống HRIS trong vòng **02 ngày làm việc** đầu kỳ nghiệm thu.
- **Bước 2 (Quản lý trực tiếp thẩm định):** Quản lý trực tiếp rà soát dữ liệu, phản hồi và chốt điểm đề xuất trong vòng **02 ngày làm việc** tiếp theo.
- **Bước 3 (Khiếu nại và tái thẩm định):** Nếu không đồng thuận với điểm đánh giá, nhân sự có quyền gửi yêu cầu tái thẩm định kèm minh chứng đối soát trên HRIS trong vòng **03 ngày làm việc** kể từ lúc nhận kết quả. Hội đồng gồm Trưởng phòng ban, HRBP và đại diện bộ phận Kiểm soát dữ liệu/Tài chính (nếu liên quan số liệu kinh doanh) sẽ ra quyết định cuối cùng trong vòng **05 ngày làm việc**.

---

## 6. Phân định ranh giới với các tài liệu Master khác (Tham chiếu)
Để duy trì nguyên tắc không trùng lặp dữ liệu (Anti-Overlap) trong kho tri thức nội bộ, các nội dung liên quan dưới đây được quy định độc lập tại các tài liệu master khác:
- **Công thức quy đổi điểm xếp loại KPI (`S, A, B, C, D`) thành tỷ lệ thưởng hiệu suất tháng/quý/năm và điều kiện chi trả thưởng:** Xem tài liệu `fin_compensation_bonus_master` (Phòng Tài chính - Kế toán / C&B).
- **Quy trình thực hiện Kế hoạch cải thiện hiệu suất (PIP - Performance Improvement Plan) và xử lý chấm dứt HĐLĐ do không hoàn thành công việc (xếp loại C/D liên tiếp):** Xem tài liệu `hr_pip_disciplinary_master` (Phòng HR).
- **Quy định về số ngày phép năm, nghỉ việc riêng và điều kiện phê duyệt nghỉ phép:** Xem tài liệu `hr_annual_leave_master` (Phòng HR).