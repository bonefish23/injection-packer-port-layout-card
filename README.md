# Injection Packer & Port Layout Card

A printable **6 × 6 in (152.4 mm) reference card** plus AI prompts.

Tape the card next to a concrete crack or leak and take a photo. Send the photo to an AI chat app that can edit images. It uses the card to work out the scale and returns **your photo with injection packers drawn in the right places**. It also suggests a material: polyurethane, epoxy or acrylate gel.

[中文说明 →](README.zh-CN.md)

![Card preview](card/output/card_preview.png)

## Download
You only need one PDF. Nothing to install.
1. Open [`card/output/card_letter.pdf`](card/output/card_letter.pdf) (US Letter) or [`card/output/card_a4.pdf`](card/output/card_a4.pdf) (A4).
2. Click the **Download raw file** button (the down arrow at the top right of the file view) and save the PDF.

Want everything (prompts, reference image, docs)? On the repository's main page, click **Code → Download ZIP** and unzip it. Or, with Git: `git clone` the repository.

## How it works
1. **Print** `card/output/card_letter.pdf` (US Letter) or `card/output/card_a4.pdf` (A4) at **100 % / Actual size**. The 100 mm bar on the page must measure exactly 100 mm. Removable waterproof sticker paper works best. Print only page 1 on sticker paper. Page 2 has pump tips (test run, first injection, cleaning, multi-day jobs; also in [`docs/pump-tips.md`](docs/pump-tips.md)), pages 3–4 the full prompt (copyable text), page 5 the packer look reference, and page 6 the photo use notice.
2. **Stick** the card flat on the same surface as the crack (not leaning on the floor), 2–6 in (5–15 cm) from it, after wiping that spot dry.
3. **Photograph** from 16–20 in (40–50 cm). The card should fill at least 1/4 of the frame.
4. **Send** the photo to an AI chat app that can edit images (for example ChatGPT or Gemini). The prompt is printed on the card, so no typing is needed.
5. **Best results** (recommended; the card only has room for the core rules):
   1. Open a new chat.
   2. Copy the full prompt from PDF pages 3–4 (or from [`prompts/full-chat-prompt.md`](prompts/full-chat-prompt.md)) and paste it in.
   3. Attach your photo as photo 1.
   4. Attach the packer look reference as photo 2: a screenshot of PDF page 5, or [`reference/packer-look-reference.jpg`](reference/packer-look-reference.jpg).
   5. Send.
6. **Read the result:** check the layout on site. Read the resin supplier's TDS and SDS before you inject. The AI result is for reference only.

## Layout rules (v0.6)
| Where | Packer | Spacing | Pattern |
|---|---|---|---|
| Wall crack | S-10 hammer-in | 6 in (1 card) along the crack | Zigzag, 4 in (2/3 card) each side of the crack, 45° holes (zigzag neighbours about 10 in apart in a straight line) |
| Floor crack, or fine crack (≤ 0.3 mm), dry or damp only (seeping or running water → S-10) | M6 surface packer (no drilling) | 6 in | Single row centered on the crack, epoxy paste between, < 1,000 psi |
| Wall–floor joint, or rising damp at the wall base | S-10 | 6 in | Single row on the wall, 4 in (2/3 card) above the floor |
| Ceiling / slab underside / beam | BF-10 button head | 8–12 in along the crack (default 10 in) | Zigzag, 4 in each side of the crack |
| Many leaks / masonry wall | — | 16 in grid with a center hole | Acrylate gel curtain injection |

Material choice:
- **Polyurethane**: active leaks.
- **Epoxy**: structural repair (does not expand; running water can wash it out).
- **Acrylate gel**: many leaks and curtain injection (not UV resistant).

Pressure: surface packers under 1,000 psi; other packers normally 3,000–6,000 psi; get ready to stop at 7,000 psi. The hole is full when resin seeps out of the concrete around it. ⚠️ High-pressure work, for trained professionals only: a burst hose, or resin in the eyes or injected through the skin, can cause serious injury or death.

Full rules and sources: [`docs/packer-layout-method.md`](docs/packer-layout-method.md).

## Repository layout
```
card/
  generate_card.py      builds every card file (needs Python 3 + Google Chrome)
  output/               ready-to-print PDFs, SVG, preview PNG
prompts/
  system-prompt.md      full instructions for a custom AI assistant
  card-prompt.md        the text printed on the card (kept in sync with the generator)
  full-chat-prompt.md   full prompt to paste into any AI chat, with the reference image
  image-prompts.md      prompts for illustration images
docs/
  packer-layout-method.md   layout and material rules (R1–R17), with sources
  card-spec.md              card geometry, material, photo instructions
  reference-photos.md       notes on reference photos (links only)
gpt/                    custom GPT kit (retired by OpenAI on 2026-12-11; kept for reference)
reference/
  README.md             how the AI learns what S-10 / BF-10 / M6 look like (card drawings, reference image)
knowledge/
  products.json         packers, materials, pumps, layout parameters
tests/
  photo8/, ceiling/     layout test scripts and reports (test images not included)
```

## Rebuild the card
```bash
python3 card/generate_card.py
```
If the prompt text no longer fits on the card, the script stops and prints an error.

## Status
v0.6.5, pre-release.
- The layout logic has been checked with synthetic card composites (see `tests/`).
- Three end-to-end tests in ChatGPT with the 6 in card (wall base): spacing, row height and no packers on the damp patch are now right. The S-10 angle (45°, head up) and the recessed groove were fixed in v0.6.2–v0.6.3; a retest is pending.
- The 6 in card has not yet been tested in print or as a sticker.

## Safety
The AI layout and plan are for reference only. They are not an engineering design or a guarantee. Verify them on site. For cracks in beams, columns or load-bearing slabs, have a licensed structural engineer review the plan first.

Adoration supplies the packers only, not injection resins. Buy resin from a resin supplier. Before use, read the material supplier's TDS (technical data sheet) and SDS (safety data sheet) and follow them. Where they differ from this project, the TDS and SDS apply: mix ratio, accelerator, gel time, pot life, pressure limits and cleaning. Injection is high-pressure work for trained professionals. Wear eye protection and chemical-resistant gloves.

## License
- Code (`card/generate_card.py`, `tests/**/*.py`): [MIT](LICENSE)
- Original card design and drawings, prompts, docs and data: [CC BY 4.0](LICENSE-CONTENT.md)
- **Photos are excluded from both open licenses:** the product photos and the authorized site and packer-layout reference photos in `reference/`, and their copies in the collage and on page 5 of the PDFs.
- The Letter and A4 PDFs are mixed content: page 5 contains these photos; the other pages are CC BY 4.0, except the Adoration logo.
- The Adoration logo is a trademark, all rights reserved.
- Copyright © 2026 Adoration Concrete Solutions Technology USA Inc.

Product names and model codes (S-10, M6, BF-10) are used to identify products. They are not covered by these licenses.

### Photo use notice
The product photos in this project, and the site and packer-layout reference photos used under authorization, may be downloaded with this project for reading, learning and understanding this project.

These photos are not covered by this project's MIT or CC BY 4.0 open licenses. Downloading this project does not grant any separate license to use the photos. Except where applicable law allows, the photos may not be extracted, reproduced, adapted or redistributed for other projects, product pages, advertising, marketing or other independent commercial use without separate authorization from the respective rights holder.

Notes, technical labels and layout added by Adoration do not change the ownership of the original photos. The license for the code and for original text and drawings remains as stated in the respective license files.

## Maintained by
Adoration Concrete Solutions Technology USA Inc.
- Website: https://shop.adoration-us.com
- Business contact: ericchew@adoration-us.com
