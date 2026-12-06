# Tests

These tests simulate the card in real site photos:
1. Composite the card onto a photo in perspective.
2. Use the card's corners as a homography: wall or ceiling millimetres ↔ image pixels.
3. Place packers by the rules in `prompts/system-prompt.md` and draw them onto the photo.

The test images are **not included**. Photo 8 is the project owner's own site photo; a copy appears in `reference/packer-look-reference.jpg` (panel C). The other test photos are third-party.
Run the scripts on your own photos and adjust the card-corner and crack coordinates at the top of each script.

| Test | Script | Report |
|---|---|---|
| Wall base, existing packer row (photo 8) | `photo8/layout_overlay.py` | `photo8/RESULTS.md` |
| Ceiling / BF-10 (photo 7 survey; slab underside W1) | `ceiling/run_ceiling_test.py` | `ceiling/RESULTS.md` |

Not yet covered: an end-to-end test in ChatGPT or another image-generation app.

Note: the reports (`RESULTS.md`) were made with the earlier 10 × 10 cm card (v0.2–v0.5) and are kept as history. The scripts now use the 6 × 6 in card (`CARD = 152.4` mm, 6 in spacing, 4 in offset, exact zone 2 cards = 12 in). The card-corner pixel coordinates at the top of each script were measured on the old test images: re-measure them on your own photo. The scripts do not yet apply the end-to-end count rule (step 2 of the spacing block in the prompts); they step a fixed spacing along the crack.
