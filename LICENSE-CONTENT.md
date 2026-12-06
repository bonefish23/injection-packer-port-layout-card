# Content license: CC BY 4.0

Copyright (c) 2026 Adoration Concrete Solutions Technology USA Inc.

The **original** non-code content of this repository is licensed under the
Creative Commons Attribution 4.0 International License (CC BY 4.0). That covers:
- the card design and the original drawings: `card/output/card_6in.svg`, `card/output/card_print_cropmarks.pdf`, `card/output/card_preview.png`, and the drawn panels F and G and the captions of `reference/packer-look-reference.jpg`
- the prompts (`prompts/*`)
- the documentation (`docs/*`, `README*.md`, `tests/**/RESULTS.md`)
- the data (`knowledge/*`)

Full legal text: https://creativecommons.org/licenses/by/4.0/legalcode

You may share and adapt this material for any purpose, including commercially, as long as you give appropriate credit and indicate if changes were made. If you publish a changed card, remove the Adoration logo watermark (set `LOGO_OPACITY = 0` in `card/generate_card.py`).

## Mixed content: the Letter and A4 PDFs
`card/output/card_letter.pdf` and `card/output/card_a4.pdf` contain both kinds of content:
- Pages 1–4 and 6 (card, how to use, pump tips, full prompt, notice) are original content under CC BY 4.0, except the Adoration logo.
- Page 5 (packer look reference) contains copies of the photos below. Those copies are **not** covered by CC BY 4.0. The drawn panels F and G on that page are.

## Not covered by the open licenses
- **Photos:**
  - the product photos in `reference/products/`;
  - the site and packer-layout reference photos used under authorization (`reference/products/s-10-wall-base-row-site.jpg` and the photo panels of `reference/packer-look-reference.jpg`);
  - copies of these photos in the collage `reference/packer-look-reference.jpg` and on page 5 of the Letter and A4 PDFs.

  See the photo use notice below.
- **The Adoration logo:** `card/assets/*` and the logo watermark printed on the card and on page 5 of the PDFs. It is a trademark, all rights reserved.
- **Product names, model codes and trademarks** mentioned in this repository.

The web reference photos listed in `docs/reference-photos.md` are referenced by link only and are not part of this repository.

<!-- photo-notice:start -->
## Photo use notice
The product photos in this project, and the site and packer-layout reference photos used under authorization, may be downloaded with this project for reading, learning and understanding this project.

These photos are not covered by this project's MIT or CC BY 4.0 open licenses. Downloading this project does not grant any separate license to use the photos. Except where applicable law allows, the photos may not be extracted, reproduced, adapted or redistributed for other projects, product pages, advertising, marketing or other independent commercial use without separate authorization from the respective rights holder.

Notes, technical labels and layout added by Adoration do not change the ownership of the original photos. The license for the code and for original text and drawings remains as stated in the respective license files.
<!-- photo-notice:end -->

<!-- photo-notice-zh:start -->
## 图片使用说明
本项目中的产品照片及获授权使用的施工现场、针头布置参考照片，可随本项目下载，供阅读、学习和理解本项目使用。

上述照片不适用本项目的 MIT 或 CC BY 4.0 开放许可。下载本项目不代表取得照片的另行使用许可。除适用法律允许的情形外，未经相应权利人另行授权，不得将照片提取、转载、改编或再分发，用于其他项目、商品页面、广告、营销或其他独立商业用途。

Adoration 添加的说明、技术标注及排版，不改变原照片的权利归属。代码及原创文字、图示的许可范围，仍以各自许可文件为准。
<!-- photo-notice-zh:end -->

**No warranty:** the layouts and recommendations, including what an AI generates from these prompts, are for reference only. They are not an engineering assessment or design. Verify on site, and read and follow the material supplier's TDS and SDS before use.
