# Nhiệm vụ triển khai website bán hàng online

Căn cứ vào [đặc tả](spec.md), [kế hoạch](plan.md), [quyết định kỹ thuật](research.md), [mô hình dữ liệu](data-model.md), [hợp đồng HTTP](contracts/http.md) và [quy trình nghiệm thu](quickstart.md).

**Cách thực hiện** — Bắt đầu từ T001. Mỗi dòng ghi các nhiệm vụ trực tiếp phải hoàn tất trong ngoặc cuối. Khi có nhiều mã, phải xong tất cả. [P] cho phép làm song song sau khi đủ điều kiện. Đường dẫn tính từ gốc kho. Chỉ đánh dấu hoàn thành khi có kết quả kiểm chứng. Với việc viết kiểm thử trước, xác nhận ca thử thất bại đúng lý do rồi chạy lại khi hoàn tất tính năng.

| Mốc | Phạm vi | Bắt đầu sau | Hoàn tất tại |
|---|---|---|---|
| M0 | Nền tảng và xác thực | Ngay | T007 |
| M1 | US1 tìm hàng và US2 quản trị sản phẩm | T007 | T014 |
| M2 | US1 mua hàng COD | T014 | T024 |
| M3 | US2 xử lý đơn | T024 | T030 |
| M4 | US3 tra cứu | T024 | T034, cần T029 để kiểm tra liên thông |
| M5 | Nghiệm thu và mở bán | T030 và T034 | T041 |

## M0 · Thiết lập và nền tảng

- [x] T001 Khởi tạo Python 3.12, Django 5.2 LTS, psycopg, Pillow, pytest-django và Playwright trong `requirements.txt`, `requirements-dev.txt` và `.gitignore`. (Khởi đầu)
- [x] T002 Tạo `manage.py`, `config/settings.py`, `config/urls.py`, `config/wsgi.py` và `.env.example`. Đăng ký bốn ứng dụng, tuyến con, phiên máy chủ, CSRF, tiếng Việt, múi giờ, phí giao và khóa ký riêng. (Sau T001)
- [x] T003 [P] Cấu hình PostgreSQL 17 UTF-8, kiểm thử migration và trình duyệt trong `compose.yaml`, `pytest.ini` và `.github/workflows/tests.yml`. (Sau T002)
- [x] T004 [P] Dựng khung trang tiếng Việt dùng chung, điều hướng, lỗi biểu mẫu và bố cục điện thoại trong `templates/base.html` và `static/store.css`. (Sau T002)
- [x] T005 [P] Tạo Category, Product, ràng buộc SKU, giá, tồn, phiên bản và migration trong `catalog/models.py`, `catalog/migrations/0001_initial.py`. Tạo bộ mẫu theo quickstart tại `catalog/management/commands/seed_demo.py`. (Sau T002)
- [x] T006 Triển khai nhóm quản trị, đăng nhập, đăng xuất và kiểm tra quyền FR-06 trong `staff/auth.py`, `staff/urls.py`, `templates/staff/login.html` và `staff/management/commands/setup_staff.py`. Từ chối tài khoản không hoạt động. (Sau T004, T005)
- [x] T007 Dựng lại từ cơ sở dữ liệu trống, chạy seed và kiểm tra đăng nhập, đăng xuất, từ chối truy cập trực tiếp trong `tests/integration/test_setup.py`. Cập nhật lệnh tạo nhóm trong `specs/001-online-store/quickstart.md`. (Sau T003, T006)

## M1 · Danh mục và quản trị sản phẩm · P1

- [x] T008 [P] [US1] Viết ca FR-01 cho tìm kiếm chữ hoa tiếng Việt, lọc kết hợp, kết quả rỗng, hàng ẩn và hết hàng trong `tests/integration/test_catalog.py`. (Sau T007)
- [x] T009 [P] [US2] Viết ca FR-06, FR-07 cho quyền, SKU trùng, thiếu ảnh, giá và tồn sai, sửa phiên bản cũ trong `tests/integration/test_products.py`. (Sau T007)
- [x] T010 [P] [US1] Triển khai danh sách và chi tiết theo SKU, kết hợp category và q, trả 404 với hàng ẩn trong `catalog/views.py` và `catalog/urls.py`. (Sau T008)
- [x] T011 [P] [US2] Tạo biểu mẫu và dịch vụ lưu sản phẩm trong `staff/product_forms.py`, `catalog/services.py`. Kiểm tra loại và kích thước ảnh, giữ ảnh cũ khi sửa, chặn ghi đè phiên bản bằng 409. (Sau T009)
- [x] T012 [P] [US1] Hiển thị ảnh, tên, mô tả, giá, trạng thái, nút xóa lọc và khóa mua khi hết hàng trong `templates/catalog/list.html`, `templates/catalog/detail.html`. (Sau T010)
- [x] T013 [P] [US2] Nối quyền quản trị với danh sách, tạo, sửa, ẩn và đăng lại trong `staff/products.py`, `staff/urls.py`, `templates/staff/products.html`. (Sau T011)
- [x] T014 Chạy hai phiên khách và quản trị trong `tests/e2e/test_publication.py`. Xác minh thay đổi hiển thị ngay khi ẩn hoặc đăng lại, khách không sửa được sản phẩm và các ca T008–T009 đều đạt. (Sau T012, T013)

## M2 · US1 đặt hàng không cần tài khoản · P1

- [x] T015 [P] [US1] Viết ca FR-02 cho thêm, cộng dồn, sửa, xóa, giỏ rỗng, lượng lẻ, vượt tồn và tính phí một lần trong `tests/integration/test_cart.py`. (Sau T014)
- [x] T016 [P] [US1] Viết ca FR-03, FR-04 cho dữ liệu sai, khác phiên, đổi giá hoặc phí, hàng ẩn, thiếu một món và lỗi giữa giao dịch trong `tests/integration/test_checkout.py`. (Sau T014)
- [x] T017 [US1] Tạo Cart và CartItem theo phiên, phiên bản giỏ và ràng buộc duy nhất từng món trong `cart/models.py`, `cart/migrations/0001_initial.py`. (Sau T015)
- [x] T018 [P] [US1] Xử lý add, set, remove, khóa giỏ khi sửa, tăng phiên bản, tính tổng VND và vô hiệu đặt giỏ rỗng trong `cart/services.py`, `cart/views.py`, `cart/urls.py`, `templates/cart/detail.html` và `templates/catalog/detail.html`. (Sau T017)
- [x] T019 [P] [US1] Tạo CheckoutAttempt, Order, OrderItem, mã đơn, UUID tra cứu, bản chụp giá và tên, ràng buộc một đơn mỗi lần xác nhận và một báo giá mở mỗi phiên bản giỏ trong `orders/models.py`, `orders/migrations/0001_initial.py`. (Sau T016, T017)
- [x] T020 [P] [US1] Tạo báo giá theo phiên, kiểm tra tên, địa chỉ và điện thoại 10 chữ số bắt đầu bằng 0, giữ dữ liệu hợp lệ khi lỗi 422 trong `orders/review.py`, `orders/forms.py`, `templates/orders/review.html`. (Sau T018, T019)
- [x] T021 [P] [US1] Viết thử nghiệm SC-03 bằng các kết nối PostgreSQL độc lập và đồng bộ thời điểm gửi trong `tests/integration/test_concurrency.py`. Mô phỏng cả mất phản hồi sau khi ghi đơn. (Sau T019)
- [x] T022 [US1] Trong `orders/checkout.py`, khóa giỏ, lần xác nhận rồi sản phẩm theo ID tăng dần. Kiểm tra chủ phiên trước khi trả đơn cũ, kiểm tra lại giá, tồn và phiên bản. Khi xung đột trả 409 và giữ giỏ. Ghi đơn, trừ tồn, tăng phiên bản và xóa dòng giỏ trong một giao dịch. (Sau T020, T021)
- [x] T023 [US1] Nối các tuyến xem lại, xác nhận, biên nhận và tạo liên kết ký riêng trong `orders/views.py`, `orders/urls.py`, `orders/tokens.py`, `templates/orders/receipt.html`. Trả 303 khi thành công, 404 khi sai phiên, không lưu đệm trang riêng. (Sau T022)
- [x] T024 [US1] Chạy `tests/e2e/test_purchase.py` trên hai kích thước màn hình và toàn bộ ca M2. Mua 2 áo giá 120.000 đồng, phí 25.000 đồng phải ra 265.000 đồng, còn 1 áo. Ghi SC-03 vào `reports/sc03.md` với 10 lượt tranh món cuối và 10 lượt gửi lặp, mỗi lượt đúng một đơn, trừ kho một lần, tồn không âm. (Sau T023)

**Mốc thử nội bộ** — Có thể trình diễn từ tìm sản phẩm đến biên nhận. Liên kết tra cứu cần M4 trước khi mở bán.

## M3 · US2 xử lý đơn · P1

- [x] T025 [P] [US2] Viết ca FR-06 cho lọc đơn, xem thông tin giao hàng, quyền sau đăng xuất và giá lịch sử trong `tests/integration/test_staff_orders.py`. (Sau T024)
- [x] T026 [P] [US2] Viết ca FR-08 cho chuyển đúng bước, nhảy bước, trạng thái cũ, hủy đồng thời và trạng thái cuối trong `tests/integration/test_transitions.py`. (Sau T024)
- [x] T027 [P] [US2] Tạo danh sách lọc theo trạng thái và chi tiết đơn từ dữ liệu lúc mua trong `staff/orders.py`, `templates/staff/orders.html`, `templates/staff/order_detail.html`. (Sau T025)
- [x] T028 [P] [US2] Khóa đơn, kiểm tra trạng thái nguồn, chỉ cho hủy từ chờ xác nhận hoặc đã xác nhận. Khóa sản phẩm theo ID, hoàn kho đúng một lần và tăng phiên bản trong `orders/transitions.py`. (Sau T026)
- [x] T029 [US2] Nối tuyến quản trị và thao tác chuyển trạng thái trong `staff/urls.py`, `staff/orders.py`, `templates/staff/order_detail.html`. Chạy T025–T026 và `tests/e2e/test_fulfillment.py` với đơn mẫu, kiểm tra 409 khi dùng biểu mẫu cũ và đơn giữ giá sau khi ẩn sản phẩm. (Sau T027, T028)
- [ ] T030 [P] [US2] Đo SC-04 từ danh sách đơn, ghi thời gian từng lượt vào `reports/sc04.md`. Ít nhất 9/10 đơn phải được tìm và cập nhật đúng trong tối đa 60 giây mỗi đơn. (Sau T029)

## M4 · US3 tra cứu riêng tư · P2

- [x] T031 [P] [US3] Viết ca FR-05 với đơn đang giao, chữ ký sai, mã đơn đơn lẻ và kiểm tra không lộ tên, điện thoại, địa chỉ trong `tests/integration/test_tracking.py`. (Sau T024)
- [x] T032 [P] [US3] Tạo trang chỉ hiển thị mã, món, tổng và trạng thái trong `templates/orders/tracking.html`, cùng trang lỗi chung `templates/404.html`. (Sau T024)
- [x] T033 [US3] Xác thực token, đọc trạng thái hiện hành, trả 404 thống nhất và đặt no-store, no-referrer trong `orders/tracking.py`, `orders/urls.py`. Chạy T031 với dữ liệu mẫu riêng. (Sau T031, T032)
- [x] T034 [P] [US3] Mở lại liên kết sau mỗi lần đổi trạng thái trong `tests/e2e/test_tracking.py`. Ghi SC-02 vào `reports/sc02.md`, yêu cầu 20/20 giỏ có tổng tính độc lập khớp ở xác nhận, tra cứu và quản trị. (Sau T029, T033)

## M5 · Nghiệm thu và phát hành

- [x] T035 [P] Cấu hình HTTPS, cookie, tắt debug, bảo vệ trang riêng, giới hạn tần suất đăng nhập và tra cứu, loại dữ liệu cá nhân cùng token khỏi log tại `config/production.py`, `deploy/nginx.conf`. (Sau T030, T034)
- [x] T036 [P] Chuẩn bị sao lưu và phục hồi PostgreSQL cùng ảnh trong `deploy/backup.sh`, `deploy/restore.sh`. Thử phục hồi cách ly và đối chiếu số đơn, tồn, ảnh trong `reports/restore.md`. (Sau T030, T034)
- [x] T037 Dựng môi trường thử Linux với dữ liệu giả và ổ ảnh bền vững theo `deploy/runbook.md`. Đo thời gian phản hồi, chờ khóa, kiểm tra nhật ký và thiết lập cảnh báo lỗi đơn trong `reports/staging.md`. (Sau T035)
- [ ] T038 [P] Đo SC-01 với 5 khách mới trên điện thoại và 5 trên máy tính. Ghi vào `reports/sc01.md`, yêu cầu ít nhất 9/10 người tự đặt hàng trong 180 giây. (Sau T037)
- [x] T039 [P] Chạy toàn bộ `tests/` theo `specs/001-online-store/quickstart.md` trên dữ liệu thử riêng. Ghi kết quả FR-01 đến FR-08, CSRF, quyền, lỗi mạng và hoàn tác giao dịch trong `reports/regression.md`. (Sau T037)
- [ ] T040 Tổng hợp bốn báo cáo SC, hồi quy và diễn tập phục hồi vào `reports/release.md`. Nếu chưa đạt, sửa và đo lại mục lỗi. Xác nhận danh mục, ảnh, phí, tồn đầu kỳ và người quản trị trước khi phát hành. (Sau T036, T038, T039)
- [ ] T041 Thực hiện quy trình trong `deploy/runbook.md` khi T040 đạt. Sao lưu, chạy migration tương thích, triển khai, thử đặt và hủy một đơn kiểm soát, đối soát kho trước khi mở bán. Nếu sai lệch, dừng nhận đơn, giữ dữ liệu mới và quay lại phiên bản tương thích. Ghi kết quả vào `reports/launch.md`. (Sau T040)

## Thứ tự và ví dụ làm song song

- US1 và US2 cùng bắt đầu sau M0. Hai nhánh T008 → T010 → T012 và T009 → T011 → T013 gặp nhau ở T014.
- US1 có thể làm T018 và T019 song song khi T016 và T017 đã xong. T020 cần cả hai kết quả.
- US2 có thể làm T025 → T027 cùng lúc với T026 → T028. Dùng đơn mẫu chờ xác nhận để thử riêng cả hai nhánh.
- US3 có thể làm T031 và T032 ngay khi T024 đạt. T033 kiểm tra bằng đơn mẫu, chỉ T034 cần luồng chuyển trạng thái thật của US2.
- Nếu làm một mình, đi theo thứ tự mã. Nếu chia nhóm, sau T029 có thể đo SC-04 đồng thời với SC-02 khi T033 đã xong. Dùng dữ liệu tách biệt để tránh thay đổi kết quả của nhau.
