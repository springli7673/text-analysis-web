# -*- coding: utf-8 -*-
"""文本处理与分词：读取上次作业的文本，去标签、去标点、分词并统计词频"""
import re
from collections import Counter
from pathlib import Path

import jieba

# 当前脚本所在目录（二），上次作业的文本在上一级的「一」文件夹里
base_dir = Path(__file__).resolve().parent
news_dir = base_dir.parent / "一"

# 1. 读取上次作业的文本文件（news1.txt ~ news3.txt），拼成一段总文本
all_text = ""
for i in range(1, 4):
    file_path = news_dir / f"news{i}.txt"
    if file_path.exists():
        all_text += file_path.read_text(encoding="utf-8") + "\n"

# 2. 使用正则表达式去除 HTML 标签（<...> 形式的内容）
text = re.sub(r"<[^>]+>", "", all_text)

# 3. 去除文本中的标点符号：只保留中文、英文字母和数字，其余替换为空格
text = re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]+", " ", text)

# 4. 使用 jieba 对文本分词，统计词频
words = jieba.lcut(text)
# 过滤掉长度为 1 的词（单字、空格等），保留有意义的词
words = [w for w in words if len(w) > 1]
word_count = Counter(words)

# 5. 输出词频最高的 20 个词
top20 = word_count.most_common(20)
print("词频最高的 20 个词：")
for rank, (word, count) in enumerate(top20, start=1):
    print(f"{rank}. {word}：{count}")

# 保存分词结果及词频到 words.txt（按词频从高到低）
with open(base_dir / "words.txt", "w", encoding="utf-8") as f:
    f.write("词语\t词频\n")
    for word, count in word_count.most_common():
        f.write(f"{word}\t{count}\n")

print(f"\n共 {len(word_count)} 个不同的词，已保存到 words.txt")