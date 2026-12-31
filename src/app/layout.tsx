import Demo from "../../demo/app/page";
const demo = !process.env.NEXT_PUBLIC_BAGISTO_ENDPOINT || !process.env.NEXT_PUBLIC_BAGISTO_STOREFRONT_KEY;
import "./globals.css";
import { GlobalProviders } from "@/providers";
import { generateMetadataForPage } from "@utils/helper";
import { staticSeo } from "@utils/metadata";
import { SpeculationRules } from "@components/theme/SpeculationRules";
import { ErrorBoundary } from "@/components/error/ErrorBoundary";
import clsx from "clsx";


export const dynamic = "force-dynamic";
export async function generateMetadata() {
  if(demo) return {title:"MỘC — Miền gió"};
  return generateMetadataForPage("", staticSeo.default);
}

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  if(demo) return <html lang="vi"><head><link rel="stylesheet" href="/static/store.css"/></head><body><Demo /></body></html>;
  return (
    <html lang="vi" suppressHydrationWarning>
      <head>
      </head>
      <body className={clsx(
        "min-h-screen font-outfit text-foreground bg-background antialiased",
      )}>
        <main>
          <ErrorBoundary>
            <GlobalProviders>
              {children}
            </GlobalProviders>
            <SpeculationRules />
          </ErrorBoundary>
        </main>
      </body>
    </html>
  );
}
