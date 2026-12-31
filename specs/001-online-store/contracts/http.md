# Hợp đồng HTTP cho trang web

Các tuyến trả HTML tiếng Việt. POST dùng biểu mẫu có CSRF, ảnh dùng multipart. Thành công chuyển hướng 303 sang trang kết quả. Lỗi 422 hiển thị tại trường, giữ dữ liệu hợp lệ. Lỗi 409 yêu cầu xem lại dữ liệu đã thay đổi. Mọi số tiền hiển thị được tính phía máy chủ.

| Phương thức và đường dẫn | Đầu vào | Kết quả |
|---|---|---|
| GET / | q, category tùy chọn | Kết hợp cả hai bộ lọc, bỏ qua hoa thường, có nút xóa lọc khi rỗng. Chỉ hiện sản phẩm đã đăng. |
| GET /products/{sku}/ | SKU | Ảnh, tên, mô tả, giá, tình trạng hàng. Hết hàng khóa nút thêm, ẩn trả 404. |
| GET /cart/ | Phiên khách | Dòng hàng, tiền hàng, phí, tổng. Giỏ trống có tổng 0 và khóa đặt hàng. |
| POST /cart/items/ | sku, action add hoặc set hoặc remove, quantity khi thêm hoặc sửa | Add cộng thêm, set thay số lượng, remove xóa dòng. Kiểm tra tổng số lượng sau thao tác với tồn. |
| POST /checkout/review/ | Giỏ hiện tại | Tạo hoặc dùng lại báo giá đang mở, chuyển tới trang xác nhận. Giỏ rỗng trả 422. |
| GET /checkout/{attempt}/ | Chủ phiên | Hiện dòng hàng, phí, tổng, COD và trường người nhận cho khách kiểm tra trước khi gửi. |
| POST /checkout/{attempt}/ | name, phone, address | Cắt khoảng trắng hai đầu, bắt buộc đủ ba trường. Thành công chuyển đến biên nhận riêng của phiên có mã, tổng và liên kết tra cứu. Gửi lại trả cùng biên nhận. |
| GET /receipt/{attempt}/ | Chủ phiên | Hiện kết quả đã hoàn tất. Sai phiên hoặc không tồn tại trả 404 như các tuyến checkout. |
| GET /track/{token}/ | Chữ ký hợp lệ | Chỉ mã, dòng hàng, tổng và trạng thái hiện tại. Token sai hoặc chỉ có mã trả cùng trang 404. |
| GET, POST /staff/login/ | Tên đăng nhập và mật khẩu khi POST | Hiện biểu mẫu hoặc tạo phiên quản trị. |
| POST /staff/logout/ | Phiên quản trị | Hủy phiên và chuyển tới đăng nhập. |
| GET /staff/products/ | Quyền quản trị | Danh sách cả hàng ẩn và biểu mẫu tạo, sửa. |
| POST /staff/products/ hoặc /staff/products/{id}/ | sku, name, description, image, category, price, stock, visible, version khi sửa | Tạo hoặc sửa, giữ ảnh cũ nếu không thay. Kiểm tra FR-07, xung đột phiên bản trả 409. |
| GET /staff/orders/ hoặc /staff/orders/{code}/ | status tùy chọn ở danh sách | Lọc trạng thái hoặc xem người nhận, địa chỉ, điện thoại, món, phí, tổng và thao tác hợp lệ. |
| POST /staff/orders/{code}/status/ | from_status, to_status | Áp dụng quy tắc chuyển trạng thái, trả 409 khi sai bước hoặc dữ liệu cũ. |

Ngoài đăng nhập, các tuyến staff yêu cầu phiên quản trị. GET chưa đăng nhập chuyển về đăng nhập, POST chưa đăng nhập hoặc thiếu quyền trả 403. Mọi trang chứa dữ liệu riêng dùng Cache-Control no-store và Referrer-Policy no-referrer. Loại token, thông tin người nhận và nội dung biểu mẫu khỏi nhật ký của cả proxy và ứng dụng.
