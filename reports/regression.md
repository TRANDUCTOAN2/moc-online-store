# Hồi quy · 23/23 ca pytest đạt trong 16,24 giây

Dùng PostgreSQL 17 với cơ sở dữ liệu kiểm thử riêng và Chromium. Django check đạt, makemigrations --check không phát hiện thay đổi.

| Yêu cầu | Ca kiểm thử đã chạy |
|---|---|
| FR-01 | test_catalog, test_publication xác minh tìm kiếm, ẩn và đăng lại |
| FR-02 | test_cart và test_purchase xác minh số lượng, phí và giỏ trống |
| FR-03 | test_checkout, test_purchase kiểm tra biểu mẫu và COD ở 390 và 1366 px |
| FR-04 | test_checkout, test_submit, test_collision kiểm tra rollback, thay đổi giá, tồn và gửi lại sau khi bỏ qua phản hồi |
| FR-05 | test_tracking, test_totals kiểm tra chữ ký, dữ liệu riêng và tổng tiền |
| FR-06 | test_setup, test_csrf, test_orders kiểm tra đăng xuất, CSRF và quyền |
| FR-07 | test_products, test_publication kiểm tra biểu mẫu và xung đột phiên bản |
| FR-08 | test_fulfillment, test_cancel, test_steps kiểm tra chuyển bước và hoàn kho đồng thời |

Mô phỏng mất phản hồi bằng việc gửi lại cùng yêu cầu sau khi giao dịch hoàn tất. Chưa thử ngắt mạng vật lý. Các phép đo tự động không thay thế nghiệm thu với người thật.
