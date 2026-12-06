# Card prompt text (v0.6.5, 6 × 6 in card, front side only)

The printed text matches `card/generate_card.py`. It is about 800 characters, set at 4.0–4.5 mm bold in a 131 × 88 mm text area.

---

## Printed text

> **AI: THIS CARD IS 6 × 6 in (15.2 cm). USE IT FOR SCALE.**
> 1) First label each area: crack · damp · seeping · running water · efflorescence · rising damp · condensation (no packers).
> 2) Then edit this photo; change nothing else, not even this card. Packers go only on cracks and joints, never on a damp patch. Spacing ALONG the crack: EXACTLY 1 card, except on ceilings:
> • Wall crack: S-10, zigzag, 2/3 card each side of the crack
> • Wall base / rising damp: one S-10 row, 2/3 card up
> • Floor or fine crack, dry/damp: M6 on the crack (water: S-10)
> • Ceiling: BF-10, zigzag, 1.7 cards (1.3–2) · Number from lowest
> 3) Match the drawings. S-10: silver, 1 in exposed, VISIBLE RECESSED GROOVE at the hole mouth, 45° HEAD UP at wall base, no raised ring. M6: black base. BF-10: flat head down. No hoses or logos.
> 4) Running/seeping → PU · dry structural → epoxy · rising damp/many leaks → acrylate gel. 3,000–6,000 psi; stop at 7,000; M6 < 1,000.
>
> Along the bottom: side-view drawings of an installed **S-10** (wall-base section at 45°, head up; sleeve and lower shaft dashed inside the hole; recessed groove at the hole mouth with an arrow, the label "RECESSED GROOVE AT HOLE MOUTH (BREAK-OFF POINT)" and a magnified groove detail; about 1 in showing), **M6** (glued on a floor) and **BF-10** (hanging from a ceiling).

---

## Design notes
- **Card = 6 in = the packer spacing** (v0.6): "1 card apart" is the main rule. The offset from the crack and the wall-base height are 2/3 card (4 in), and the overhead spacing is 1.3–2 cards. The AI can measure against the card directly, without converting units.
- **"Change nothing else"**: stops the image model from redrawing the wall, pipes or people. This is the most common failure, as the reference-photo analysis points out.
- **Number from the lowest point**: the numbers double as the injection order.
- **Packer look (line 3 + drawings)**: an image model has never seen an S-10, so the card spells out the look. Only about 1 in shows, with the recessed groove at the hole mouth and the sleeve hidden. The full written reference is in `packer-reference.md` and is pasted into every prompt.
- **S-10 recessed groove**: a narrow groove cut into the steel, halfway along the shaft. Installed, it is flush with the hole mouth: it marks the drilling depth and is the break-off point. It is drawn narrower than the steel on both sides, because image models otherwise draw a raised ring or washer.
- **Left out because there is no room**: the hole-full sign, the safety warning, cement hole fill, curtain grid, structural disclaimer. These are in the full prompt (`full-chat-prompt.md`).

## History
- v0.6.5: line 2 now says "EXACTLY 1 card, except on ceilings" and the ceiling line "1.7 cards (1.3–2)", so the 1-card rule no longer contradicts the overhead spacing. Also: The full prompts now choose PU (hydrophobic by default, hydrophilic only if always wet) or acrylate gel by where the water comes from, send the user to the supplier's TDS and SDS, and end every plan with a reference-only disclaimer. Page 1 of the PDF says the same.
- v0.6.4: pressure corrected to 3,000–6,000 psi with a stop at 7,000 (M6 < 1,000). Spacing is now measured ALONG the crack, so a zigzag (2/3 card each side) no longer contradicts 1-card spacing. Fine cracks that are seeping or running water get S-10, not M6; rising damp is the single wall-base row with acrylate gel. Line 3 dropped "rubber sleeve hidden" (the drawing shows it) to make room.
- v0.6.3: the third test drew the groove as a raised ring (our old card drawing showed it as a black band wider than the shaft). Line 3 now says "VISIBLE RECESSED GROOVE at the hole mouth" and "No raised ring, washer or flange"; the drawing shows the groove narrower than the steel, with an arrow, label and magnified detail.
- v0.6.2: the second 6 in test got the spacing and row height right, but drew the S-10 sticking straight out of the wall with a long knurled body, added a made-up logo and spec insets, and dropped the card. The card drawing now shows the S-10 in a wall-base section at 45°, head up, and line 3 says "TILTED 45° HEAD UP (never straight out)".
- v0.6.1: the first 6 in test (wall base with rising damp) drew packers only about half a card apart, put a grid of packers on the damp patch with no crack, and redrew the card. The card now says "EXACTLY 1 card width between neighbours", "never on a damp patch" and "not even this card". The full prompts got a measure-count-place-check procedure.
- v0.4: added packer drawings, because the first real test drew packers that did not look like an S-10.
- v0.5: added the M6 surface packer.
- v0.6: the card grew from 10 × 10 cm to 6 × 6 in. That leaves room for the packer-look line and bigger text.

## Open items
- Should the card carry the brand (Adoration S-10 / BF-10) or only the model codes? The current draft uses model codes only.
- Should a Chinese or Spanish version be printed?
