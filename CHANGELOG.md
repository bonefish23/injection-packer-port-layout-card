# Changelog

## v0.6.6 (2026-12-08)
- **Step 2 material lines now match step 5** in `full-chat-prompt.md` and `gpt/instructions.md`: damp and seeping cracks get hydrophobic PU (hydrophilic only if the crack is always wet), running water gets hydrophobic PU with more accelerator. The old "single-component / two-component or catalyzed PU" wording is gone.
- **Ask the resin supplier:** all three prompts now tell the user to give their resin supplier the condition label, crack width and water flow, and ask which exact product and accelerator dose fit the job. The supplier's answer and TDS decide.
- `knowledge/products.json`: PU-2C now reads "hydrophobic PU with more accelerator" (code kept), and both PU entries say to ask the resin supplier.

## v0.6.5 (2026-12-06)
- **Material choice by where the water comes from** (R21): a distinct leaking crack gets PU to stop the water. Hydrophobic PU is the default (high expansion, low shrinkage, stable through wet and dry cycles). Hydrophilic PU is only for cracks that stay wet all the time, because it shrinks when it dries. With no distinct crack (damp area, honeycombing, many small leaks, soil behind the wall, rising damp), use acrylate gel. A leaking crack inside a wet area gets PU first, then acrylate gel. A dry structural crack gets epoxy. PU stops water but adds no strength. The AI gives one main choice, not a list.
- **TDS / SDS first** (R22): mix ratio, accelerator, gel time, pot life, pressure limits, cleaning and overnight parking follow the supplier's TDS, and the user must read the TDS and SDS before use. Added to the prompts, the pump tips page, PDF page 1, the READMEs and `products.json`.
- **Disclaimer**: every AI plan now ends with a fixed reference-only note: the plan is not an engineering design or a guarantee, must be checked on site, and the TDS and SDS apply where they differ. The same wording is on PDF page 1, in the READMEs and in `LICENSE-CONTENT.md`.
- Pump parking overnight: single-component PU only, and only if its TDS allows it.
- **Overhead spacing conflict fixed:** the prompts gave ceilings 8–12 in (default 10 in), but the count formula (length ÷ 6 + 1) and the self-check still forced 1 card (6 in), so the AI could respace a 10 in layout to 6 in. A 60 in crack would get 11 packers instead of 7. The AI now chooses one spacing S per scene (6 in on walls, wall base and M6; 8, 10 or 12 in overhead) and uses that same S to count, place and self-check. The card line now reads "EXACTLY 1 card, except on ceilings", with "Ceiling: BF-10, zigzag, 1.7 cards (1.3–2)".
- **Count no longer runs past the crack end:** rounding the count up and then stepping a fixed S could put the last packer beyond the end. Example: 61 in at S = 10 in gave 8 packers at 0–70 in, 9 in past the end. Packers are now spread evenly from one end of the line to the other, so the last one sits at the end.
- **Spacing range check:** allowed spacing is 4.8–7.2 in on walls, wall base and M6, and 8–12 in overhead. The count rule:
  - gaps = length ÷ S, rounded up, so the spacing never exceeds S;
  - if the spacing falls below the range, use one gap fewer, but only if that stays within it. Example: 28 in overhead at S = 12 in gives 3 gaps and 4 packers about 9.33 in apart, not 2 gaps of 14 in;
  - short lines, no longer than the upper limit, get 2 packers, one at each end;
  - if no count fits the range, which happens only on short lines, keep the rounded-up count.

  This result is final, and the self-check compares the drawing with it instead of recounting, so the AI does not keep respacing. The rule is in all four prompts, `products.json` and R17. A brute-force check over lengths 0.1–200 in found no spacing above the upper limit.
- **Card size and R16:** R16 said exact measurement within "3 cards (30 cm)". It now says 2 cards (12 in, 30 cm), the same as the prompts. The test scripts now use the 6 in card (152.4 mm, 6 in spacing, 4 in offset, exact zone 12 in), and `tests/README.md` says the corner pixels must be re-measured. The old reports stay as history.
- **M6 overhead:** removed "overhead (use BF-10)" from M6 `not_for` in `products.json`. M6 is an optional bonded-surface method overhead; BF-10 is the first choice.
- **Old S-10 exposure removed:** the follow-up message in `reference/README.md` still asked for 1.5–2 in pins ("half a card") coming straight out of the holes, and the GPT setup test expected 1.5–2 in. Both now say about 1.1 in (28 mm) showing, recessed groove at the hole mouth, tilted 45°, head up at the wall base.
- **Image paths in `products.json` fixed:** S-10, BF-10 and M6 now point to the real photos in `reference/products/`. Packers with no photo in the repository have `"image": null` and `"image_status": "no image yet"`; the old `images/packers/*.png` paths did not exist.
- **Photo use notice:** one notice (English and Chinese) now covers the product photos and the authorized site and packer-layout reference photos. They may be downloaded with the project for reading and reference, but they are excluded from MIT and CC BY 4.0 and may not be reused for other projects or commercial use without the rights holder's authorization. The text is in `LICENSE-CONTENT.md`, both READMEs and `reference/README.md`. The PDFs read it from `LICENSE-CONTENT.md`.
- **License scope corrected:** `card/output/*` is no longer all CC BY. The Letter and A4 PDFs are mixed content: page 5 contains the photos, while the other pages, the drawn panels F and G, the SVG, the crop-mark PDF and the preview are CC BY 4.0. The Adoration logo stays a trademark.
- **PDF now 6 pages:** page 5 has a faint Adoration logo on each of the 8 reference panels (same logo and opacity as the card, overlaid at build time; the repository JPG is unchanged) and a short photo notice at the bottom. New page 6: the full photo use notice. The page references on pages 1 and 3, in the READMEs and in the card spec were updated.
- **Overhead packer choice in the knowledge base:** BF-10 is the first choice overhead. Its locking coupler means no one has to keep holding the coupler. M6 is an optional bonded-surface method, not the first choice overhead. Added to the system prompt, the layout method (R17) and `products.json`.
- **README download and usage:** both READMEs now have a Download section: get the PDF with GitHub's Download raw file button, or get everything with Code → Download ZIP or `git clone`. The steps now include the full-prompt method (PDF pages 3–4 plus page 5 as photo 2) and the TDS/SDS and reference-only reminder.
- **Materials are third-party:** Adoration supplies the packers only, not injection resins. `products.json` no longer marks materials as TBD; they are generic types bought from a resin supplier. The AI names material types only and never calls a resin an Adoration product.

## v0.6.4 — 2026-12-06
- **Pressure rules corrected** (owner's field values):
  - surface packers (M6) and delicate structures under 1,000 psi;
  - other packers normally 3,000–6,000 psi;
  - at 7,000 psi, get ready to stop the pump.
  These replace "normal up to 3,000 psi, stop above 6,000 psi". Card line 4 now reads "3,000–6,000 psi, stop near 7,000 (M6 under 1,000)."
- **Hole-full sign:** when resin seeps out of the concrete around the hole (or out of the next packer), that hole is full; move to the next packer.
- **⚠️ Safety warning** in the AI plan, the pump tips page and the READMEs: high-pressure work for trained professionals only; watch for a burst hose (serious injury or death); resin in the eyes or injected through the skin is a medical emergency.
- **Unit format:** `psi` is lowercase, with a space after the number and a thousands comma ("3,000 psi"), never "PSI", "Psi" or "3000psi".
- **Zigzag geometry fixed:** with packers 4 in on each side of the crack, neighbours were already 8 in apart sideways, so "6 in between neighbours" could not hold. Spacing is now measured **along the crack**: each packer is 1 card further along than the previous one, on the opposite side. Zigzag neighbours are about 10 in apart in a straight line, same-side packers 12 in. The single row (wall base, M6) is unchanged. The card, all prompts, R5, the READMEs and `products.json` say so.
- **Conflicting rules unified:**
  - Rising damp: the single wall-base S-10 row (4 in up, 6 in apart, 45° down) injected with acrylate gel; curtain injection zone only if the whole wall is damp or leaks in many places. This replaces "acrylate gel curtain, not crack injection" in the condition list and R18.
  - Wall-floor joint: always a single row (an old table row in the layout method still said zigzag).
  - Fine and floor cracks: M6 only when dry or damp; seeping, dripping or running water gets drilled S-10 (epoxy paste does not bond to a wet surface). Card bullet: "Floor or fine crack, dry/damp: M6 on the crack (water: S-10)".
- **Privacy:** the review package had been built by copying the working folder, so it included the git-ignored test images (third-party, not for publishing), two of them with GPS coordinates. Packages are now built from the git index only. EXIF was also stripped from the four product photos.
- `products.json`: new `pressure_rules_psi` (range, prepare-to-stop value, hole-full sign, safety); S-10 and BF-10 get `working_psi` [3,000, 6,000].

## v0.6.3 — 2026-12-06
- Third 6 in test (wall base): spacing, row height and the 45° head-up angle were close, but the groove was drawn as a **raised ring**. Our old card drawing showed the groove as a black band wider than the shaft, which invited that.
- **Recessed groove:** card line 3 now reads "VISIBLE RECESSED GROOVE at the hole mouth (break-off point) … No raised ring, washer or flange." The card drawing shows the groove narrower than the steel on both sides, with an arrow, the label "RECESSED GROOVE AT HOLE MOUTH (BREAK-OFF POINT)" and a magnified groove detail.
- All prompts, the packer reference, `products.json` and R20 describe the groove as cut into the steel and never a raised ring, washer, collar, flange or rubber seal.
- New **image check** in every prompt: a missing or raised groove, a straight-out S-10, a long exposed shaft, a 2-card gap, a missing card or an added logo is a failure, and the AI must fix the image before answering.
- **Pump tips** (new `docs/pump-tips.md`, printed as page 2 of the Letter and A4 PDFs; the prompt moves to pages 3–4, the reference to page 5):
  - piston pumps for PU and epoxy are tested with cooking or motor oil, never water, and cleaned with acetone, xylene or lacquer thinner;
  - acrylic pumps are tested and cleaned with water;
  - for single-component PU over several days, park the pump by snapping the wand coupler onto a spare S-10 packer (up to about 2 days; never with epoxy, catalyzed PU or acrylate gel).
  The AI's plan now includes 2–4 lines of these tips for the material it recommends. Not on the card face: its text is for the AI and is full.
- A front photo of a head-up packer points UP in the image, not sideways. If the card sits on the packer line, packers go right beside it so the spacing stays 1 card. HOW TO USE: stick the card off the packer line (wall base: about 8 in up).

## v0.6.2 — 2026-12-06
- Second 6 in test (wall base): spacing (6 in) and row height (4 in) were right, and no packers went on the damp patch. But the S-10 stuck straight out of the wall with a long knurled body, the AI added a made-up logo, title banners and a product inset with invented sizes, and the card was missing from the result.
- **S-10 angle:** never 90°. At the wall base the hole is drilled 45° down toward the joint, so the packer leans out and up, nipple away from the floor (grout flows down by gravity). Card drawing redrawn as a wall-base section at 45°; card line 3 says "TILTED 45° HEAD UP (never straight out)". All prompts describe how a 45° packer looks in a front photo.
- **Exposure check inside the photo:** visible S-10 is about 1/4 of its height above the floor and 1/5 of the gap to the next packer.
- Never-draw list adds straight-out or knurled S-10, logos, banners and invented spec insets. Prompts say not to remove or crop the card.
- **No brand in the result:** contractors show the result to building owners, so the AI must not add any logo or brand name (Adoration included) to the image or the plan. The only logo is the faint watermark already on the card. Card line 3 ends "No caps, tubes, hoses or logos."
- **Product names in the written plan:** Adoration S-10 Zerk Injection Packer, Adoration BF-10 Button Head Injection Packer, Adoration M6 Surface Packer (`display_name` in `products.json`). "Button Head" is written as two words with no hyphen everywhere, matching common US supplier usage. The image stays brand-free and uses model codes only.
- Reference image: new row G (wall-base section, 45°) and H (real site close-up from photo 8). BF-10 drawing moved to the top right of the card.

## v0.6.1 — 2026-12-05
- First real test with the 6 in card (wall base with rising damp). The packer look was good, but:
  - packers were only about 0.55 card (3.3–3.6 in) apart;
  - a grid of packers was placed on the damp patch, where there is no crack;
  - the card was redrawn with garbled text;
  - the card was leaning on the floor, not stuck on the wall.
- Fixes:
  - All prompts now have a "Spacing: measure first, then draw" procedure: measure the card, count and list positions, place, then self-check (any two neighbours closer than 4/5 of a card means respace). They also have a "Where packers do not go" section.
  - Card text: "Spacing = EXACTLY 1 card width between neighbours, on the wall", "never on a damp patch", "change nothing else, not even this card", "Wall base / rising damp: one S-10 row".
  - Download page: "Stick it FLAT ON THE SAME WALL (not leaning on the floor)".
- M6 base plate is now the measured size: **1.8 × 1.5 in**, long side along the crack (was an estimate, a 1.5 in rounded square). Updated in the packer reference, all prompts, `products.json` (`base_plate_in`), the card drawing (base drawn to scale) and reference panel F (top view redrawn to scale).
- Project name is now **Injection Packer & Port Layout Card**, because many US contractors call packers "injection ports". All prompts say a port means one of the S-10, BF-10 or M6 packers, never a plastic surface port.
- Copyright holder: Adoration Concrete Solutions Technology USA Inc. README footer adds the website and business contact; these never go on the card.
- Card background: faint Adoration logo watermark (7 % grey, 110 mm, centered). All text, rulers and the gauge stay pure black on top; a simulated 450 px phone photo still reads cleanly. The logo is excluded from CC BY.
- Letter and A4 PDFs now have extra pages: the full prompt as copyable text (pages 2–3, read straight from `prompts/full-chat-prompt.md`) and the packer look reference (page 4). HOW TO USE on page 1 points to them. The crop-marked print file stays one page.
- Fixed leftovers from the 10 cm card: M6 `spacing_cards` 1.5 → 1 in `products.json`, and R19 in `docs/packer-layout-method.md`.

## v0.6.0 — 2026-12-05
- **Card is now 6 × 6 in (152.4 mm)**, up from 10 × 10 cm. One card = 6 in = the packer spacing; 2/3 card = 4 in (offset from the crack, wall-base row height). Bigger text, and a new prompt line on what the packers look like. Shoot from 16–20 in, card at least 1/4 of the frame.
- **S-10 drawn true to the product**: half the steel shaft is inside the concrete; the groove ring sits flush with the hole mouth (depth mark and break-off point); only about 1.1 in shows (R20). Card drawing, reference image and products.json updated.
- New `prompts/packer-reference.md`: the written packer reference (S-10, M6, BF-10), pasted into every prompt so the image model gets the exact look even without the reference image.
- Output renamed `card_100mm.svg` → `card_6in.svg`.

## v0.5.0 — 2026-12-05
- **M6 surface packer** for floor cracks (hangars, warehouses, garages) and fine cracks ≤ 0.3 mm (R19): no drilling, glued centered on the crack, single row 6 in apart, epoxy paste between packers, under 1,000 psi. Running water still gets drilled S-10.
- Card: "Wall S-10 · Floor/fine M6 · Ceiling BF-10 8–12″", "Look as drawn below", and an M6 drawing.
- Reference image: two new M6 panels (product photo, top-view drawing). Product data in `knowledge/products.json` 0.4.0.

## v0.4.0 — 2026-12-05
- The card now shows **what the packers look like**: side-view drawings of an installed S-10 and BF-10 in the bottom-right corner, and the text line "Silver, as drawn below". To make room, the crack gauge is narrower and the grey patch is gone.
- New `reference/packer-look-reference.jpg` (product photos and a real S-10 row) that users attach together with their photo, or that goes into a custom GPT's knowledge files. See `reference/README.md`.
- `prompts/full-chat-prompt.md`: the full rules as one message to paste into any AI chat app, sent with the site photo and the reference image. `gpt/` (custom GPT kit) is kept for reference only: OpenAI retires custom GPTs on 2026-12-11, and personal accounts can no longer create them. Product photos added in `reference/products/`.
- The system prompt has a detailed packer look spec and a "never draw" list.

## v0.3.0 — 2026-12-05
- The card and the system prompt now ask the AI to **label each area first** (crack, damp, seeping, running water, efflorescence, condensation), then draw packers. Condensation gets no packers; rising damp is routed to acrylate gel (R18).
- Material choice is tied to the condition label.

## v0.2.0 — 2026-12-05 (pre-release)
- 10 × 10 cm single-sided card with a removable waterproof sticker back. Corner squares, cm and inch rulers, a 0.1–3 mm crack gauge and an 18 % grey patch. Generator outputs Letter, A4 and crop-marked PDFs.
- v1 flow: photo in, layout image out, with a short written plan.
- Packers: S-10 for walls and floors, BF-10 for overhead work.
- Rules:
  - 6 in spacing with zigzag on walls;
  - single row along the wall-floor joint (R14);
  - 8–12 in zigzag overhead (R17);
  - existing packers are kept as-is (R15);
  - precise measurement only within 30 cm of the card (R16).
- Material logic: polyurethane, epoxy or acrylate gel. Pressure limits 3000 / 6000 / 1,000 psi.
- Test reports for photo 8 (wall base) and the ceiling (photo 7, W1).

## v0.1.0 — 2026-12-04
- Research notes on packer layout and curtain injection; first prompt and product-list drafts.
