export const metadata = {
  title: "Ringkas Pengumuman",
  description: "Praktikum 13 PAW: AI pada Aplikasi Web",
};

export default function RootLayout({ children }) {
  return (
    <html lang="id">
      <body style={{ fontFamily: "Arial, sans-serif", margin: 0 }}>{children}</body>
    </html>
  );
}
