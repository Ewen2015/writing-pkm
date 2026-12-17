#!/usr/bin/env python3
"""材料史长文的机械检查。

只做机器能判的事：格式、配额、年份是否在账本里、图注是否齐全、
图板编号是否连续、正文图板顺序是否与图板表一致、本地图片是否存在。
不判断审美，不判断标题是否真的是判断句。

用法：
    python3 check.py draft.md
    python3 check.py draft.md --strict   # warn 也算失败
"""

import re
import sys
from pathlib import Path

# ---------------------------------------------------------------- constants

REQUIRED_FM = ("title", "dek", "author", "date", "length")

BANNED = [
    "革命性", "改变游戏规则", "范式转移", "无缝", "赋能", "众所周知",
    "纵观历史", "这不仅仅是", "未来已经到来", "未来已来", "让这句话沉淀",
    "在当今这个", "在这个快节奏", "史上最", "颠覆性",
    "revolutionary", "game-changing", "game changing", "paradigm shift",
    "seamless", "supercharge", "unlock", "leverage", "delve", "tapestry",
]

LABEL_HEADINGS = {
    "引言", "前言", "序言", "结论", "总结", "背景", "概述", "结语",
    "尾声", "写在前面", "参考文献", "注释", "摘要", "导语",
}

CJK = re.compile(r"[一-鿿]")
EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF]"
)
YEAR = re.compile(r"\b(1[4-9]\d{2}|20\d{2})\b")
IMAGE = re.compile(r"^!\[(.*?)\]\((.*?)\)\s*$")

MAX_CHINESE_SENTENCE = 90      # 字
MAX_ENGLISH_WORDS = 35
MAX_PARAGRAPH_SENTENCES = 5
MAX_BOLD = 40  # 2026-12-17: owner asked for denser summary/landmark bolding in public-issue essays
MAX_QUOTES = 2
MAX_YOU = 3
MAX_QUESTIONS = 3
MAX_HEADING_CHARS = 100
MAX_HEADING_SENTENCES = 3
MIN_HEADING_CHARS = 4
MIN_PLATES = 6
MAX_PLATES = 9
MIN_LEDGER_ROWS = 6

# ---------------------------------------------------------------- helpers


def strip_fences(lines):
    """Return [(lineno, text, in_code)] for every line."""
    out, fence = [], False
    for i, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            fence = not fence
            out.append((i, line, True))
            continue
        out.append((i, line, fence))
    return out


def is_table_row(text):
    return text.lstrip().startswith("|")


def is_heading(text):
    return re.match(r"^#{1,6}\s", text) is not None


def paragraphs(rows):
    """Group body lines into paragraphs: [(start_line, text)]."""
    paras, buf, start = [], [], None
    for lineno, text, in_code in rows:
        if in_code:
            continue
        stripped = text.strip()
        skip = (
            not stripped
            or is_heading(stripped)
            or is_table_row(stripped)
            or stripped.startswith(">")
            or IMAGE.match(stripped)
        )
        if skip:
            if buf:
                paras.append((start, " ".join(buf)))
                buf, start = [], None
            continue
        if start is None:
            start = lineno
        buf.append(stripped)
    if buf:
        paras.append((start, " ".join(buf)))
    return paras


def split_sentences(text):
    if CJK.search(text):
        parts = re.split(r"(?<=[。！？])", text)
    else:
        parts = re.split(r"(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if CJK.search(p) or re.search(r"[A-Za-z0-9]", p)]


def sentence_len(sentence):
    if CJK.search(sentence):
        return len(re.sub(r"\s", "", sentence))
    return len(re.findall(r"[A-Za-z0-9'’\-]+", sentence))


def count_cjk(text):
    return len(CJK.findall(text))


# ---------------------------------------------------------------- checks


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    strict = "--strict" in argv
    if len(args) != 1:
        print("usage: python3 check.py <draft.md> [--strict]")
        return 2

    path = Path(args[0])
    if not path.exists():
        print(f"cannot read {path}")
        return 2

    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    fails, warns = [], []

    def fail(line, msg):
        fails.append((line, msg))

    def warn(line, msg):
        warns.append((line, msg))

    # -- front matter
    m = re.match(r"^---\n(.*?)\n---\n?", raw, re.S)
    if not m:
        fail(1, "缺 front matter（--- title/dek/author/date/length ---）")
        fm, body_start = "", 0
    else:
        fm = m.group(1)
        body_start = raw[: m.end()].count("\n")
        for key in REQUIRED_FM:
            if not re.search(rf"^{key}\s*:", fm, re.M):
                fail(1, f"front matter 缺 {key}")
        if re.search(r"^dek\s*:.*[?？]", fm, re.M):
            warn(1, "dek 里出现问号；导语应陈述主张，不发问")

    lines = raw.split("\n")
    rows = [
        (n, t, c) for n, t, c in strip_fences(lines) if n > body_start
    ]

    # -- headings and sections
    headings = []  # (lineno, text)
    for lineno, text, in_code in rows:
        if not in_code and text.startswith("## "):
            headings.append((lineno, text[3:].strip()))

    special = {"图板", "来源账本"}
    essay_headings = [(n, t) for n, t in headings if t not in special]

    if len(essay_headings) < 4:
        warn(1, f"小标题只有 {len(essay_headings)} 个；长文应有 4 节以上")

    seen_open = {}
    for lineno, title in essay_headings:
        bare = title.rstrip("。.!！?？ ")
        if re.search(r"[。.]$", title):
            fail(lineno, f"小标题以句号结尾：{title}")
        if bare in LABEL_HEADINGS:
            fail(lineno, f"小标题是标签词：{title}")
        if count_cjk(bare) and count_cjk(bare) < MIN_HEADING_CHARS:
            fail(lineno, f"小标题太短，像标签：{title}")
        if len(bare) > MAX_HEADING_CHARS:
            warn(lineno, f"小标题 {len(bare)} 字，超过 {MAX_HEADING_CHARS}：{title}")
        n_sents = len(re.findall(r"[。！？]", bare)) + 1
        if n_sents > MAX_HEADING_SENTENCES:
            warn(lineno, f"小标题 {n_sents} 句，超过 {MAX_HEADING_SENTENCES} 句：{title}")
        if re.search(r"[?？]$", title):
            warn(lineno, f"小标题是问句；把答案写进标题：{title}")
        lead = bare[:2]
        if len(lead) == 2 and CJK.match(lead[0]):
            seen_open[lead] = seen_open.get(lead, 0) + 1
    for lead, count in seen_open.items():
        if count >= 3:
            warn(1, f"有 {count} 个小标题以「{lead}」开头，句式重复")

    # -- body blocks
    body_rows = rows
    section_of = {}  # lineno -> heading title
    current = None
    for lineno, text, in_code in rows:
        if not in_code and text.startswith("## "):
            current = text[3:].strip()
        section_of[lineno] = current

    # -- list markers
    for lineno, text, in_code in rows:
        if in_code:
            continue
        if re.match(r"^\s*([-*+]|\d+[.)])\s+\S", text):
            fail(lineno, "正文出现项目符号或编号清单")

    # -- banned words, punctuation, emoji
    for word in BANNED:
        pattern = re.compile(re.escape(word), re.I)
        for lineno, text, in_code in rows:
            if in_code:
                continue
            if pattern.search(text):
                fail(lineno, f"禁用词：{word}")

    for lineno, text, in_code in rows:
        if in_code or lineno <= body_start:
            continue
        if IMAGE.match(text.strip()):
            continue
        if "!" in text or "！" in text:
            fail(lineno, "感叹号")
        if EMOJI.search(text):
            fail(lineno, "emoji")

    body_text = "\n".join(
        text for _, text, in_code in rows if not in_code
    )

    bold = re.findall(r"\*\*[^*\n]+\*\*", body_text)
    if len(bold) > MAX_BOLD:
        fail(1, f"加粗 {len(bold)} 处，上限 {MAX_BOLD} 处")

    quote_blocks = []
    in_quote = False
    for lineno, text, in_code in rows:
        if in_code:
            continue
        is_quote = text.lstrip().startswith(">")
        if is_quote and not in_quote:
            quote_blocks.append(lineno)
            in_quote = True
        elif not is_quote:
            in_quote = False
    if len(quote_blocks) > MAX_QUOTES:
        fail(quote_blocks[MAX_QUOTES], f"引文 {len(quote_blocks)} 处，上限 {MAX_QUOTES} 处")

    you = body_text.count("你")
    if you > MAX_YOU:
        warn(1, f"「你」出现 {you} 次，上限 {MAX_YOU} 次")
    questions = body_text.count("？") + body_text.count("?")
    if questions > MAX_QUESTIONS:
        warn(1, f"问号 {questions} 个，上限 {MAX_QUESTIONS} 个")

    # -- ledger and plates
    ledger_idx = next((i for i, (_, t) in enumerate(headings) if t == "来源账本"), None)
    plates_idx = next((i for i, (_, t) in enumerate(headings) if t == "图板"), None)
    if ledger_idx is None:
        fail(1, "缺「## 来源账本」")
    if plates_idx is None:
        fail(1, "缺「## 图板」")

    def section_text(title):
        start = None
        for lineno, text, _ in rows:
            if text.startswith("## ") and text[3:].strip() == title:
                start = lineno
                continue
            if start is not None and text.startswith("## ") and text[3:].strip() != title:
                break
        if start is None:
            return ""
        out, inside = [], False
        for lineno, text, _ in rows:
            if lineno == start:
                inside = True
                continue
            if inside and text.startswith("## "):
                break
            if inside:
                out.append(text)
        return "\n".join(out)

    ledger_text = section_text("来源账本")
    plates_text = section_text("图板")

    ledger_rows = [
        ln for ln in ledger_text.split("\n")
        if ln.strip().startswith("|") and not re.match(r"^\|[\s:|-]+\|$", ln.strip())
    ]
    # minus header
    ledger_data = max(0, len(ledger_rows) - 1) if ledger_rows else 0
    if ledger_data < MIN_LEDGER_ROWS:
        warn(1, f"账本只有 {ledger_data} 行，建议 {MIN_LEDGER_ROWS} 行以上")

    # -- years must be accounted for
    body_end = len(lines)
    for lineno, text, _ in rows:
        if text.startswith("## ") and text[3:].strip() in special:
            body_end = min(body_end, lineno - 1)
    body_only = "\n".join(t for _, t, c in rows if not c and _ <= body_end)
    allowed_years = set(YEAR.findall(plates_text + "\n" + ledger_text))
    body_years = set(YEAR.findall(body_only))
    missing = sorted(body_years - allowed_years)
    if missing:
        fail(1, "这些年份在正文里出现，但账本与图板表里找不到：" + "、".join(missing))

    # -- images and captions
    image_lines = []
    for i, line in enumerate(lines):
        m = IMAGE.match(line.strip())
        if m:
            image_lines.append((i + 1, m.group(1), m.group(2)))
    if image_lines:
        if not (MIN_PLATES <= len(image_lines) <= MAX_PLATES):
            warn(image_lines[0][0], f"图片 {len(image_lines)} 张，建议 6–9 张")
        for lineno, alt, src in image_lines:
            j = lineno  # zero-based index of next line
            caption = ""
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines):
                caption = lines[j].strip()
            if not (caption.startswith("*") and caption.endswith("*")) or len(caption) < 3:
                fail(lineno, f"图片后缺斜体图注：{src}")
                continue
            if not YEAR.search(caption):
                fail(lineno, f"图注没有年份：{src}")
            if not alt.strip():
                fail(lineno, f"图片缺 alt 文本：{src}")
            if not re.match(r"^(https?://|data:)", src) and not src.startswith("/plates/"):
                asset = Path(src)
                if not asset.is_absolute():
                    asset = path.parent / asset
                if not asset.exists():
                    fail(lineno, f"图片文件不存在：{src}")

    # -- plate numbering: table order, body order, and image count
    plate_numbers = []
    for line in plates_text.split("\n"):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if cells and re.fullmatch(r"\d+", cells[0]):
            plate_numbers.append(int(cells[0]))
    if plate_numbers:
        if plate_numbers != list(range(1, len(plate_numbers) + 1)):
            fail(1, f"图板编号不是从 1 连续排列：{plate_numbers}")
        if image_lines and len(plate_numbers) != len(image_lines):
            warn(1, f"图板表 {len(plate_numbers)} 行，正文 {len(image_lines)} 张图，数量不一致")
        alt_nums = []
        for lineno, alt, _ in image_lines:
            m = re.search(r"图板\s*(\d+)", alt)
            if m:
                alt_nums.append((lineno, int(m.group(1))))
        if alt_nums and len(alt_nums) == len(image_lines):
            nums = [n for _, n in alt_nums]
            if nums != plate_numbers:
                fail(alt_nums[0][0], f"正文图板顺序 {nums} 与图板表 {plate_numbers} 不一致")

    # -- sentence and paragraph length
    paras = paragraphs(rows)
    for lineno, text in paras:
        sents = split_sentences(text)
        if len(sents) > MAX_PARAGRAPH_SENTENCES:
            warn(lineno, f"段落 {len(sents)} 句，超过 {MAX_PARAGRAPH_SENTENCES} 句")
        for sent in sents:
            n = sentence_len(sent)
            if CJK.search(sent) and n > MAX_CHINESE_SENTENCE:
                warn(lineno, f"句子 {n} 字，建议拆开：{sent[:24]}…")
            elif not CJK.search(sent) and n > MAX_ENGLISH_WORDS:
                warn(lineno, f"句子 {n} 词，建议拆开：{sent[:48]}…")

    # -- section rhythm: first sentence length, one-sentence endings
    headings_all = [
        (lineno, text[3:].strip()) for lineno, text, in_code in rows
        if not in_code and text.startswith("## ")
    ]
    section_paras = {}
    for idx, (lineno, title) in enumerate(headings_all):
        end = headings_all[idx + 1][0] if idx + 1 < len(headings_all) else len(lines) + 1
        section_paras[title] = [(n, t) for n, t in paras if lineno < n < end]

    single_end = []
    for lineno, title in headings_all:
        ps = section_paras.get(title) or []
        if not ps:
            continue
        first = split_sentences(ps[0][1])
        if first and sentence_len(first[0]) > 60 and title not in special:
            warn(ps[0][0], f"「{title}」首句 {sentence_len(first[0])} 字，承重句宜短")
        last = split_sentences(ps[-1][1])
        if len(last) == 1:
            single_end.append(title)

    run = 1
    for a, b in zip(single_end, single_end[1:]):
        run = run + 1 if (a, b) else 1
    if len(single_end) >= 3:
        order = [t for _, t in headings_all]
        idxs = [order.index(t) for t in single_end if t in order]
        streak, best = 1, 1
        for a, b in zip(idxs, idxs[1:]):
            streak = streak + 1 if b == a + 1 else 1
            best = max(best, streak)
        if best >= 3:
            warn(1, f"连续 {best} 节都以单句段落收尾，换一种收法")

    # -- report
    fails.sort(key=lambda x: x[0])
    warns.sort(key=lambda x: x[0])
    for lineno, msg in fails:
        print(f"FAIL  L{lineno:<5} {msg}")
    for lineno, msg in warns:
        print(f"WARN  L{lineno:<5} {msg}")

    print()
    print(f"{len(fails)} fail · {len(warns)} warn · {path}")
    if fails or (strict and warns):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
