// Shared helpers for the live Instagram follower count (Instagram API with Instagram Login).
// INSTAGRAM_TOKEN (Netlify env var, secret, Functions scope) seeds the token; renewed tokens are kept in Netlify Blobs.
import { getStore } from "@netlify/blobs";

const store = () => getStore("instagram");

export async function getToken() {
  try {
    const saved = await store().get("token");
    if (saved) return saved;
  } catch (e) { /* Blobs unavailable: fall back to env */ }
  return process.env.INSTAGRAM_TOKEN || "";
}

export async function saveToken(token) {
  await store().set("token", token);
}

export function formatCount(n) {
  if (n >= 1e6) return (Math.round(n / 1e5) / 10).toString().replace(/\.0$/, "") + "M";
  if (n >= 1e3) return (Math.round(n / 100) / 10).toString().replace(/\.0$/, "") + "K";
  return String(n);
}
