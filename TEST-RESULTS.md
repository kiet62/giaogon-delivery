# Kiểm tra dự án

Bộ kiểm thử hiện dùng cơ sở dữ liệu SQLite tạm theo từng lượt chạy và không ghi vào `instance/giaogon.db`.

Chạy bằng lệnh:

```powershell
.venv\Scripts\python.exe -m pytest -q
```

Lần ghi nhận gần nhất trước khi chuyển ứng dụng sang SQLite mặc định: 66 bài kiểm thử đạt. Kết quả đó thuộc phiên bản trước khi chuyển đổi; chưa chạy lại bộ kiểm thử sau thay đổi cơ sở dữ liệu, nên không xem đây là xác nhận cho phiên bản hiện tại.

