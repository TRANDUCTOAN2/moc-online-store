import { ReactNode } from "react";
import Footer from "@/components/layout/footer";
import Navbar from "@/components/layout/navbar";

export default async function RootLayout({
  children,
}: {
  children: ReactNode;
}) {
  if (!process.env.NEXT_PUBLIC_BAGISTO_ENDPOINT || !process.env.NEXT_PUBLIC_BAGISTO_STOREFRONT_KEY) return null;
  return (
    <main>
      <Navbar />
      <div className="mx-auto min-h-[calc(100vh-580px)] w-full">
        {children}
      </div>
      <Footer />
    </main>
  );
}
