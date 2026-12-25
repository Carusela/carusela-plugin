# A designed Sales page and images for a page

#### A designed page

When the owner wants their own design rather than blocks (a long page, their own layout, many
images), load `write-sales-pages` with `page_type: "sales"` before writing it. Use
the server renderer and its page hash when appropriate. For custom HTML, upload one document:

```
save_sales_funnel_page  { page_id, html }  -> page_sha256
```

Then make it the draft's only block with `edit_sales_page_draft`:
`{ id, type: "customPage", variant: "full", props: { pageSha256 } }`, where `id` is the block's
existing id or a fresh random UUID v4. The rules, which the
`customPage` entry in `get_landing_page_catalog` states as well:

- One complete, self-contained, responsive HTML document, at most 256 KiB of UTF-8, with its own
  `<style>` and `<script>`. Upload each image the way "Images for a page" below describes, and
  use what `finalize_upload` returns for it: `img_attributes` when it is there, otherwise `public_url`.
- A buy button carries `data-carusela-buy`, or is a link to `href="#carusela-buy"`. A click sends
  the buyer to this page's own Carusela checkout; nothing inside the page can charge.
- When the page is shown, or will be shown, at the club's main address, put a secondary
  "כניסה לקהילה" button beside the buy button, quieter than it: a link to `href="/login"`, which
  opens the club's sign-in in place of the page for members who already belong.
- A video slot is an element with `data-carusela-video="<YouTube, Vimeo or Bunny URL>"` and an
  explicit size or `aspect-ratio`. Carusela draws the player over it; other providers get none.
- Size full-screen sections with `var(--carusela-viewport-height, 100vh)`, never bare `vh`,
  `dvh` or `svh`, which measure the frame and make the page scroll inside a fixed window.
- The page runs in a sandbox with an opaque origin: no cookies, storage, club API or form posts.
  `#section` links scroll. A link to a page of the club, written as a path with a single leading
  slash (`href="/invite"`), opens that page in place of this one, which on a funnel step leaves
  the funnel. Every other link, a full address of the club's own included, opens a new tab. The
  browser title, description and share image come from the draft's `title` and `seo`, not from the HTML.
- The same HTML always has the same hash and a stored page never changes. To change the page,
  upload the new HTML and save the draft with the new hash.

Uploading needs the `commerce` capability; editing the draft needs `content_edit`.

**Images for a page.** Every image a designed Sales page, step or Thank You shows, and a share
image you upload for `seo.ogImageUrl`, goes up through the two calls that strip its metadata,
because a photo's GPS location would otherwise be public. For a local file, use the direct upload
checks in [club-orientation](../../club-orientation/SKILL.md#files-and-accounts) and [its direct-upload file](../../club-orientation/references/direct-upload.md):

```
attach_media  { action: "stage_upload", filename, image_surface }  -> staged_path, upload_url
PUT validated upload_url  with selected bytes and expected Content-Type  -> 200
attach_media  { action: "finalize_upload", staged_path, image_surface }  -> public_url, img_attributes?
```

`image_surface` is `landing_image` for an image in the page and `og_image` for `seo.ogImageUrl`.
Pass `staged_path` unchanged, and put what finalize returns into the page only then:
`img_attributes` when it is there, otherwise `public_url`. Nothing is published until finalize
succeeds. `already_published: true` is a success, so use its answer the same way. This takes PNG, JPEG, GIF, WebP and vector SVG up to 5 MiB. An SVG needs a filename
ending in `.svg` and `Content-Type: text/plain` on the PUT. For a raster image send its known
PNG, JPEG, GIF or WebP MIME type. Reject extra headers or a conflicting Content-Type from stage. Finalize parses the SVG and publishes plain vector markup only. `upload_target`
is disabled: it refuses with "upload_target is disabled" and names these same steps.
An image already at a public https URL needs no upload. Put `image_surface` on each image, not beside
`action`, or no lighter copy is made:

```
attach_media  { action: "import_from_urls", images: [{ source_url, image_surface: "landing_image" }] }
  -> for each image: public_url, img_attributes?
```

**Phones get a smaller file.** For a `landing_image` wider than 1200 px, the answer may also carry
`img_attributes`: one line with `src`, `srcset`, `sizes` and `width`. Paste it as it is inside the
`<img>` tag, then add your own `alt`, `class` and `loading`:

```html
<img {img_attributes} alt="...">
```

- Change nothing in the line, `sizes` included, and add no `height` attribute. Phones then load the
  1200 px copy and wide screens load `public_url`.
- Then check whether the page's CSS gives the image a **width**:
  - It has a CSS width, such as `width: 100%; height: auto`, or a hero with `width: 100%; height: 400px;
    object-fit: cover`: nothing more is needed, whatever its height. Never add `width: auto` there.
  - It has a height or max-height (other than `auto`) and no CSS width, such as a logo with
    `height: 48px`: add `width: auto`, or the browser stretches it to the `width` in the line.
    `max-width` alone does not count as a width, so `img { max-width: 100% }` does not prevent this.
  - Its size came from a `width` attribute: set that width in the CSS with `height: auto`, even when it
    also had a `height` attribute. Only from a `height` attribute: set that height with `width: auto`.
- No `img_attributes` in the answer means there is no phone copy: write `src` with `public_url`.
  When the answer has `phone_copy`, its `reason` says why. An SVG or GIF never gets a copy. Either way
  the upload itself succeeded.
- In a CSS `background-image` or a block's image field, use `public_url`.

`attach_media` needs `content_edit`. Its refusals are in `refusals.md`, "Refusals and what they mean".
