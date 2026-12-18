# YouTube API auto-upload: one-time setup (~20 min)

Goal: GitHub uploads and schedules each short on **@klerkxd** by itself, with no "post" reply needed.
Until Google approves the audit (part 3), uploads through the API would be **locked private**, so the switch
(`automation.json` → `"youtube_api_upload"`) stays **false** and shorts keep going out through vidIQ.

Never paste the Client secret or the Refresh token into a chat. They only go into GitHub Secrets (part 2).

## Part 1: Google Cloud (on your computer, signed in to the Google account that owns @klerkxd)
1. Go to **https://console.cloud.google.com** → project picker (top left) → **New project** → name `klerkxd-shorts` → Create → select it.
2. **APIs & Services → Library** → search **YouTube Data API v3** → **Enable**.
3. **APIs & Services → OAuth consent screen** (may be called *Google Auth Platform*) → **Get started**:
   - App name `klerkxd shorts uploader`, support email = your email → Next
   - Audience **External** → Next → contact email → Next → agree → **Create**.
4. **Data access** → **Add or remove scopes** → tick (or paste) both:
   `https://www.googleapis.com/auth/youtube.upload` and `https://www.googleapis.com/auth/youtube.readonly` → Update → **Save**.
5. **Audience** → **Publish app** → Confirm (status becomes *In production*).
   This matters: in *Testing* mode the login expires every 7 days. You don't need Google's app verification for your own use.
6. **Clients** → **Create client** → type **Web application**, name `github` →
   under *Authorized redirect URIs* add **`https://developers.google.com/oauthplayground`** → Create.
   Keep the **Client ID** and **Client secret** window open (or download the JSON).

## Part 1b: get the Refresh token (OAuth Playground, nothing to install)
1. Open **https://developers.google.com/oauthplayground**.
2. Click the ⚙️ gear (top right) → tick **Use your own OAuth credentials** → paste Client ID and Client secret → Close.
3. In the left box *Input your own scopes* paste:
   `https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly` → **Authorize APIs**.
4. Sign in with the account that owns @klerkxd. If it asks which channel, pick **Klerk**.
   On "Google hasn't verified this app" → **Advanced** → **Go to klerkxd shorts uploader (unsafe)** → **Continue / Allow**.
   (It's your own app, so this warning is expected.)
5. Back in the Playground → **Exchange authorization code for tokens** → copy the **Refresh token**.

## Part 2: GitHub secrets
1. **https://github.com/adamravald-design/blocky-shorts/settings/secrets/actions** → **New repository secret**, three times:
   - `YT_CLIENT_ID` = Client ID
   - `YT_CLIENT_SECRET` = Client secret
   - `YT_REFRESH_TOKEN` = Refresh token
2. Test: **Actions → Upload to YouTube → Run workflow** (mode `check`). A green run prints
   `OK: token works for channel Klerk ...`. Nothing is uploaded by a check.

## Part 3: the audit (unlocks public uploads)
Submit **https://support.google.com/youtube/contact/yt_api_form** (choose the audit / quota-extension option).
Suggested answers (edit freely):
- **Project / API client**: your Google Cloud project `klerkxd-shorts` (project number from the Cloud console dashboard).
- **What does your API client do?** "A private, single-user tool. A GitHub Actions workflow in my own repository uploads
  YouTube Shorts that I create to my own channel (@klerkxd) and schedules their publish time. No other users, no public app."
- **Which API features?** `videos.insert` (upload + scheduled publishAt) and `channels.list` (mine=true, to confirm the channel).
- **Data stored?** "None. Credentials live in GitHub encrypted secrets; no YouTube data is stored or shared."
- **Users / audience**: 1 user (the channel owner). **Expected volume**: 2 uploads per day (well inside the default quota).
- **Link to the tool**: https://github.com/adamravald-design/blocky-shorts (the workflow file is `.github/workflows/upload.yml`).
Google may ask follow-up questions by email. Reply to them; they decide on their own timeline.

## Part 4: switch it on (after Google approves)
Tell Claude "the YouTube audit is approved". Claude runs the `check`, then sets `"youtube_api_upload": true` in `automation.json`.
From then on each run uploads and schedules the short by itself and just notifies you with the link.
To pause auto-upload any time, set it back to `false` (or tell Claude).
