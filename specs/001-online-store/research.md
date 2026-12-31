# Quyết định thiết kế

Các lựa chọn dưới đây là đề xuất cho một cửa hàng, chưa có số liệu tải thực tế.

| Vấn đề | Lựa chọn và lý do | Phương án đã cân nhắc |
|---|---|---|
| Giao diện và quản trị | Django 5.2 LTS, biểu mẫu và HTML phía máy chủ dùng chung xác thực, kiểm tra dữ liệu và thông báo lỗi tiếng Việt. Tùy chỉnh trang đơn để giới hạn thao tác. | Tách ứng dụng giao diện và API làm tăng số thành phần cần triển khai khi chỉ có một kênh web. |
| Nhất quán kho | PostgreSQL 17, giao dịch ngắn và khóa hàng theo thứ tự ID giúp tuần tự hóa các lần mua cùng sản phẩm. | SQLite không hỗ trợ khóa hàng bằng SELECT FOR UPDATE. Kiểm thử tranh mua phải dùng PostgreSQL. |
| Gửi lại sau lỗi mạng | Lưu lần xác nhận trước khi gửi, khóa bản ghi đó và liên kết tối đa một đơn. Có thể khôi phục kết quả sau khi máy chủ khởi động lại. | Chỉ khóa nút gửi vẫn cho phép gửi lặp qua tải lại trang. |
| Tra cứu | Dùng bộ ký của Django trên UUID ngẫu nhiên riêng của đơn, khóa ký riêng và mục đích ký riêng. Có thể tạo lại liên kết khi khách gửi lại. | Mã đơn tuần tự dễ đoán. Yêu cầu đăng nhập gây thêm bước cho khách vãng lai. |
| Tìm kiếm | Lọc theo danh mục và tên bằng icontains, kiểm thử với chữ hoa tiếng Việt trên cơ sở dữ liệu UTF-8 có locale hỗ trợ Unicode. | Chưa cần dịch vụ tìm kiếm riêng khi chưa có yêu cầu xếp hạng hoặc tìm gần đúng. |

Tài liệu tham chiếu cho triển khai gồm [giao dịch Django](https://docs.djangoproject.com/en/5.2/topics/db/transactions/), [khóa hàng](https://docs.djangoproject.com/en/5.2/ref/models/querysets/#select-for-update) và [ký dữ liệu](https://docs.djangoproject.com/en/5.2/topics/signing/).
