---
name: "wechat-post-layout"
description: "把一篇 Markdown 长文排成微信公众号可直接粘贴的 HTML：正文全内联样式、677px 版心、顶部一键复制、图片带图注与授权署名、缺图留虚线占位。当用户要把文章发公众号、需要微信排版、要一个「复制正文」的 HTML，或把 essay 底稿变成公众号成品时使用。"
---

# 公众号排版

公众号编辑器不吃 CSS。它只认贴在每个标签上的 `style`。这个技能把一篇 Markdown 长文变成一张 677px 宽的粘贴版：浏览器里打开，点「复制正文」，到公众号编辑器按 ⌘V，版式跟着文字一起过去。

## 产出

- `wechat/<slug>.html`：单文件。Chrome 打开，顶部「复制正文」；底部素材表不参与复制。
- `wechat/<slug>-附录.md`（可选）：图板计划、来源账本、与底稿的差异，不进正文。
- 如果 `wechat/` 里有 `README.md`，加一行：文件、标题、底稿、图。

## 一条硬规矩

复制的是 `#article` 的 `innerHTML`，不是整页。工具栏、按钮、素材表都在 `#article` 外面。正文里不能有 `<style>`、`class=`、`id=`、`<script>`；每个标签自己带 `style`。微信会把 style 块、class 和外链一起洗掉，只留下内联样式。默认不在正文放 `<a>`；老板明确要求给原文标题挂超链接时照做（正文保留 `<a>`，页脚素材表保留同一链接作为回退）。

## 微信编辑器的六个约束

1. **只认内联样式。** 不要写 `<style>`，不要用 class 或 id 选择器，不要把 CSS 放在 `<head>` 里指望它跟着复制过去。字号、行高、颜色、边距，全部写在标签的 `style` 上。
2. **版心 677px。** 预览按 677px 排，和公众号编辑器一致。外层 860px 只是桌面留白，不进正文。
3. **正文默认不放外链。** 公众号对正文外链有限制，粘过去也可能被洗掉。文件页、授权、素材来源放页脚；正文只留文字、图、图注。老板明确要求给原文标题挂链接时照做，并接受编辑器可能洗掉。
4. **图片要绝对 https、base64 内嵌，或者留占位。** 相对路径粘过去是破图；有公开 https 原图时优先用外链（微信可能自动上传，也可能不）；没有外链或要让复制时连图一起带走，可把本地档案图压成 base64 内嵌预览，粘贴后若图空，再从素材库补传原图。公司截图先用虚线占位；用户提供的截图可先 base64 内嵌预览，发布前仍要从素材库补传原图。
5. **表格、代码块、flex/grid 不可靠。** 正文默认只放段落、标题、图片、粗体。老板要求清单一目了然时，可把清单排在正文的全内联样式两栏 12px 小表格里（仍在 `#article` 内，贴后检查样式）；素材表放页脚，反正不复制。
6. **字体交给微信。** 正文别设 `font-family`。页面壳上的字体只影响预览，粘过去会被编辑器的字体覆盖。

## 版式令牌

| 用途 | 标签与样式 |
|---|---|
| 正文段 | `<p style="margin:0 0 1.4em;font-size:14px;line-height:1.5;color:#000000;letter-spacing:0.2px;text-align:justify;">` |
| 论点句 | `<strong style="font-weight:600;">` |
| 小节标题 | `<h2 style="margin:38px 0 14px;padding-bottom:10px;border-bottom:1px solid #000000;font-size:16px;line-height:1.5;font-weight:600;color:#000000;letter-spacing:0.5px;">` |
| 图片 | `<img style="width:100%;display:block;margin:0 0 6px;">` |
| 图注 | `<p style="margin:0 0 4px;font-size:12px;line-height:1.5;color:#6B6B6B;letter-spacing:0.2px;">` |
| 署名 | `<p style="margin:0 0 12px;font-size:11px;line-height:1.5;color:#999999;letter-spacing:0.2px;">` |
| 缺图占位 | `<p style="margin:0 0 1.4em;padding:26px 18px;border:1px dashed #D8D2C4;text-align:center;font-size:12px;line-height:1.7;color:#A39A8A;letter-spacing:0.2px;">` |
| 关键句/结尾 | `<p style="margin:0 0 1.6em;font-size:15px;line-height:1.6;color:#000000;letter-spacing:0.3px;font-weight:600;text-align:left;">` |
| 引文段（独立成段） | `<p style="margin:0 0 1.4em;padding:8px 0 8px 14px;border-left:3px solid #C9C2B2;font-size:14px;line-height:1.6;color:#000000;letter-spacing:0.2px;text-align:justify;">` |

页面壳（不参与复制）：纸色 `#F3F0EA`，正文白底，边框 `#E5E1D8`，强调色 `#B55239`。

## 从 Markdown 到 HTML

| 底稿 | 粘贴版 |
|---|---|
| front matter 的 `title` | 工具栏 `<h1>` + 公众号标题字段；正文不重复 |
| `dek` | 工具栏摘要 + 公众号摘要字段 |
| `## 有观点的小节标题（2–3 句）` | 小节标题块；黑色分割线在标题下 |
| 段落 | 正文段块 |
| `**一句**` | `<strong style="font-weight:600;">一句</strong>`，只包那一句 |
| 图片 + 图注 + 授权 | 图片块 + 图注 + 署名 |
| 缺图 | 虚线占位 + 图注；发布前替换，或连图注删掉 |
| 短论点 / 结尾 | 关键句块，一节最多一处 |
| `> 诗句` + `> ——作者《诗题》` | 居中诗句块 + 居中署名（11px #999999），题诗不编号 |
| `> 引文`（没有「——」署名行的引用块） | 引文独立段：左侧 3px 竖线 #C9C2B2，14px/1.6，不塞进叙述段 |
| 列表 | 改写成散文；公众号正文不放清单 |
| 链接 | 从正文删掉；文件页放页脚素材表 |
| 表格 / 代码块 | 不进正文；页脚或附录 |
| `---`（小节标题下） | 不单独输出；由小节标题的 `border-bottom` 黑线承担 |

## 正文块

```html
<!-- 段落 -->
<p style="margin:0 0 1.4em;font-size:14px;line-height:1.5;color:#000000;letter-spacing:0.2px;text-align:justify;">……</p>

<!-- 论点句：只包住那一句 -->
<strong style="font-weight:600;">……</strong>

<!-- 小节标题：有观点的主旨句；黑色分割线在标题下 -->
<h2 style="margin:38px 0 14px;padding-bottom:10px;border-bottom:1px solid #000000;font-size:16px;line-height:1.5;font-weight:600;color:#000000;letter-spacing:0.5px;">……</h2>
<!-- 标题下不再另起提要 -->
<p style="margin:0 0 1.4em;font-size:14px;line-height:1.5;color:#000000;letter-spacing:0.2px;text-align:justify;font-weight:600;">……</p>

<!-- 图片：src 用 1280px 缩略图，alt 写描述 -->
<img src="https://…/1280px-….jpg" alt="……" style="width:100%;display:block;margin:0 0 6px;">
<p style="margin:0 0 4px;font-size:12px;line-height:1.5;color:#6B6B6B;letter-spacing:0.2px;">图 1 — 谁、何时、何地，一句现在时。</p>
<p style="margin:0 0 12px;font-size:11px;line-height:1.5;color:#999999;letter-spacing:0.2px;">图：作者 / 馆藏，授权。</p>

<!-- 缺图占位：采集不到就连图注一起删掉 -->
<p style="margin:0 0 1.4em;padding:26px 18px;border:1px dashed #D8D2C4;text-align:center;font-size:12px;line-height:1.7;color:#A39A8A;letter-spacing:0.2px;">［此处待插入：图片说明］</p>

<!-- 引文：独立成段，左侧 3px 竖线；中译在前、外文原文括注在后 -->
<p style="margin:0 0 1.4em;padding:8px 0 8px 14px;border-left:3px solid #C9C2B2;font-size:14px;line-height:1.6;color:#000000;letter-spacing:0.2px;text-align:justify;">「……」（"……."）</p>

<!-- 关键句 / 结尾：短，独立成段 -->
<p style="margin:0 0 1.6em;font-size:15px;line-height:1.6;color:#000000;letter-spacing:0.3px;font-weight:600;text-align:left;">……</p>
```

## 工作流

0. 收输入：底稿、图板计划、授权账本、标题、摘要、作者、slug。
1. 切正文：去掉 front matter、标题、图板表、来源账本；公众号正文只留 essay。
2. 建工具栏：标题、摘要、作者、字数、复制按钮。标题和摘要同时记下来，粘贴后填进公众号字段。
3. 排正文：按块映射；小节标题本身就是主旨句，进 h2，标题下黑线由 h2 承担，不再另起提要；论点句加粗；图放在它服务的那一段后面，图与正文贴紧；图注 12px，署名 11px；缺图用虚线占位。
4. 建页脚：素材表（编号、图注、文件页、作者、授权）、封面建议、图片顺序、占位说明。页脚不参与复制。
5. 装脚本：复制 `#article` 的 `innerHTML`，`text/html` + `text/plain`，失败时自动全选。
6. Chrome 验证：打开、点复制、粘到空白 contenteditable 或公众号编辑器；确认工具栏和页脚没进去，样式还在，图没破。
7. 手机预览：行距、段距、图片宽度；封面按 2.35:1 和 1:1 各看一次。

## 模板与复制脚本

复制 `assets/template.html`，替换 `{{TITLE}}`、`{{DEK}}`、`{{AUTHOR}}`、`{{WORDS}}`、`{{BODY}}`、`{{CREDITS}}`。脚本已经装好：

```js
async function copyArticle() {
  const article = document.getElementById('article');
  const status = document.getElementById('status');
  const html = article.innerHTML;
  const text = article.innerText;
  try {
    await navigator.clipboard.write([new ClipboardItem({
      'text/html': new Blob([html], {type: 'text/html'}),
      'text/plain': new Blob([text], {type: 'text/plain'})
    })]);
    status.textContent = '已复制，去公众号编辑器粘贴';
  } catch (e) {
    const range = document.createRange();
    range.selectNodeContents(article);
    const sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
    try {
      document.execCommand('copy');
      status.textContent = '已选中并复制；如失败请手动全选';
    } catch (e2) {
      status.textContent = '请手动全选正文复制';
    }
  }
}
```

`navigator.clipboard` 在 `file://` 下可能不可用；脚本的 try/catch 会退回到全选 + `document.execCommand('copy')`。再不行，按页面提示在正文区域 ⌘A、⌘C。

## 图片

- 档案图用 Wikimedia 的 1280px 缩略图（`/thumb/…/1280px-….jpg`），不要用原图（太大）或文件页（不是图片）。
- 公司截图、本地图：正文里放虚线占位；粘贴后从素材库上传，再把占位换成图片。采集不到就连图注一起删，别留方块。本地档案图要让「复制正文」连图一起带走时，用 base64 内嵌压缩预览图（见下）。
- 用户提供的截图：默认原样使用，不裁剪、不修图；预览可先 base64 内嵌，粘贴后若图空，用原图从素材库补传。署名写「用户提供」，不要把截图裁成局部再冒充完整界面。
- 图注 12px，署名 11px；CC BY / CC BY-SA 的署名不能删。CC BY-SA 还要求改编同协议共享。
- **按原图放，不调色。** 底稿给什么图就内嵌什么图，不擅自调亮、调色（2026-12-20 老板：「图片调整得太凉了，按原图放」）。长边超过 2000px 才缩，原图不足 2000px（如 1595×1600 的书封）不放大，账本记明尺寸。
- **书封、商品图等版权图作评论配图。** 图注写书名、作者/绘者、年代；署名写「图：…… © 作者 / 出版方」；页脚素材表写版权归属与「按评论配图引用并署名，不作商业授权」，不写公有领域。来源链接（含 Amazon 联盟链接如 `exec/obidos/ASIN/…` 或 `dp/<ASIN>`）不进正文，记在页脚该图行与底稿图片账本。
- **加图、删图、换图、换位都要整套同步。** 图号按正文出现顺序重排：正文 `alt` 与图注、图下署名（CREDITS）、页脚素材表各行、封面建议、页脚导语里的「N 张图」，以及底稿图注、事实卡「作品 / 年代 / 馆藏」「图片与许可」和图板表一起改。改图号后，内嵌 base64 预览也要按新图号重新对应（如构建脚本按 `%d.jpg` 取名时，先换好预览文件再重跑），并逐张重算 md5；不再用的旧图从正文、图板表与素材表移除，可留档在 `wechat/plates/` 但不得继续算进图数。
- 图要紧贴正文：图前不留空段，图的上边距为 0；图注紧接图（下边距 4px），署名下边距 12px。**老板 2026-12-17 明确要求图注后另起一行：在图注（及署名，如有）后加一个 20px 空的段落`<p style="font-size:0;line-height:20px;margin:0;">&nbsp;</p>`，再起正文；没有署名的图（如用户提供的文章配图）也在图注后加。** 其它位置不要用空段落制造间距。
- 封面单独选：主体在画面中间偏下，2.35:1 和 1:1 两种裁法都留得住。
- 本地图放 `plates-<slug>/`，编号与正文一致；正文 `<img src>` 用公开 https 外链、base64 内嵌或占位，不用相对路径或 `file://`（粘到公众号全是破图）。有公开 https 原图（Wikimedia Commons、期刊/出版社页面等）时优先用外链，粘进公众号编辑器后通常会自动上传；没有外链、或要让离线预览也带图时，把图压到长边 1600–2000px、JPEG 质量 72–80，写成 `<img src="data:image/jpeg;base64,…">`。无论哪种，页脚都写明失败时从 `wechat/plates/` 上传原图替换。

## 发布前检查

1. Chrome 打开，版心 677px，图片正常或占位可见。
2. 点「复制正文」，状态变成「已复制」；粘到空白 contenteditable，工具栏和素材表不在。
3. 正文里没有 `<style>`、`class=`、`id=`、`<script>`；没有 `<a>`（老板明确要求给原文标题挂链接的除外）。
4. 每段 14px/1.5；小节标题 16px，标题下有 1px 黑色分割线；标题下不再另起提要；图注 12px；署名 11px；关键句 15px/600。
5. 每张图都有图注（和署名，如有）；图片用 https 外链、base64 内嵌或占位，不能是相对路径或 `file://`；图前没有空段，图注紧接图，图注（及署名）后有 20px 空段落让正文另起一行。
6. 正文没有重复标题；标题、摘要、作者填在公众号字段里。
7. 正文没有表格、代码块、清单（老板明确要求的两栏清单小表格除外）；素材表只在页脚。
8. 占位要么换成真图，要么连图注一起删掉。
9. 封面的 2.35:1 和 1:1 都看过。
10. 手机预览：行距不挤，段距不散，图不溢出。
11. 用户提供的截图是否按原样使用，没有擅自裁剪；若用 base64 预览，素材库是否备好原图？
12. 独立引文是否为左侧 3px 竖线（#C9C2B2）的引文段、不塞在叙述段里；题诗是否居中并带「——作者《诗题》」署名。
13. 每张图的图注、署名（版权图写 © 归属）、页脚素材表行、页脚导语图数与正文顺序一致；加过、删过、换过位或换过图的，已核对 `<img alt>` 顺序、图号与 base64 尺寸，正文图数、图板表行数、页脚素材表行数三者相同。
14. 老板给的参考链接（含联盟链接）是否只出现在页脚素材表与图片账本，正文没有 `<a>`。

## 改稿后同步与校验（2026-12-19 会话反馈）

底稿每改一次（改标题、加句、重排段落），HTML 都要跟着改。做法固定下来：

1. **按块同步，不重排整页。** 把底稿正文解析成文本块（题记去掉 `> `、普通段、`## ` 小节标题；排除图片、非 `**` 开头的斜体图注行和 `[1]:` 链接定义行），把 `**…**` 变 `<strong style="font-weight:600;">…</strong>`、`[标题][1]` 变正文唯一允许的 `<a>`；保留原块的开始/结束标签，只替换 innerHTML 不同的块。标题改动同时改 `<title>`、工具栏 `<h1>` 和底稿 front matter；dek 改动改工具栏摘要。
2. **逐块校验。** 从 `#article` 里按 `<h2>`/`<p>` 取出文本（去标签、`html.unescape`、去掉 `&nbsp;` 与空白），过滤掉 `^图\s*\d+\s*—` 的图注、`图：` 开头的署名和 20px 空段，与底稿块数、内容逐一对齐；不一致就列出序号。
3. **结构计数。** 每次改完核对 `h2` 数、`<strong>` 数、`<img>` 数、`<a>` 数、`font-size:0;line-height:20px` 空段数；确认旧标题已清零、新标题出现两次（`<title>` 与工具栏 `h1`），正文 `#article` 内没有残留旧句。
4. **图未破。** 每张 base64 内嵌图与当前图号对应的预览源文件 md5 一致（加图、删图改号后尤其要重核）；外链仍为 https 1280px。
5. **附录同步。** `-附录.md` 的「与底稿的差异」要记下这次改了什么（标题改了几版、正文加了哪句、增删了哪张图、图号怎么重排），图板表与来源账本用底稿整段重新生成并比对一致。
6. **加图、删图后清点三处。** 正文图片数、图板表行数、页脚素材表行数三者相同；`alt`、正文图注、CREDITS、页脚行、附录里的图号全部一致，页脚「N 张图」和字数同步更新。
7. 最后跑 `python3 ~/.claude/skills/material-history-essay/scripts/check.py <draft> --strict`，要 `0 fail · 0 warn`。
8. **加粗逐块核对。** 改稿时新增/删改的 `**…**`（尤其是连引号的引文与跨文明重点句）在 HTML 里一一对应为 `<strong>`，`<strong>` 数与底稿 `**` 对数一致；外文引文只粗原文，括号里的中文翻译和引号里的名词术语不包进 `<strong>`。

## 常见错误

- 复制整页（`document.body.innerHTML`），工具栏和素材表一起进了公众号。
- 用 `<style>` 或 class，粘过去全变成默认样式。
- 图片用相对路径，粘过去全是破图。
- 正文留 `<a>`，微信把链接洗掉，句子断在半截。
- 把 `<h1>` 也粘进正文，标题出现两次。
- 把图板计划、来源账本粘进正文，内部备注泄露。
- 给段落设 `font-family`，和微信默认字体打架。
- 图前插空段，或图注/署名后忘了留 20px 空段导致正文粘在图注上；也不要用一大片空白隔开图与正文。
- 擅自裁剪用户提供的截图，或把 base64 预览当成已经上传的成品。
- 擅自调亮调色，老板嫌「太凉」；默认按原图放。
- 把图书封面当公有领域署名；或把老板的 Amazon 联盟链接塞进正文（粘进公众号会被洗掉）。
- 只换图不换号：加图、删图或换位后，图注、署名、页脚素材表、封面建议、底稿账本、内嵌预览文件仍按旧顺序。

## 与 material-history-essay / ewen-prose 的接口

上游的 front matter 直接进工具栏：`title`、`dek`、`author`、`length`。正文按上面的块映射；图板表的文件页、图注、授权进图片块和页脚；来源账本留在 `-附录.md`，不进公众号。图板的 `alt` 文本进 `<img alt="">`。

`ewen-prose` 的小节标题本身就是主旨句，进 h2；标题下的黑线由 h2 的 `border-bottom` 承担；不再另起 2–3 句提要，`---` 不单独输出。
