# 安装

仓库：<https://github.com/Ewen2015/writing-pkm>

日常用软链：改仓库立即生效。整包 plugin 安装只用于分发（见第 4 节），不要拿它做日常安装。

## 1. 取得仓库

```bash
git clone https://github.com/Ewen2015/writing-pkm.git
cd writing-pkm
```

只需要 `git`。仓库里没有脚本、没有依赖，`material-history-essay` 是纯方法文档。

## 2. 软链 skill

目录名就是 skill 名。把 `skills/` 下的目录软链到 agent 的 skills 根：

```bash
SKILLS_DIR="${CODEX_HOME:-$HOME/.codex}/skills"   # 其他 agent 换成自己的 skills 根
mkdir -p "$SKILLS_DIR"
for p in skills/*/; do
  s="$(basename "$p")"
  [ -f "skills/$s/SKILL.md" ] && ln -sfn "$PWD/skills/$s" "$SKILLS_DIR/$s"
done
```

循环按目录自动枚举，以后往 `skills/` 里加新 skill，重跑这一段就装上了。

- Codex：`${CODEX_HOME:-$HOME/.codex}/skills/`
- Claude / 其他 agent：按各自的约定，常见的是 `~/.claude/skills/` 或 `~/.agents/skills/`
- 不能软链（如 Windows）：把 `ln -sfn` 换成 `cp -R`，代价是改仓库后要重跑一遍

同名目录已经存在时，先删掉或改名——`ln -sfn` 不会覆盖真目录。

## 3. 验证

让 agent 说一句会触发它的话，比如"用一个历史材料写一篇技术长文"。它应该开始问简报（论点、个人立场、两三个真实数字、想研究的历史领域、读者、目标篇幅），而不是直接开始写。

直接看文件也可以：

```bash
ls -l "$SKILLS_DIR/material-history-essay/SKILL.md"
```

## 4. 分发：整包安装（可选）

仓库本身是一个 Codex plugin，`.agents/plugins/marketplace.json` 只列这一个 plugin：

```bash
codex plugin marketplace add /path/to/writing-pkm
codex plugin add writing-pkm@writing-pkm
```

装出来的 skill 带 `writing-pkm:` 前缀。**但它是复制，不是引用**：之后读到的是安装那一刻的快照，改仓库不会生效。日常别用。

## 5. 卸载

删掉软链即可，仓库不动：

```bash
SKILLS_DIR="${CODEX_HOME:-$HOME/.codex}/skills"
rm -f "$SKILLS_DIR/material-history-essay"
```
