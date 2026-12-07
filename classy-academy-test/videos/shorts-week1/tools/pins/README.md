# Real video pins on Pinterest (7 Dec 2026)

Before 7 Dec every pin was a still (the Short's cover image), because Pinterest's video upload needs a signed
form that Zapier hides from us. This is the route that works, with nothing made public:

1. **A small, clean copy.** `enc.sh <num> <clean.mp4>` makes `P<num>.mp4`: 720x1280, two-pass, under 0.97 MB.
   Zapier's code sandbox refuses request bodies over about 1 MB (HTTP 413). Use the build **without** the YouTube CTA
   ("tap our name" means nothing on Pinterest): the `_v2_final` or plain `_final` file the CTA was built on.
   For Shorts over about 28 s, 720p doesn't fit: `enc_long.sh <num> <clean.mp4>` makes a 540x960 copy with 40k audio.
2. **Into a private Drive folder.** Zapier (Google Drive, Make API Mutating Request): POST
   `https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable`, headers `X-Upload-Content-Type: video/mp4`,
   `X-Upload-Content-Length: <bytes>`, body `{"name":"CE-Pin-<num>-<slug>.mp4","parents":["<folder id>"]}`.
   Then `drive_put.sh <num> P<num>.mp4 "<location header>"`. Folder: "The Classy Elegance - Pinterest video pins
   (private)". Nothing is shared.
3. **Zapier's file link.** Zapier (Google Drive, Retrieve File or Folder by ID) returns `file`, a zapier.com link.
   `s3url.sh "<file link>"` prints the storage address it points to. The Zapier sandbox can't reach zapier.com itself.
4. **Upload inside Zapier.** Zapier (Pinterest, custom action `upload_video_media`, input `video_url`). It registers
   the media, downloads the file and posts it to Pinterest's storage, all inside Zapier, and returns `media_id`
   (`s3_status` 204 = good).
5. **Wait, then pin.** GET `https://api.pinterest.com/v5/media/<media_id>` until `status` is `succeeded` (about
   2-5 minutes). Then POST `https://api.pinterest.com/v5/pins` with
   `media_source: {"source_type":"video_id","media_id":"...","cover_image_key_frame_time":<s>}`, link
   `https://lnk.bio/TheClassyElegance`, the curiosity line in the description, and the Amazon disclosure.
   Pick the cover second from a frame sheet: the frame with the strongest line on it.

No video pins for #48 or #38 (Diana's own voice from BBC Panorama), #43, #47, #54 or #58 (her death), #50 (retired),
or #6 and #19 (third-party text burned into the footage).

**Limits.**
- Keep pins at least 7-8 minutes apart: Pinterest refused one at 14:46 after 5 pins in 30 minutes.
- Each pin takes about 5 Zapier calls (Drive init, retrieve, upload, status, pin). The Zapier Pro trial allows
  250 MCP calls a day (reset at 00:00 UTC), so on 7 Dec the pins stopped at 16:52 UTC.
- Register media in batches about 20-30 minutes ahead; ids registered at 15:2x still worked at 16:20.
