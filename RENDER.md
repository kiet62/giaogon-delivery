# GiaoGọn trên Render

Ứng dụng hiện dùng SQLite. Trên máy cục bộ, cơ sở dữ liệu được lưu tại `instance/giaogon.db`.

Render và các dịch vụ container thường dùng ổ đĩa tạm. Nếu triển khai mà không gắn ổ đĩa lưu trữ bền vững tại `/app/instance`, tài khoản và đơn hàng có thể mất khi ứng dụng khởi động lại hoặc deploy lại. Không dùng cấu hình này cho dữ liệu vận hành trước khi xác nhận ổ đĩa bền vững đã được bật và gắn đúng vị trí.

Cấu hình triển khai trong `render.yaml` chỉ khởi chạy web, không tạo cơ sở dữ liệu từ xa. Các thiết lập SQLite được khởi tạo tự động khi Flask chạy.

