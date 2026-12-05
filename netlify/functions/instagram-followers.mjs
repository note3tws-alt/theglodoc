// GET /api/instagram-followers -> {"followers":13200,"display":"13.2K"}
// Cached at Netlify's CDN for 6 hours so Instagram is called at most a few times a day.
import { getToken, formatCount } from "../lib/instagram.mjs";

export default async () => {
  const token = await getToken();
  if (!token) return Response.json({ error: "not configured" }, { status: 503, headers: { "Cache-Control": "no-store" } });
  try {
    const r = await fetch("https://graph.instagram.com/me?fields=followers_count&access_token=" + encodeURIComponent(token));
    if (!r.ok) throw new Error("instagram " + r.status);
    const d = await r.json();
    const n = Number(d.followers_count);
    if (!Number.isFinite(n) || n <= 0) throw new Error("no count");
    return Response.json({ followers: n, display: formatCount(n) }, {
      headers: { "Cache-Control": "public, max-age=3600", "Netlify-CDN-Cache-Control": "public, s-maxage=21600, stale-while-revalidate=86400" },
    });
  } catch (e) {
    return Response.json({ error: "unavailable" }, { status: 502, headers: { "Cache-Control": "no-store" } });
  }
};

export const config = { path: "/api/instagram-followers" };
