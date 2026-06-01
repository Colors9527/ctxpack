# ctxpack

**把任意代码仓库打包成适合 ChatGPT、Claude、Gemini、Codex、Cursor、Aider 等 AI 编程工具读取的上下文文件。**

`ctxpack` 是一个本地优先的小型命令行工具：扫描仓库、跳过无用文件、脱敏疑似密钥、估算 token，并导出一个 Markdown 或 XML 文件。

它不调用任何 API，不上传代码，没有遥测。

## 一句话用法

```bash
ctxpack . -o CONTEXT.md --max-tokens 120000
```

然后把 `CONTEXT.md` 粘贴给 AI 编程工具。

## 为什么可能有人 star

现在很多开发者都在用 AI 编程工具，但“怎么把仓库上下文干净地喂给模型”仍然很麻烦。这个工具小、明确、可解释，适合作为 GitHub 开源小项目传播。

## 安装

```bash
git clone https://github.com/Colors9527/ctxpack.git
cd ctxpack
python -m pip install -e .
```

## 常用命令

```bash
ctxpack . -o CONTEXT.md
ctxpack . -o context.xml --format xml
ctxpack . -o CONTEXT.md --exclude "data/*" --exclude "*.ipynb"
ctxpack . --dry-run
```

## 安全提醒

密钥脱敏只是尽力而为，不是绝对保证。把生成文件粘贴到第三方 AI 服务之前，应先人工检查。
