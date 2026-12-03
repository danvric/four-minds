# 本地方源语料工作流

原始 EPUB 是用户本地的研究输入。公共 GitHub 仓库只保存元数据、章节定位和原创分析摘要。

## 1. 建立本地索引

在仓库根目录执行：

```bash
python tools/fang_yuan_corpus.py audit "path/to/reverend-insanity.epub"
python tools/fang_yuan_corpus.py build "path/to/reverend-insanity.epub"
```

默认数据库路径：`data/private/fang-yuan.sqlite3`。该目录由 Git 忽略。

## 2. 搜索原文

```bash
python tools/fang_yuan_corpus.py search "春秋蝉 重生"
python tools/fang_yuan_corpus.py search "第二空窍 仙元"
```

空格分隔的检索词按 AND 处理；这是字面子串检索，不是语义检索。检索结果仅用于定位，阅读完整场景和相邻章节后才能写研究笔记。

## 3. 查看章节

```bash
python tools/fang_yuan_corpus.py chapter 973
```

编号使用 EPUB 顺序，不使用各卷重置的章节号。

## 4. 研究记录规范

1. 记录章节序号和具体决策场景。
2. 用原创语言简述情节，不抄录长段原文。
3. 区分行动、对白、叙述者说明和其他人物评价。
4. 记录条件、资源、风险、结果及可能的反例。
5. 标出 `FICTIONAL_CANON` 与 `INFERRED`。
6. 只把原创分析摘要和章节定位提交到公开仓库。

本地全文索引绝不能提交、发布到 Release，或上传到第三方模型服务。
