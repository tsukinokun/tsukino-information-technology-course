import type { MetadataRoute } from "next";
import { SITE_DESCRIPTION, SITE_NAME } from "@/lib/site";

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: SITE_NAME,
    short_name: "つきの。情報",
    description: SITE_DESCRIPTION,
    start_url: "/",
    display: "standalone",
    background_color: "#14202e",
    theme_color: "#14202e",
    lang: "ja",
    icons: [{ src: "/icon.png", sizes: "512x512", type: "image/png" }],
  };
}
