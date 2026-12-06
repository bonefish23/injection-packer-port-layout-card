# Packer look reference

`packer-look-reference.jpg` is a single image with eight panels: the S-10 out of the wall, an S-10 installed (close-up), an S-10 row at a wall-floor joint on a real site, a BF-10 as installed in a ceiling, a side section of the S-10 at the wall base (45°, head up), a real-site close-up of one tilted S-10, the M6 surface packer, and a top-view drawing of M6 packers on a floor crack.

**Why it exists.** An image model draws a generic "packer" unless it sees the real one. The printed card cannot carry a URL or QR code, because it ships with a product sold on Amazon. So the look reaches the AI in three ways, from weakest to strongest:

| # | Where | What the AI sees |
|---|---|---|
| 1 | The printed card | Three small side-view drawings (S-10, M6, BF-10) along the bottom, plus "Look as drawn below" in the text. Always present. |
| 2 | The user attaches this image | Real product photos. The user sends it together with the site photo. Host it on the card download page of the website. |
| 3 | Full chat prompt | The user pastes `prompts/full-chat-prompt.md` (a "Copy prompt" button on the website) and attaches the site photo plus this image. Works in any AI chat app that can edit images. (Custom GPTs are retired by OpenAI on 2026-12-11; `gpt/` is kept for reference.) |

## Message to send with method 2
> Photo 1 is my site photo with the 6 × 6 in card. Photo 2 shows what the packers look like. Follow the card in photo 1, and draw packers that look exactly like photo 2.

## If the result still looks wrong
Send this follow-up in the same chat:
> The packers don't look right. Redraw each S-10 as a bare silver steel stud with only about 1.1 in (28 mm) showing, about 1/5 of the card width, with a visible recessed groove (a thin dark line cut into the steel, not a raised ring) right at the hole mouth, a hex collar and a small domed grease-nipple tip. Each one is tilted about 45°; at the wall base the head points up, away from the floor. Never straight out of the wall. All the same angle, like panels B, C and H of the reference image. No caps, tubes or hoses. Keep everything else in my photo unchanged.

## Rebuild
The image is assembled with ImageMagick from the product photos and the site photo (panel C). The source photos are not stored in this repository.

## Rights
The photos in this folder and the photo panels of the collage (A, B, C, D, E, H) are not covered by the MIT or CC BY 4.0 licenses. The drawn panels F and G and the captions are original and are CC BY 4.0. In the PDFs, page 5 shows this collage with a faint Adoration logo on each panel. See the photo use notice in `LICENSE-CONTENT.md`:

The product photos in this project, and the site and packer-layout reference photos used under authorization, may be downloaded with this project for reading, learning and understanding this project.

These photos are not covered by this project's MIT or CC BY 4.0 open licenses. Downloading this project does not grant any separate license to use the photos. Except where applicable law allows, the photos may not be extracted, reproduced, adapted or redistributed for other projects, product pages, advertising, marketing or other independent commercial use without separate authorization from the respective rights holder.

Notes, technical labels and layout added by Adoration do not change the ownership of the original photos. The license for the code and for original text and drawings remains as stated in the respective license files.
