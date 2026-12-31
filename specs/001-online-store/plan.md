# Kế hoạch triển khai website bán hàng online

**001-online-store** · Nhánh hiện tại `master` · [Đặc tả](spec.md) · Trạng thái đề xuất

## Mục tiêu

Hoàn thành một vòng bán hàng từ lúc cửa hàng đăng sản phẩm đến khi khách nhận hàng và tra cứu được kết quả. Bản đầu phục vụ một cửa hàng Việt Nam, khách mua không cần tài khoản, thanh toán COD bằng VND, phí giao cố định. Ưu tiên tính đúng của số tiền và tồn kho trong cả trường hợp mất kết nối.

## Bối cảnh kỹ thuật

Đề xuất Python 3.12, Django 5.2 LTS, PostgreSQL 17 và giao diện HTML đáp ứng kích thước màn hình. Dùng Django Templates, CSS và JavaScript cho tương tác giỏ hàng. Máy chủ kiểm tra lại toàn bộ giao dịch. Triển khai một ứng dụng Linux sau HTTPS, lưu ảnh trên ổ bền vững riêng. Kiểm thử bằng pytest-django và Playwright trên điện thoại mô phỏng và máy tính, bổ sung thử nghiệm người dùng thật.

Chưa có số liệu lưu lượng để định cỡ hạ tầng. Đo thời gian phản hồi và thời gian chờ khóa khi thử tải trước khi chọn cấu hình vận hành. Chưa tích hợp thanh toán trực tuyến, hãng vận chuyển, khuyến mãi hoặc tài khoản khách.

## Kiểm tra quy ước dự án

Kho chưa có constitution riêng hoặc mã ứng dụng. Trước và sau thiết kế, đối chiếu phạm vi với [đặc tả](spec.md) và [checklist](checklists/requirements.md). Bảng dưới bao phủ FR-01 đến FR-08. Bốn tiêu chí SC cần đo trên bản chạy được.

## Các mốc và điều kiện hoàn thành

| Mốc | Phụ thuộc | Phần việc | Điều kiện chuyển bước |
|---|---|---|---|
| M0 · Nền tảng | Không | Tạo dự án, cấu hình môi trường, migration, dữ liệu mẫu, nhóm quản trị, kiểm thử tự động trên PostgreSQL | Có thể dựng lại từ cơ sở dữ liệu trống và chạy thử đăng nhập, đăng xuất |
| M1 · Danh mục và quản trị sản phẩm P1 | M0 | FR-01, FR-06, FR-07. Danh sách, tìm kiếm, chi tiết, tạo và sửa sản phẩm, ẩn và đăng lại | Hàng ẩn biến mất khỏi trang bán, hàng hết vẫn xem được, SKU trùng bị từ chối và khách không sửa được dữ liệu |
| M2 · Giỏ và đặt hàng P1 | M1 | FR-02, FR-03, FR-04. Giỏ theo phiên, báo giá, xác nhận COD, biên nhận và tạo liên kết riêng | Mua 2 món mẫu ra 265.000 đồng, tồn còn 1. Đạt SC-03, giá đổi phải xác nhận lại |
| M3 · Xử lý đơn P1 | M2 | FR-06, FR-08. Danh sách, bộ lọc, chi tiết, chuyển trạng thái và hủy | Không nhảy bước, không hoàn kho hai lần. Đơn giữ nguyên giá sau khi sửa sản phẩm. Đo SC-04 |
| M4 · Tra cứu P2 | M2 | FR-05. Hoàn thiện trang đích của liên kết trên biên nhận | Xem được trạng thái mới sau cập nhật tại M3, không lộ thông tin giao hàng. Đối chiếu SC-02 |
| M5 · Nghiệm thu và phát hành | M3, M4 | Chạy [hướng dẫn nghiệm thu](quickstart.md), đo SC-01 và tổng hợp cả bốn chỉ số | Chỉ mở bán khi các luồng chính và ngoại lệ đạt, sao lưu và khôi phục đã được thử |

M3 và M4 có thể phát triển đồng thời sau M2. M2 chỉ dùng để thử nội bộ cho đến khi liên kết tra cứu hoạt động.

## Cấu trúc dự kiến

- `config/` quản lý cấu hình, URL và môi trường chạy.
- `catalog/` quản lý danh mục, sản phẩm và ảnh. `cart/` quản lý giỏ theo phiên.
- `orders/` tập trung báo giá, tạo đơn, tra cứu và chuyển trạng thái. `staff/` dùng chung nghiệp vụ này để xử lý đơn.
- `templates/` và `static/` chứa giao diện. `tests/` chia thành kiểm thử nghiệp vụ, tích hợp và trình duyệt.

Xem [cơ sở lựa chọn](research.md), [mô hình dữ liệu](data-model.md) và [hợp đồng HTTP](contracts/http.md). Không cần dịch vụ độc lập cho từng mô-đun ở quy mô đề xuất.

## Phát hành và khôi phục

1. Cửa hàng cung cấp danh mục, ảnh, tồn đầu kỳ, phí giao và người được cấp quyền. Dùng dữ liệu giả trên môi trường thử nghiệm.
2. Tách bí mật theo môi trường, tắt debug, bật HTTPS và cookie Secure, HttpOnly cho phiên. Kiểm tra loại và kích thước ảnh, giới hạn tần suất đăng nhập và tra cứu. Kiểm tra nhật ký không ghi liên kết riêng.
3. Sao lưu PostgreSQL và ảnh, thử phục hồi trên môi trường cách ly. Chạy migration tương thích phiên bản trước, triển khai ứng dụng, thử một đơn kiểm soát rồi hủy để đối soát kho.
4. Theo dõi lỗi tạo đơn, lỗi máy chủ và chờ khóa. Nếu phát hiện trừ kho sai hoặc tạo đơn trùng, tạm ngừng nhận đơn, giữ dữ liệu mới, quay lại phiên bản tương thích và đối soát từng đơn trước khi mở lại. Chỉ phục hồi bản sao sau khi xác định cách giữ các đơn phát sinh sau thời điểm sao lưu.
