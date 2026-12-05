# Live Instagram follower count

The site shows the follower count from `data/site.json` (`stats.instagramFollowers`) and, when the Netlify
function is configured, replaces it with the live number from `/api/instagram-followers`
(`netlify/functions/instagram-followers.mjs`, cached 6 hours at Netlify's CDN). A weekly scheduled
function (`refresh-instagram-token.mjs`) renews the 60-day token and stores it in Netlify Blobs.

Needs a Git-linked Netlify deploy (drag-and-drop zips do not deploy functions).

## One-time setup (Dr. Athmika)
1. @the.glodoc must be a Professional (Creator or Business) Instagram account.
2. developers.facebook.com > Create app > add "Instagram API with Instagram Login". Under API setup, add the
   @the.glodoc account and generate an access token (permission `instagram_business_basic`). Keep it private.
3. Netlify > theglodoc > Project configuration > Environment variables > Add `INSTAGRAM_TOKEN` = the token,
   mark it secret, scope: Functions. Then Deploys > Trigger deploy.
4. Check https://theglodoc.in/api/instagram-followers returns `{"followers":...,"display":"13.2K"}`.

Keep `stats.instagramFollowers` in `data/site.json` roughly current: it is the fallback and is used in the media kit PDF.
