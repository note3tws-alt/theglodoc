// Scheduled weekly: renews the long-lived Instagram token (valid 60 days) and stores the new one in Netlify Blobs.
import { getToken, saveToken } from "../lib/instagram.mjs";

export default async () => {
  const token = await getToken();
  if (!token) return new Response("no token", { status: 503 });
  const r = await fetch("https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=" + encodeURIComponent(token));
  if (!r.ok) { console.error("refresh failed", r.status); return new Response("refresh failed", { status: 502 }); }
  const d = await r.json();
  if (d.access_token) await saveToken(d.access_token);
  return new Response("ok");
};

export const config = { schedule: "@weekly" };
