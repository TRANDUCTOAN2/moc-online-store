# MỘC · Next.js Commerce

Bản Next.js 16 dựa trên [Bagisto Next.js Commerce](https://github.com/bagisto/nextjs-commerce/tree/6cd5acd) theo [giấy phép MIT](license.md). Nhánh django-archive giữ website Django trước chuyển đổi.

## Cửa hàng kết nối Bagisto

Dùng Node 22 hoặc 24. Cài [Bagisto](https://devdocs.bagisto.com/) và [Bagisto Headless API](https://github.com/bagisto/bagisto-api) trên máy chủ PHP với cơ sở dữ liệu riêng. Thiết lập kênh, ngôn ngữ, VND, sản phẩm, tồn kho, phí vận chuyển và thanh toán COD trong quản trị Bagisto. Xem [hướng dẫn gốc](BAGISTO.md) về phiên bản tương thích.

Chạy npm ci rồi sao chép .env.example thành .env.local. Đặt NEXT_PUBLIC_BAGISTO_ENDPOINT và NEXT_PUBLIC_BAGISTO_STOREFRONT_KEY của cửa hàng, NEXTAUTH_URL theo tên miền, NEXTAUTH_SECRET riêng và COMPANY_NAME=MỘC. Không dùng khóa quản trị làm biến NEXT_PUBLIC. Chạy npm run dev để phát triển hoặc npm run build và npm start để chạy bản build. Vercel dùng thư mục gốc, preset Next.js và các biến môi trường tương ứng.

## Bản trải nghiệm độc lập
Khi thiếu địa chỉ hoặc khóa storefront, ứng dụng mặc định hiển thị bản thử MỘC. Khi cả hai có mặt, các trang mua hàng dùng giao diện và API gốc Bagisto với nhận diện MỘC. Sản phẩm, giỏ và đơn giả không tự chuyển sang hệ thống thật.

Khi chưa có máy chủ Bagisto, chạy npm run build:demo rồi phục vụ demo/out bằng máy chủ tĩnh. Bản này dùng dữ liệu mẫu và localStorage trên trình duyệt. Không ghi đơn hoặc thông tin cá nhân vào Bagisto. Xóa dữ liệu trang để đặt lại. Ảnh chiến dịch Miền gió và bốn sản phẩm đầu tạo riêng cho bản mẫu.
- [0.jpg](https://images.unsplash.com/photo-1521572163474-6864f9cf17ab)
- [1.jpg](https://images.unsplash.com/photo-1548036328-c9fa89d128fa)
- [2.jpg](https://images.unsplash.com/photo-1542291026-7eec264c27ff)
- [3.jpg](https://images.unsplash.com/photo-1523275335684-37898b6baf30)
- [4.jpg](https://images.unsplash.com/photo-1551028719-00167b16eac5)
- [5.jpg](https://images.unsplash.com/photo-1529139574466-a303027c1d8b)
- [6.jpg](https://images.unsplash.com/photo-1525507119028-ed4c629a60a3)
- [7.jpg](https://images.unsplash.com/photo-1541099649105-f69ad21f3246)
- [8.jpg](https://images.unsplash.com/photo-1585386959984-a4155224a1ad)
- [9.jpg](https://images.unsplash.com/photo-1523381210434-271e8be1f52b)
- [10.jpg](https://images.unsplash.com/photo-1576566588028-4147f3842f27)
Ảnh bìa từ Unsplash · [campaign](https://images.unsplash.com/photo-1483985988355-763728e1935b) · [studio](https://images.unsplash.com/photo-1490481651871-ab68de25d43d).
