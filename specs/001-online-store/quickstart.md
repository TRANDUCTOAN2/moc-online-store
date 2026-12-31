# Hướng dẫn chạy thử và nghiệm thu

Quy trình chạy bản thử tại máy phát triển. Không dùng dữ liệu thật.

## Chuẩn bị

Tại thư mục gốc dự án, dùng Python 3.12 và PostgreSQL 17 riêng cho thử nghiệm. Cấu hình DATABASE_URL, SECRET_KEY, TRACKING_SIGNING_KEY và SHIPPING_FEE_VND=25000. Có thể chạy docker compose up -d trước khi dùng cấu hình PostgreSQL mặc định. Đặt biến môi trường bằng cách export trong shell.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py setup_staff
pytest
python manage.py runserver
```

Mở http://127.0.0.1:8000/ và dùng một phiên riêng cho /staff/login/. Dữ liệu mẫu gồm Áo xanh giá 120.000 đồng tồn 3, một món hết hàng, một món ẩn và một món ở danh mục khác. Đặt lại dữ liệu thử giữa các ca độc lập.

## Kiểm tra chức năng

1. Tìm “ÁO” trong danh mục của Áo xanh. Thử lọc không có kết quả rồi xóa lọc. Kiểm tra hàng ẩn, hàng hết và lỗi SKU trùng. Thử sửa tồn từ biểu mẫu cũ sau một lần mua, phải bị từ chối.
2. Thêm áo, sửa số lượng thành 2, xác minh 240.000 + 25.000 = 265.000 đồng. Thử số âm, số lẻ, vượt tồn và xóa hết. Không cho đặt giỏ rỗng.
3. Thêm lại 2 áo, bỏ trống địa chỉ và nhập sai số điện thoại. Xác minh lỗi tại trường, tên vẫn còn. Sửa dữ liệu rồi đặt một lần. Đối chiếu biên nhận, giỏ trống và tồn 1.
4. Ở lần thử mới, sửa giá trước khi khách xác nhận. Phải hiện giá mới và chờ đồng ý. Thử ẩn một trong hai món trước khi gửi, không tạo đơn hoặc trừ kho bất kỳ món nào.
5. Lọc đơn, thử bỏ qua bước xác nhận rồi đi đúng từng bước đến đã giao. Thử hủy từ cả hai trạng thái cho phép trên hai đơn khác, gửi hủy lặp và kiểm tra kho. Không được hủy khi đang giao hoặc đã giao.
6. Đổi giá và ẩn sản phẩm, kiểm tra đơn cũ. Mở liên kết riêng sau mỗi lần đổi trạng thái, kiểm tra không có tên, điện thoại hoặc địa chỉ trong HTML. Thử mã đơn đơn lẻ, liên kết sai, biên nhận khác phiên và truy cập quản trị sau đăng xuất.

## Biên bản đo

| Mã | Cách đo | Ngưỡng đạt |
|---|---|---|
| SC-01 | Bấm giờ từ trang chủ đến biên nhận cho 10 khách mới, 5 trên điện thoại và 5 trên máy tính | Ít nhất 9 người hoàn thành trong 180 giây không cần hỗ trợ |
| SC-02 | Tính độc lập tổng của 20 giỏ khác nhau, so với xác nhận, tra cứu và quản trị | 20/20 khớp từng đồng |
| SC-03 | Dùng các kết nối PostgreSQL độc lập, đồng bộ thời điểm gửi của hai phiên mua món cuối trong 10 lượt. Thử thêm 10 lượt gửi cùng mã xác nhận, gồm cả mất phản hồi sau khi ghi đơn | Mỗi lượt chỉ một đơn và một lần trừ kho, tồn không âm. Gửi lại nhận cùng mã đơn |
| SC-04 | Bấm giờ tìm và cập nhật từng đơn trong 10 đơn mẫu từ trang danh sách | Ít nhất 9 đơn đúng trong tối đa 60 giây mỗi đơn |

Ghi phiên bản, thiết bị, dữ liệu đầu vào, kết quả thực tế và lỗi theo từng lượt. Chưa có số liệu nghiệm thu.
