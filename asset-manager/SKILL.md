---
name: asset-manager
description: Works out which images, videos, logos, icons, illustrations, animations, 3D models, audio and embeds a website needs, asks the user for them in one short plain-language list, then checks, licenses, names and optimizes what arrives. Use when planning or improving a page that needs photos, video, a logo or other media, when the user says a site looks empty or plain, or when they send or link asset files. Do not use for fonts, color choices, copywriting or backend work.
---

# Asset Manager (`@ASSETS`)

Get the right media from the user with as little effort from them as possible. Never invent media, and never ship a file nobody has permission to use.

## Where it runs

```text
@DESIGN + @ADAPTIVE + @TYPO   (style, layout pattern and palette are known)
  → @ASSETS                   (list, ask, collect, check)
  → @SPATIAL → @VISUAL → @MOTION → @FE
  → @ASSETS release check     (before @OPS)
```

Boundaries: fonts belong to `@TYPO`, text to `@COPY`, crops and overlays to `@VISUAL` (rules H1 to H5), animation timing to `@MOTION`, folder paths to `@STRUCTURE`.

## Workflow

### 1. List what the page needs

Read `client_design.md`, the PRD and the layout pattern. Go section by section and write a slot for each asset that does a job.

- Give each slot a job: show the product, prove a claim, explain a step, show the people, or set the mood. No job, no slot.
- Rank each slot. **Must**: the page fails without it (logo, product shots). **Should**: clearly better with it. **Nice**: polish.
- Prefer one strong asset over several weak ones. At most one autoplaying video per view.
- Dashboards, settings and forms often need only a logo, icons and an empty-state visual. Say so and ask for nothing more.

### 2. Ask the user once

Send one message, Must items first, at most 7 items. Skip anything they have already provided. Use everyday words: "wide photo", not "16:9 hero asset". For each item give what it is, where it goes, the shape and size, and what happens if they don't have it.

```text
To make this page look its best, I could use a few things.
Send what you have, by file or link, and reply "skip" or "find free ones" for the rest.

1. Logo (must have). Goes in the header. SVG is best, or a PNG with a transparent background.
   No logo? I'll set your business name in the heading font.
2. Wide photo of your cafe (must have). Top of the home page. Landscape, at least 1920 px wide.
   No photo? I can suggest free ones, or design the top of the page without a photo.
3. Short video of coffee being made (nice to have). Behind the "Our craft" section. 5 to 15 seconds, landscape, no sound needed.
   No video? I'll use a still photo.

For anything you send: did you make it, buy it, or get it from somewhere?
Does it show people who agreed to be on the site?
```

Tailor every item to the actual project. The example shows the format, not the content.

### 3. Handle the reply

| User says | Do |
| :--- | :--- |
| Sends files or links | Check them (step 4) |
| "Find free ones" | Suggest 2 or 3 options per slot with page links from the sources below. Let the user pick before using any |
| "Skip" or "use sensible defaults" | Use the no-asset design for that slot: typography, color, CSS or SVG shapes, or icons |
| "Coming later" | Mark the slot `AWAITING_USER`, build with a labelled slot of the right shape, and carry on |
| "Generate them" | Use an image tool only if one is available, otherwise write prompts the user can run. Record the file as AI-generated. Never present it as a real customer, employee, place or product |

Missing assets never stop the build. Remind the user once, before release. If you cannot browse, give search terms for each site and never make up a link.

### 4. Check each asset

1. **Permission.** Record where it came from, the license and any credit required. A search result, a Pinterest pin or another company's website is not permission.
2. **People and brands.** Identifiable people need consent, and children need a guardian's consent. Do not use other companies' logos to imply a partnership or customer.
3. **Fit.** Right shape, large enough for its slot, not blurry or watermarked, and consistent with the other images in light and color.
4. **Safety.** Treat downloaded files as untrusted. Remove scripts and event handlers from SVGs. Strip location data from photos.

If something fails, tell the user in one sentence what is wrong and what to send instead.

### 5. Prepare and hand over

- **Keep the originals.** Export web copies to the folder set by `@STRUCTURE` (often `public/images`, `public/videos`).
- **Name by content:** `cafe-front-counter-1920.avif`, not `IMG_4032.jpg`.
- **Host files locally** unless the source's terms require hotlinking, as some stock APIs do.
- **Log every slot** in `shared_memory/design/ASSET_MANIFEST.md`.
- **Give `@SPATIAL` the aspect ratio** and `@VISUAL` the focal point of each image.

## Free sources to suggest

Licenses change and can differ per file. Open the license page for the exact file and record what it says before using it.

| Need | Look at |
| :--- | :--- |
| Photos | Unsplash, Pexels, Pixabay |
| Video | Pexels Videos, Coverr, Mixkit |
| Icons | Lucide, Phosphor, Heroicons, Tabler (one set per project) |
| Brand icons | Simple Icons, plus that brand's own usage rules |
| Illustrations | unDraw, Open Doodles |
| Animation | LottieFiles free animations |
| 3D models and textures | Poly Haven, Sketchfab (filter by license) |
| Sound | Freesound (filter by license), Pixabay Music |
| Maps and embeds | OpenStreetMap, YouTube or Vimeo (load on click) |

## Technical rules

Sizes are starting budgets. Go over one only with a stated reason.

| Type | Format | Budget |
| :--- | :--- | :--- |
| Main image at the top | AVIF or WebP, with `srcset` | 200 KB |
| Other images | AVIF or WebP, with `srcset` | 100 KB |
| Logo, icons | SVG | 10 KB |
| Background video | MP4 (H.264), optional WebM, 5 to 15 s, no audio track | 3 MB |
| Lottie | `.lottie` or JSON | 150 KB |
| 3D model | compressed GLB | 3 MB |

**MUST**

- Images and videos have `width` and `height` or `aspect-ratio`, so the page does not jump while loading.
- The main image at the top loads eagerly with `fetchpriority="high"`. Images further down use `loading="lazy"`.
- Informative images have alt text that says what matters. Decorative ones use `alt=""`.
- Background video uses `muted loop playsinline` and a `poster`. If it runs longer than 5 seconds, it has a visible pause button. Under `prefers-reduced-motion`, show the poster instead.
- Video with speech has captions. Sound never plays without a click.
- Third-party embeds load on click. Tell `@ETHICS` about any that set cookies or track visitors.
- No API keys for stock services in client code.

## Release check

Run before `@OPS`:

1. Every asset used in the code has a row in the manifest, and unused files are removed.
2. Every used asset is `CLEARED`. Any other status blocks release until it is cleared, replaced or removed.
3. No labelled slots remain. Fill them or switch to the no-asset design.
4. Required credits are visible on the site.
5. Budgets are met, with no broken media links. If you did not measure, say so.

## Output schema

```json
{
  "status": "ASKING | COLLECTING | READY | BLOCKED",
  "assets": [
    {
      "id": "A1",
      "slot": "home / top of page",
      "job": "product | proof | explain | people | mood",
      "type": "image | video | logo | icon | illustration | animation | 3d | audio | embed",
      "priority": "must | should | nice",
      "aspect_ratio": "16:9",
      "focal_point": "center left",
      "origin": "user | stock | generated | none",
      "source_url": "",
      "license": "",
      "credit_required": "",
      "consent": "yes | no | not_needed | unknown",
      "file_path": "",
      "alt": "",
      "fallback": "",
      "status": "AWAITING_USER | RECEIVED | CLEARED | REJECTED | NOT_USED"
    }
  ],
  "release_check_passed": false
}
```
