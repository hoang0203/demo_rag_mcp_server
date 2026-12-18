1.Mở x64 Native Tools Command Prompt cho VS 2026:Chạy quyền Administrator để ghi vào D:\postgresql.Mở Visual Studio Installer, kiểm tra Visual Studio Community 2026 đã cài workload Desktop development with C++ (nếu chưa thì bấm Modify để cài thêm). Sau đó mở Start Menu, chuột phải vào x64 Native Tools Command Prompt (bản VS 2026) và chọn Run as administrator.
Verification: Gõ nmake /? và nhấn Enter; cửa sổ hiển thị thông tin cú pháp Microsoft Program Maintenance Utility thay vì lỗi không nhận diện lệnh.2.Thiết lập PGROOT và build pgvector:Trỏ đúng thư mục D:\postgresql và biên dịch.Chạy các lệnh sau trong cửa sổ terminal Admin đó:
set "PGROOT=D:\postgresql"
cd %TEMP%
git clone https://github.com/pgvector/pgvector.git
cd pgvector
nmake /F Makefile.win
nmake /F Makefile.win install

3.Xác nhận file extension trên ổ D: và khởi động lại PostgreSQL:Kiểm tra file đã nằm đúng chỗ trên ổ D:.Kiểm tra thấy file vector.dll xuất hiện trong D:\postgresql\lib và vector.control xuất hiện trong D:\postgresql\share\extension. Sau đó khởi động lại service PostgreSQL (Restart-Service postgresql* trong PowerShell Admin hoặc qua services.msc).
Verification: Service PostgreSQL ch