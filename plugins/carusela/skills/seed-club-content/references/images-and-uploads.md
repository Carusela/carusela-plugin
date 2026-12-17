# Images and uploads

## Images that are already online: one call

Covers that already sit at a public address, usually on the owner's previous platform, are not
downloaded and uploaded again. Send them all to `attach_media` with `action: "import_from_urls"`
and `images`, up to 20 per call:

```
attach_media  action: "import_from_urls"
  images: [
    { source_url: "https://old-platform.example/covers/course-1.jpg", image_surface: "course_cover",
      set_on: { kind: "course", id: "<course id>" } },
    { source_url: "https://old-platform.example/covers/ch-1.png", image_surface: "chapter_cover",
      set_on: { kind: "chapter", course_id: "<course id>", chapter_name: "<name exactly as its lessons carry it>" } },
    { source_url: "https://old-platform.example/covers/guide.jpg", set_on: { kind: "guide", id: "<guide id>" } }
  ]
```

The server fetches each image, strips its metadata exactly as `finalize_upload` does and
publishes it. With `set_on` it also sets it as the cover, so this replaces stage, PUT, finalize
and the `manage_course` / `manage_chapter` / `manage_library_item` update for each image.
`set_on.kind` is `course`, `chapter` (by `id`, or `course_id` with `chapter_name`), `guide`,
`recording`, `tutorial`, `event` or `group`, and a course's `set_on` sets its card image. A
course page banner, a lesson thumbnail or an AI agent image is not a `set_on` target: import it
without `set_on` (a banner with `image_surface: "course_page_cover"`) and put the returned
`public_url` on the row, for a banner `manage_course` `page_cover_url`.

Read every item in `images` in the answer; each one stands alone and a failed one did not stop
the rest:

- `ok: true` with `set_on.applied: true`: done.
- `stage: "fetch"`: the address is private, internal, not https, redirects to another host, is
  larger than 5 MiB or did not answer. Get another address or the file itself and upload it with
  the steps below.
- `stage: "clean"`: not a PNG, JPEG, GIF, WebP or vector SVG (an SVG address must end in `.svg`),
  or its metadata could not be read. Convert it and upload it with the steps below.
- `stage: "apply"`: the image is published (`public_url` is in the item) but setting it failed,
  for example a chapter no lesson carries or a course organized with `save_course_structure`.
  The item's `set_on.set_manually` names the exact write; fix the reason first.

Repeating the call is safe: an image already published from the same bytes comes back with
`already_published: true` and is not uploaded again, so a call cut off halfway is simply sent
again.

## Uploading a file from disk

Use the file the owner chose and the direct upload checks in
[club-orientation](../../club-orientation/SKILL.md#files-and-accounts) and [its direct-upload file](../../club-orientation/references/direct-upload.md).

To upload an image rather than reference a video, use the two calls that strip its metadata,
because a photo's GPS location would otherwise be public: `attach_media` with
`action: "stage_upload"`, a filename and the destination as `image_surface` (`course_card`, or `course_cover`, its other name;
`course_page_cover`, for the course page banner; `chapter_cover`, `lesson_thumbnail`, `library_cover` or `agent_image`), then PUT the bytes to
the verified `upload_url` with the selected raster file's known image MIME type, or `text/plain`
for a vector SVG. Reject any extra header or conflicting Content-Type from stage. After a
successful upload, call `attach_media` with `action: "finalize_upload"` and the
`staged_path` stage returned, unchanged. Put the `public_url` finalize returns on the row, and
only then: nothing is published until finalize succeeds. The target is single-use and expires.

This takes PNG, JPEG, GIF, WebP and vector SVG up to 5 MiB; a HEIC photo is refused: HTTP 400 with `"statusCode": "415"` (`invalid_mime_type`) in the body. An SVG needs a filename ending in `.svg` and `Content-Type: text/plain`. A PUT with `image/svg+xml` instead is refused: HTTP 400 with `"statusCode": "415"` (`invalid_mime_type`) in the body. Finalize parses the SVG and publishes plain vector markup only. `upload_target` is
disabled: it refuses with "upload_target is disabled" and names these same steps.

`already_published: true` from finalize is a success: an earlier finalize published that file, so
use its `public_url`. A refusal from finalize has already removed the staged copy, except where
it says the read failed:

- **larger than 5 MiB**, **not a supported PNG, JPEG, GIF, WebP or vector SVG** (a HEIC photo or
  a PDF, whatever its name says), **its metadata could not be read**: shrink it, convert it, or
  re-export it as a fresh PNG or JPEG, then start again at `stage_upload`. If a re-export fails
  the same way, put the file and the reason after the colon in the report.
- **vector SVG needs a .svg filename**, in that same refusal: when the file really is an SVG, it
  was staged under another name. Stage it again with a `.svg` filename and PUT it with
  `Content-Type: text/plain`.
- **the .svg file contains raster bytes**: a PNG or JPEG renamed to `.svg`. Stage it again under
  its real extension.
- **a reason after the colon that starts with `svg:`**: the SVG holds something finalize will
  not publish, such as a `<style>` block, an embedded `<image>`, a script, animation or a
  reference to anything outside the file. Render it to PNG and start again at `stage_upload`.
- **nothing staged at**: the PUT never landed or the target expired. Stage and PUT again.
- **not a path stage_upload issued to you**: pass `staged_path` exactly as stage returned it.
- **reading or downloading the staged upload failed**: the staged copy is still there. Call
  `finalize_upload` again with the same `staged_path`.
- **publishing the image to cms-images failed**: report the reason it gives. Stage again only if
  that reason is temporary.
