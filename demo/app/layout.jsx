export const metadata = {
  title: "MỘC — Miền gió",
  description: "Bộ sưu tập thời trang Mộc Studio",
};
export default function Layout({ children }) {
  return (
    <html lang="vi">
      <head>
        <link rel="stylesheet" href="/static/store.css" />
      </head>
      <body>{children}</body>
    </html>
  );
}
