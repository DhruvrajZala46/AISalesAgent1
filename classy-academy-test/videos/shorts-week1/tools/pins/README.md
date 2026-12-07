# Real video pins on Pinterest (7 Dec 2026)

Before 7 Dec every pin was a still (the Short's cover image), because Pinterest's video upload needs a signed
form that Zapier hides from us. This is the route that works, with nothing made public:

1. **A small, clean copy.** `enc.sh <num> <clean.mp4>` makes `P<num>.mp4`: 720x1280, two-pass, under 0.97 MB.
   Zapier's code sandbox refuses request bodies over about 1 MB (HTTP 413). Use the build **without** the YouTube CTA
   ("tap our name" means nothing on Pinterest): the `_v2_final` or plain `_final` file the CTA was built on.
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

No video pins for #48 (BBC Panorama audio), #54 or #58 (her death).
