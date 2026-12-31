import { Suspense } from "react";
import { GET_THEME_CUSTOMIZATION } from "@/graphql";
import RenderThemeCustomization from "@components/home/RenderThemeCustomization";
import { ThemeCustomizationResponse } from "@/types/theme/theme-customization";
import { cachedGraphQLRequest } from "@/lib/cached-graphql";
import { ThemeSkeleton } from "@components/common/skeleton/ThemeSkeleton";

export const revalidate = 3600;


async function HomeContent() {
  const data = await cachedGraphQLRequest<ThemeCustomizationResponse>(
    "home",
    GET_THEME_CUSTOMIZATION,
    { first: 20 }
  );

  return (
    <RenderThemeCustomization themeCustomizations={data?.themeCustomizations} />
  );
}

export default function Home() {
  if (!process.env.NEXT_PUBLIC_BAGISTO_ENDPOINT || !process.env.NEXT_PUBLIC_BAGISTO_STOREFRONT_KEY) return null;
  return (
    <>
    <a href="/search" style={{display:"grid", alignContent:"center",minHeight:"45vh",padding:"6vw",color:"white",background:"linear-gradient(90deg,#26190c99,transparent),url(/static/meadow.webp) center/cover"}}><span>MỘC STUDIO</span><span style={{font:"italic 9vw Georgia"}}>Miền gió</span><span>Khám phá bộ sưu tập →</span></a>
    <Suspense fallback={<ThemeSkeleton />}>
      <HomeContent />
    </Suspense>
    </>
  );
}
