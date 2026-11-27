# GiaoGọn — Quản lý giao hàng bằng Flask và SQLite

GiaoGọn chạy như một ứng dụng web Flask hoàn chỉnh. SQLite lưu tài khoản, vai trò, đơn hàng, chuyến giao, trạng thái, COD và lịch sử trên máy đang chạy ứng dụng. Không cần SQL Server hay máy chủ cơ sở dữ liệu riêng.

## Chạy trên Windows

### Cách nhanh

1. Cài Python 3.10 trở lên.
2. Mở thư mục dự án trong Visual Studio Code.
3. Chạy `start.bat` trong File Explorer, hoặc trong VS Code chọn **Run and Debug** → **GiaoGọn: Chạy web đầy đủ (Flask + SQLite)** → bấm nút chạy.
4. Mở <http://127.0.0.1:5006/>. Giữ cửa sổ chạy Flask mở trong lúc sử dụng.

Lần chạy đầu, ứng dụng tự tạo môi trường Python và cài thư viện nếu chưa có. Có thể mất vài phút và cần kết nối Internet để tải thư viện. Các lần sau sẽ khởi động nhanh hơn.

### Cài thủ công

Mở Terminal tại thư mục dự án rồi chạy:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```

Sau đó mở <http://127.0.0.1:5006/>.

## Tài khoản và vai trò

- Tài khoản đầu tiên đăng ký qua trang đăng nhập sẽ trở thành **Admin**.
- Các tài khoản tự đăng ký tiếp theo có vai trò **Khách hàng**; họ tạo đơn và theo dõi đơn do mình tạo.
- Admin tạo tài khoản **Nhân viên giao hàng**, phân công đơn và quản lý hoạt động.
- Nhân viên chỉ xem các đơn/chuyến được giao, cập nhật quá trình giao và xử lý COD theo quyền.
- Mật khẩu tạm cấp cho tài khoản do Admin tạo cần được đổi khi đăng nhập lần đầu.

Nếu cơ sở dữ liệu đã có tài khoản thì trang thiết lập Admin ban đầu sẽ không xuất hiện lại.

## Chức năng

- Đăng ký, đăng nhập, đổi mật khẩu, hồ sơ cá nhân và phân quyền Admin / Nhân viên / Khách hàng.
- Tạo, tìm kiếm, lọc, nhập CSV, xuất CSV, phân công và theo dõi đơn giao.
- Quản lý thông tin kiện hàng, phí giao, COD, đối soát, bằng chứng giao hàng, ghi chú và nhật ký trạng thái.
- Khách hàng tạo đơn từ kho chung và xem tiến trình các đơn của họ.
- Nhân viên xem chuyến được giao, cập nhật nhận hàng, giao thành công/thất bại và chuyển hoàn.
- Quản trị viên xem tổng quan, báo cáo, quản lý người dùng, lập chuyến, phân công đơn hàng loạt và xem lịch sử.
- Tính thứ tự giao bằng Nearest Neighbor đối chứng, Genetic Algorithm (GA) và Particle Swarm Optimization dạng random keys; hiển thị tuyến trên bản đồ và lưu chuyến.
- Thí nghiệm Random Forest HPO chạy thật trên dữ liệu mô phỏng hoặc CSV: baseline, Grid Search, Random Search và Bayesian TPE; theo dõi tiến trình, so sánh AUC/AP, thời gian, độ trễ, hội tụ, cấu hình/seed, độ nhạy tham số và tải kết quả CSV.

## Thí nghiệm RF

Đăng nhập bằng Admin rồi mở tab **Thí nghiệm RF**. Chọn dữ liệu mô phỏng hoặc CSV, điền cột nhãn nhị phân 0/1 và ngân sách, rồi bấm **Chạy so sánh**. Ứng dụng tách Train/Test, dùng 5-fold CV để chọn siêu tham số trên tập Train/Validation, sau đó báo cáo trên Test. Dữ liệu CSV cần có 20–20.000 dòng, 1–100 cột đặc trưng và tối thiểu 10 mẫu cho mỗi nhãn. Phần này cần Flask; trang HTML tĩnh không thể chạy thuật toán Python.

Thí nghiệm RF là bài toán phân loại giao dịch bất thường, độc lập với tối ưu lộ trình giao hàng. Kết quả mô phỏng chỉ dùng minh họa.

## Thuật toán và giới hạn

GA, PSO và Nearest Neighbor sắp xếp thứ tự ghé dựa trên ma trận khoảng cách. Khi dùng tọa độ, khoảng cách Haversine là đường chim bay, không phải quãng đường đường phố hoặc dữ liệu giao thông trực tiếp. Kết quả là nghiệm tìm được trong lần chạy, không chứng minh tối ưu toàn cục.

## Dữ liệu SQLite và sao lưu

Tệp dữ liệu chính: `instance/giaogon.db`. Ứng dụng tự tạo thư mục, tệp cơ sở dữ liệu và các bảng khi khởi động. Muốn sao lưu, dừng ứng dụng rồi sao chép tệp này sang nơi an toàn. Không xóa thư mục `instance` nếu cần giữ tài khoản và đơn hàng.

Dữ liệu từ SQL Server cũ không được tự chuyển sang SQLite. Bản cài này bắt đầu với dữ liệu SQLite riêng; cần xuất/nhập dữ liệu nếu muốn chuyển tài khoản hoặc đơn hàng cũ.

## Ghi chú

- Không mở `index.html` bằng nút **Go Live** để dùng ứng dụng. Tệp này chỉ hướng dẫn khởi động Flask; web đầy đủ được Flask phục vụ từ `templates/` và `static/`.
- Chạy `run_preview.py` chỉ tạo tài khoản và dữ liệu xem thử tạm thời; dữ liệu bị xóa khi dừng. Dùng cấu hình chạy chính để lưu dữ liệu trong `instance/giaogon.db`.
- Khi triển khai lên máy chủ, cần ổ lưu trữ bền vững gắn vào thư mục `instance`; nếu không, dữ liệu SQLite có thể mất sau khi dịch vụ khởi động lại.

