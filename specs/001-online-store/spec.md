# Feature Specification: Website bán hàng online

**Ngày tạo** 31/12/2026 · **Trạng thái** Bản thảo · **Mã** 001-online-store

Khách có thể tìm sản phẩm, biết tổng số tiền phải trả và đặt hàng trên điện thoại hoặc máy tính. Cửa hàng quản lý hàng còn bán và xử lý từng đơn đến khi giao xong.

## User Scenarios & Testing

### User Story 1 - Tìm và đặt mua sản phẩm (Priority: P1)

Khách muốn đặt hàng ngay mà không cần tạo tài khoản.

**Kiểm thử độc lập** Chuẩn bị một sản phẩm giá 120.000 đồng, tồn 3 và phí giao 25.000 đồng. Thử trên cả điện thoại và máy tính.

1. Khi khách chọn danh mục và tìm theo một phần tên, danh sách chỉ hiện sản phẩm khớp cả hai điều kiện. Mở sản phẩm sẽ thấy ảnh, mô tả, giá và tình trạng hàng.
2. Khi tăng số lượng từ 1 lên 2, giỏ hiện tiền hàng 240.000 đồng và tổng 265.000 đồng. Xóa món cuối cùng sẽ làm trống giỏ và vô hiệu hóa đặt hàng.
3. Khi thiếu địa chỉ, khách thấy lỗi tại trường tương ứng và giữ được dữ liệu đã nhập. Khi bổ sung đủ thông tin và xác nhận mua 2 món, khách nhận mã đơn, liên kết tra cứu và số tiền thu khi giao là 265.000 đồng. Kho còn 1.

### User Story 2 - Quản lý hàng và xử lý đơn (Priority: P1)

Chủ cửa hàng cần biết phải giao mặt hàng nào, cho ai và thu bao nhiêu tiền.

**Kiểm thử độc lập** Dùng tài khoản quản trị và một đơn chờ xác nhận đã trừ kho.

1. Khi quản trị viên đăng sản phẩm đủ thông tin, khách tìm thấy sản phẩm. Khi sửa giá rồi ẩn sản phẩm, khách không thể mua thêm và đơn cũ vẫn giữ giá ban đầu.
2. Khi mở đơn từ danh sách lọc theo trạng thái, quản trị viên thấy thông tin giao hàng, từng món và tổng tiền. Chuyển thẳng từ chờ xác nhận sang đã giao bị từ chối. Chuyển tuần tự theo FR-08 thành công.
3. Khi hủy đơn chờ xác nhận, kho tăng đúng số lượng đã đặt. Thử hủy lần nữa không làm thay đổi kho.

### User Story 3 - Theo dõi đơn hàng (Priority: P2)

Khách muốn biết đơn đã được gửi đi chưa.

**Kiểm thử độc lập** Dùng một đơn đang giao và liên kết riêng của đơn đó.

1. Khi mở liên kết hợp lệ, khách thấy mã đơn, các món, tổng tiền và trạng thái đang giao. Sau khi cửa hàng xác nhận đã giao, mở lại liên kết sẽ thấy trạng thái mới.
2. Khi chỉ có mã đơn hoặc liên kết sai, người xem không thấy nội dung đơn hay thông tin người nhận.

### Edge Cases

- Tìm không có kết quả phải hiện thông báo và cho phép xóa bộ lọc.
- Nếu giá thay đổi khi khách đang xem giỏ, hiển thị giá mới và yêu cầu xác nhận lại trước khi tạo đơn.
- Nếu hai khách cùng mua món cuối, chỉ một người đặt thành công. Người còn lại thấy món thiếu và giữ các món khác trong giỏ. Không tạo đơn một phần.
- Nếu mất kết nối sau khi gửi đơn, gửi lại cùng lần xác nhận phải trả về đơn đã tạo nếu có, chỉ trừ kho một lần.

## Requirements

### Functional Requirements

- **FR-01** Khách có thể duyệt theo danh mục, tìm theo phần tên không phân biệt chữ hoa và chữ thường, xem chi tiết như kịch bản 1. Sản phẩm hết hàng vẫn hiển thị nhưng không thể thêm vào giỏ.
- **FR-02** Khách có thể thêm, sửa và xóa món. Chỉ chấp nhận số lượng nguyên dương trong giới hạn tồn. Mỗi thay đổi phải cập nhật tiền từng dòng, tiền hàng, phí giao và tổng cộng.
- **FR-03** Trước khi xác nhận, khách phải thấy toàn bộ chi phí, phương thức thu tiền khi giao, tên người nhận, số điện thoại và địa chỉ. Chặn giỏ trống, tên hoặc địa chỉ trống và số điện thoại ngoài dạng 10 chữ số bắt đầu bằng 0. Chỉ rõ cách sửa từng lỗi.
- **FR-04** Khi xác nhận, kiểm tra lại giá, tình trạng bán và tồn của mọi món. Áp dụng các quy tắc ngoại lệ ở trên. Mỗi lần mua thành công tạo một mã đơn duy nhất, trừ kho, xóa các món đã mua khỏi giỏ và hiện xác nhận như kịch bản 1.
- **FR-05** Cung cấp liên kết riêng khó đoán để tra cứu theo kịch bản 3. Trang tra cứu không hiển thị địa chỉ hoặc số điện thoại.
- **FR-06** Chỉ quản trị viên đã đăng nhập được xem danh sách đơn, dữ liệu giao hàng hoặc thay đổi sản phẩm và trạng thái đơn. Truy cập trực tiếp sau khi đăng xuất phải bị từ chối.
- **FR-07** Quản trị viên có thể tạo, sửa, ẩn và đăng lại sản phẩm. Để đăng bán phải có mã duy nhất, tên, ảnh, mô tả, danh mục, giá nguyên dương bằng đồng và tồn nguyên không âm. Từ chối lưu mã trùng hoặc giá trị ngoài giới hạn.
- **FR-08** Quản trị viên có thể lọc và mở đơn theo kịch bản 2. Chỉ cho phép chuyển từ Chờ xác nhận → Đã xác nhận → Đang giao → Đã giao hoặc hủy từ hai trạng thái đầu. Hủy hoàn kho đúng một lần. Đơn đã giao hoặc đã hủy không đổi trạng thái.

### Key Entities

- **Sản phẩm** thuộc một danh mục, có các thuộc tính trong FR-07 và trạng thái hiển thị.
- **Giỏ hàng** chứa sản phẩm và số lượng khách chọn. Thêm vào giỏ chưa giữ hàng.
- **Đơn hàng** lưu mã, thời điểm, người nhận, trạng thái, phí giao, tổng tiền và các dòng hàng. Mỗi dòng giữ mã, tên, đơn giá lúc mua và số lượng.
- **Quản trị viên** là người được cửa hàng cấp quyền quản lý sản phẩm và đơn.

## Success Criteria

### Measurable Outcomes

- **SC-01** Ít nhất 9 trong 10 người mua lần đầu tìm được sản phẩm chỉ định và đặt thành công trong 3 phút, không cần trợ giúp. Thử với 5 người trên điện thoại và 5 người trên máy tính.
- **SC-02** Cả 20 đơn thử với các tổ hợp giá và số lượng khác nhau đều có tổng tiền khớp giữa bước xác nhận, tra cứu và màn hình quản trị.
- **SC-03** Trong 10 lần thử tranh mua món cuối và 10 lần thử gửi lặp, mỗi lần chỉ phát sinh một đơn thành công và kho không âm.
- **SC-04** Với 10 đơn mẫu, quản trị viên tìm và cập nhật đúng trạng thái ít nhất 9 đơn trong tối đa 60 giây mỗi đơn.

## Assumptions

Bản đầu giả định một cửa hàng bán hàng vật lý tại Việt Nam, giao diện tiếng Việt, giá VND, thanh toán khi nhận hàng và một mức phí giao cố định cho mỗi đơn. Các số tiền trong bài thử chỉ là ví dụ.

Cửa hàng cung cấp dữ liệu sản phẩm, phí giao, tài khoản quản trị và tự tổ chức giao hàng. Khách tự lưu liên kết tra cứu. Tài khoản khách, thanh toán trực tuyến, mã giảm giá, tích hợp vận chuyển, đổi trả và nhiều nhà bán nằm ngoài phạm vi bản đầu.
