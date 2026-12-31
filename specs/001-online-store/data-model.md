# Mô hình dữ liệu và quy tắc ghi

Dùng khóa chính nội bộ, thời gian UTC và hiển thị theo Asia/Ho_Chi_Minh. Tiền là số nguyên VND 64 bit. Kiểm tra tràn số trước khi ghi.

| Bản ghi | Thuộc tính và ràng buộc |
|---|---|
| Category | Tên và slug duy nhất. Một danh mục có nhiều sản phẩm. |
| Product | SKU duy nhất, tên, mô tả, ảnh, danh mục, giá > 0, tồn ≥ 0, cờ hiển thị, phiên bản. Bắt buộc đủ thông tin khi đăng. Chỉ ẩn sản phẩm đã bán. |
| Cart, CartItem | Giỏ gắn phiên khách phía máy chủ. Mỗi cặp giỏ và sản phẩm có một dòng, số lượng nguyên > 0. Giỏ có phiên bản tăng sau mỗi lần sửa. |
| CheckoutAttempt | UUID duy nhất, chủ phiên, phiên bản giỏ, các dòng báo giá, phí giao, trạng thái mở hoặc vô hiệu hoặc hoàn tất. Mỗi phiên bản giỏ chỉ có tối đa một lần xác nhận đang mở. |
| Order | Mã duy nhất, UUID tra cứu riêng duy nhất, liên kết duy nhất tới lần xác nhận, thời điểm, tên, điện thoại dạng chuỗi 10 chữ số bắt đầu bằng 0, địa chỉ, phí ≥ 0, tổng tiền, trạng thái, COD. |
| OrderItem | Thuộc một đơn, tham chiếu sản phẩm và lưu riêng SKU, tên, đơn giá và số lượng lúc mua. Mỗi sản phẩm xuất hiện một lần trong đơn. |
| Quản trị viên | Tài khoản Django đang hoạt động, thuộc nhóm có quyền quản lý sản phẩm và đơn. |

## Xác nhận đơn

1. Trong một giao dịch, khóa giỏ rồi khóa lần xác nhận và kiểm tra chủ phiên. Nếu đã hoàn tất, trả về đơn liên kết ngay cả khi giỏ đã trống. Giữ giỏ sau khi xóa các dòng để phục vụ gửi lại.
2. Từ chối lần xác nhận vô hiệu hoặc phiên bản giỏ cũ. Kiểm tra người nhận, khóa tất cả sản phẩm theo ID tăng dần và đọc giá, tồn, cờ hiển thị hiện hành.
3. Nếu thiếu hàng hoặc sản phẩm bị ẩn, giữ giỏ để khách sửa. Nếu giá hoặc phí thay đổi, vô hiệu báo giá cũ và yêu cầu xem lại. Không trừ kho khi có bất kỳ lỗi nào.
4. Tính tổng bằng tổng các tích đơn giá × số lượng cộng phí giao một lần. Ghi đơn chờ xác nhận, dòng đơn, trừ kho, tăng phiên bản sản phẩm, đánh dấu hoàn tất và làm trống giỏ trong cùng giao dịch. Lỗi ghi phải hoàn tác toàn bộ. Chỉ trả kết quả sau khi cam kết.

## Quản trị

Chờ xác nhận → Đã xác nhận → Đang giao → Đã giao. Chỉ hai trạng thái đầu cho phép chuyển sang Đã hủy. Đã hủy và Đã giao là trạng thái cuối.

Khóa đơn và kiểm tra trạng thái nguồn trước mỗi lần chuyển. Khi hủy, khóa sản phẩm theo cùng thứ tự như khi mua, cộng lại từng số lượng, tăng phiên bản và lưu trạng thái trong một giao dịch. Từ chối biểu mẫu sửa sản phẩm có phiên bản cũ để tránh ghi đè tồn vừa thay đổi.
