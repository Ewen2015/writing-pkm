# writing-pkm

把写过的字，变成下次落笔时会被调用的方法。

一个写作 skill 的集合：每个 skill 是一种写法的可执行版本——不是提示词模板，而是带着判断标准、工作流、交付物模板和验收清单的方法。目录结构与 [reading-pkm](https://github.com/Ewen2015/reading-pkm) 一致：skill 在 `skills/`，各自独立，单个拷出去也能用；整个仓库打成一个 Codex plugin，装一次全部就位。

reading-pkm 管输入，这个仓库管输出。读书的 skill 回答"这本书在说什么"，写作的 skill 回答"这段话该长什么样"——两者的验收标准不一样，所以分开放。

## Skill

| Skill | 做什么 |
| --- | --- |
| [material-history-essay](./skills/material-history-essay) | 用 Ivan Zhao 的语态写一篇创业者的技术长文：一个历史材料（钢、蒸汽、集装箱、冰箱、时钟）穿过个体、组织、经济三个尺度；档案图当证据板，配博物馆标签式的图注；哲学与社会学作隐形脚手架，只借概念不堆引用；先建事实账本再动笔，最后回到开头那张图，收在一句具体的话上。输出 Markdown 长文 + 配图计划 + 来源账本。 |

### material-history-essay 的三种架构

| 架构 | 什么时候用 | 篇幅 |
| --- | --- | --- |
| A. Miracle material | 有一个"新技术如何改变工作形状"的论点，走 Zhao 的主干 | 1,800–2,600 词 |
| B. Chapters | 公司或职业生涯的 essay，变化的单位是人生的一个阶段 | 1,200–1,800 词 |
| C. Artifact autopsy | 有一个值得盯着看的物件：组织架构图、红旗法案、打卡机、文件柜 | 1,000–1,600 词 |

三种架构共用同一套约束：历史必须能落到年份、地点和来源；每个案例都要有约束、释放、重组和二阶效应；必须有一段落点名代价，说清谁付；必须承认类比在哪里失效；正文不许出现清单和"革命性""颠覆"这类词。

## 一个 skill 长什么样

每个 skill 目录的入口都是 `SKILL.md`，前面是 frontmatter，后面是方法本身：

```yaml
---
name: material-history-essay
description: 写一篇……（触发条件，用用户会说的话写）
---
```

方法部分通常由四块组成：**定律**（不可妥协的判断）、**工作流**（先做什么后做什么）、**交付物模板**（成品长什么样）、**验收清单**（什么情况下不许交稿）。

能变成检查项的纪律就不留在散文里等模型记性。比如这个 skill 的"味觉测试"十二条——开头一百字里有没有一个论点加一个有年份的场景、是不是只有一个主导材料、图注有没有标日期——都是可以当场回答是或否的，所以写成清单而不是嘱咐。

## 安装

一句话版：clone 下来，把 `skills/` 下的目录软链到你所用的 agent 的 skills 根。

```bash
git clone https://github.com/Ewen2015/writing-pkm.git
ln -sfn "$PWD/writing-pkm/skills/material-history-essay" ~/.codex/skills/material-history-essay
```

软链到哪个目录、怎么验证、整包 plugin 安装与卸载，见 [docs/guides/INSTALL.md](./docs/guides/INSTALL.md)。

## 仓库结构

```
skills/               代码面：每个 skill 一个目录，独立可拷走
  material-history-essay/  一种写法：材料史长文
docs/                 文档入口
  guides/             安装说明、设计说明
.codex-plugin/        plugin.json：把 skills/ 一次装进 Codex
.agents/plugins/      marketplace.json：一插件的市场清单（分发用）
```

仓库里只有方法，没有数据。语料、成稿、发布记录都在博客那边，不往这里放——方法可以公开，稿子不一定。

## 加一个新 skill

三条规矩：

1. **一个 skill 一个目录，目录名就是 skill 名**，入口必须是 `SKILL.md`。不建子分类，层级只到这一层。
2. **description 写触发条件，不写章节目录**——用用户会说出口的话描述"什么时候该用我"，否则它不会被调用。
3. **能写成清单或脚本的纪律就写进去**。验收标准、字数区间、禁用词、图注语法，凡是能当场判定的，都落成可检查的条目。

## License

MIT
