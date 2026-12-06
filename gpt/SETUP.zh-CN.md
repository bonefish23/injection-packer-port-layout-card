# 自定义 GPT 搭建清单（已停用，仅供参考）

> ⚠️ **2026-12-05 起不再适用。** OpenAI 宣布：
> - 个人账户（Free / Go / Plus / Pro）已经不能新建或发布自定义 GPT；
> - 自定义 GPT 将于 **2026-12-11** 退役，部分 Enterprise 工作区可以延期；
> - 后续由 Plugins 替代，但个人账户目前不能通过链接把 Plugin 分享给其他用户。
>
> 替代方案：`prompts/full-chat-prompt.md`（复制粘贴的完整提示词）+ `reference/packer-look-reference.jpg`，在任何能改图的 AI 聊天应用里都能用。本文件保留，供有 Enterprise 工作区的人参考。

一共约 15 分钟。下文的文件路径都是指本仓库里的文件。

## 1. 新建
1. 打开 chatgpt.com → 左侧 **GPTs** → 右上角 **+ Create**。
2. 不用左边的 **Create**（对话式创建），切到 **Configure** 标签，手动填。

## 2. 填写各栏

| 栏 | 填什么 |
|---|---|
| 头像 | 点圆圈上传 logo 或 S-10 产品图（可选） |
| **Name** | `Injection Packer Layout Visualizer` |
| **Description** | `Photograph a concrete crack or leak with the 6 × 6 in card. Get your photo back with injection packers laid out, plus material and pressure advice.` |
| **Instructions** | 打开 `gpt/instructions.md`，**全文复制粘贴**（约 5,600 字符，上限 8,000） |
| **Conversation starters** | 见下面第 3 节 |
| **Knowledge** | 上传第 4 节列出的 8 个文件 |
| **Recommended model** | 选能生图、看图能力最强的模型（可以不选） |
| **Capabilities** | ✅ **Image Generation**（必须）；✅ **Code Interpreter & Data Analysis**（建议，方便它打开知识文件里的图片）；❌ **Web Search**（关掉，避免它去网上找别的牌子的针头图） |
| Actions | 不用 |

## 3. Conversation starters（对话开场按钮）
- `Here is my photo with the card. Lay out the packers.`
- `Wall-floor joint is leaking — photo with card attached.`
- `Ceiling crack with water — photo with card attached.`
- `这是贴了卡片的照片，请帮我布置注浆针头。`

## 4. Knowledge（知识文件，共 8 个）
| 文件 | 作用 |
|---|---|
| `reference/packer-look-reference.jpg` | 四格外观参考图（最重要） |
| `reference/products/s-10-product.jpg` | S-10 产品图 |
| `reference/products/s-10-installed.jpg` | S-10 装好后的近景 |
| `reference/products/s-10-wall-base-row-site.jpg` | 照片 8：墙脚一排 S-10 的实景 |
| `reference/products/bf-10-product-as-installed.jpg` | BF-10，按装在天花板上的方向（按钮头朝下） |
| `prompts/system-prompt.md` | 完整规则（Instructions 是它的精简版） |
| `docs/packer-layout-method.md` | 布置规则 R1–R18 和施工方法 |
| `knowledge/products.json` | 型号、材料、压力、布置参数 |

## 5. 保存和分享
右上角 **Create / Update** → 选择分享范围：
- **Only me**：先自己测试，建议从这个开始。
- **Anyone with the link**：测试通过后，把链接放到网站下载页和博客文章里。
- **GPT Store**：公开后可以在 ChatGPT 里按名字搜到。需要先在 Builder profile 里验证域名或填写名称。

⚠️ 亚马逊随货卡片和包装上不要印这个链接。链接只放网站和博客。

## 6. 测试（发布前必做）
1. **外观知识测试**：问它 `Describe the S-10 packer as installed, based on your reference images.`
   - 应该答出：银色钢杆、六角、黄油嘴、外露约 1.1 in（28 mm）、孔口处有一圈凹进去的浅槽（不是凸起的圈）、斜 45°（墙脚处头朝上）、黑色胶套在孔里。
   - 如果答不出，说明它没读到知识里的图片。这时把 `packer-look-reference.jpg` 直接拖进对话，和现场照片一起发，这个办法一定有效。
2. **墙脚测试**：发照片 8 一类的墙脚照片（贴卡片）。检查以下几点：
   - 先写状况标签，再出图。
   - 单排，离地 4 in（2/3 张卡），间距 6 in（1 张卡）。
   - 针头像参考图，互相平行。
   - 原照片其他地方没有被改动。
3. **墙面裂缝测试**：检查是否 zigzag 交错，离缝 4 in（2/3 张卡宽）。
4. **天花板测试**：检查是否用 BF-10，间距 8–12 in，按钮头朝下。
5. **结露测试**：发一张只有均匀水珠的照片。它应该说"不是渗漏，不布置针头"。

把出问题的截图发给我，我来改 `gpt/instructions.md`。改完之后，在 Configure 里重新粘贴，再点 **Update**。

## 说明
- 上传到知识里的图片，GPT 能读取和描述，但 **生图时不一定会严格照着画**。所以 Instructions 里也写了详细的文字描述。效果还不够像时，最稳的办法是让用户把参考图和现场照片一起发。
- Instructions 和 `prompts/system-prompt.md` 改规则时要同步修改。
