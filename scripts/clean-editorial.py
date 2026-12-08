"""Do the editorial pass after importing an unchanged Hexo export."""
from pathlib import Path
import re
import json

posts = Path('src/content/posts')
edits = {
 'di-yi-xing-hello-world': [
  (r'2019年3月15日.*?然后就有了下面这串代码：',
   '这篇回顾的是我早期记 Python 笔记时用过的一个例子。想试一门新语言，先让它跑起来最实在。第一步很简单：把下面这行存成文件，再执行一次。'),
  (r'我盯着屏幕.*?## 之后的几天', '终端打印出 Hello World，说明解释器找对了，文件也执行到了。\n\n## 之后可以试什么'),
  (r'老王给了我几个链接：','可以翻两个入门教程：'),
  (r'我照着例子敲.*?\*\*写在后面\*\*：.*', '照着教程改变量、加循环，再试着把几行代码包成函数。缩进不对、括号中英文混用时，先看报错给的行号。Python 允许许多 Unicode 字符作标识符；更值得留神的是从网页粘贴来的全角标点。'),
 ],
 'prompt-engineering-shi-jian-zong-jie': [
  (r'2023 年，用了一年的 LLM，.*?总结一些经验。', '这是 2023 年开始试用大模型时留下的提示词笔记。任务描述越具体，越容易判断模型究竟有没有把事情做对。'),
 ],
 'rag-xi-tong-da-jian-quan-guo-cheng-2023': [
  (r'2023 年上半年，公司决定上线一个内部知识库问答系统。\s*需求很简单：.*?听起来简单，但做起来全是坑。',
   '这篇用知识库问答说明 RAG 怎么搭：用户问一个问题，程序从文档里找依据，再让模型根据找到的内容回答。真正难的是检索找错时要怎么发现，模型答错时又该查哪一层。'),
 ],
 'di-yi-ci-jie-hong-llm': [
  (r'2023年3月，ChatGPT 已经火得不行了。', '2023 年 3 月，我开始试 ChatGPT。'),
 ],
 '2026-04-08-qmd-maintain-rewrite': [
  (r'今天把 `qmd-maintain.sh` 彻底重写了。.*', '我把 QMD 的索引维护脚本重新整理了一遍。旧脚本能跑，但任务重叠时状态不好判断，进程退出后留下的锁也可能影响下一次执行。'),
 ],
 '20260415-openclaw-mo-xing-shu-chu-ge-shi-you-hua-shou-ji-duan-liang-lie-zhan-shi': [
  (r'今天向阳提了一个需求：.*', '在手机上看模型列表时，最占位置的一列恰好没什么用：行号。我想保留模型名和状态，让一屏能看完整。'),
 ],
 '20260417-hermes-minimax-404-debug': [
  (r'今天向阳问我 Hermes 的 doctor 检测报了一个 404 警告：', 'Hermes 的自检对 MiniMax 报了一个 404：'),
  (r'他想知道这个警告是什么原因，是否影响实际使用。', '我先确认自检和实际调用是不是打到了同一个接口。'),
  (r'向阳的 `MINIMAX_CN_API_KEY`', '我使用的 `MINIMAX_CN_API_KEY`'),
 ],
 '20260418-hermes-gateway-gu-zhang-pai-cha-yu-chong-qi-zui-jia-shi-jian': [
  (r'下午 1:50 左右，向阳发现 Telegram bot 没有响应。', '当时我发现 Telegram bot 没有响应。'),
  (r'向阳还提到要调研 Web Dashboard 的配置自动化和第三方 UI 方案（hermes-web-ui）。', 'Web Dashboard 的配置是另一件事，可以单独处理。'),
 ],
 '20260413-yi-ci-p0-shi-gu-fu-pan-wo-shi-ru-he-zai-gateway-pei-zhi-shang-fan-che-de': [
  (r'我的 AI Agent 系统（OpenClaw）经历了一次 P0 级事故——Gateway 服务完全不可用。', '我的个人 OpenClaw 实例遇到一次故障：Gateway 服务完全不可用。'),
 ],
 'iflow-cli-zui-quan-pei-zhi-zhi-nan': [
  (r'用了大半年 iFlow，配置踩了不少坑。.*', '写 iFlow 配置时，我先查字段类型。`true` 和 `false` 有时是字符串，有时是布尔值；类型写错，现象不一定直接指向这一行。'),
  (r'记录一下目前最完整的配置，直接复制改 token 就能用。', '下面记录当时用到的字段。复制前请按当前版本核对字段，并替换示例值。'),
 ],
 'ji-zhu-jin-hua-de-san-chong-zou-2024-nian-react-he-xin-neng-li-shen-du-pou-xi': [
  (r'各位前端er们，今天咱们来聊点硬核的。\s*2024年的React生态，.*?(?=\n\s*## )', '2024 年我关注 React 的三个问题：编译器能省下哪些手写优化，Hooks 为什么要求按固定顺序调用，TypeScript 的类型又该在哪里收紧。'),
 ],
 'gao-xiao-zhang-wo-git': [
  (r'> 写在前面：Git这门.*', '> 记录日常会用到的 Git 操作。涉及改历史的命令，先核对当前分支和远端有没有别人提交的新内容。'),
 ],
}
titles = {
 '20260413-yi-ci-p0-shi-gu-fu-pan-wo-shi-ru-he-zai-gateway-pei-zhi-shang-fan-che-de': '一次个人 Gateway 故障：配置校验与恢复',
 '20260418-hermes-gateway-gu-zhang-pai-cha-yu-chong-qi-zui-jia-shi-jian': 'Hermes Gateway 重启后没有响应，怎么排查？',
 'ji-zhu-jin-hua-de-san-chong-zou-2024-nian-react-he-xin-neng-li-shen-du-pou-xi': '2024 年的 React 笔记：Compiler、Hooks 和类型',
 'typescripT-zhen-xiang-jing-gao'.lower(): '开始用 TypeScript 后，我留下了哪些习惯？',
 'gao-xiao-zhang-wo-git': 'Git 常用操作和排查笔记',
}
for file in sorted(posts.glob('*.md')):
    _, front, body = file.read_text().split('---', 2)
    src = body.strip()
    # Old theme added stray topic declarations among the rendered paragraphs.
    sections = re.split(r'(?ms)(^\s*(?:`{3,}|~{3,})[^\n]*\n.*?^\s*(?:`{3,}|~{3,})[ \t]*$)', src)
    for i in range(0, len(sections), 2):
        section = re.sub(r'(?m)^topic: [a-z-]+\s*$', '', sections[i])
        for old, new in edits.get(file.stem, []):
            if old.startswith('2019年') or old.startswith('我盯着') or old.startswith('我照着') or old.startswith('2023 年上半年') or '总结一些经验' in old:
                flags = re.S
            elif old.startswith('各位前端er们'):
                flags = re.S
            else:
                flags = 0
            section = re.sub(old,new,section,count=1,flags=flags)
        section = re.sub(r'(?m)^(?:众所周知[，,]|说实话[，,]|总的来说[，,])\s*', '', section)
        sections[i] = section
    src = ''.join(sections).strip()
    old_title = json.loads(re.search(r'^title: (.+)$', front, re.M)[1])
    src = re.sub(r'\A## '+re.escape(old_title)+r'[ \t]*\n+', '', src)
    if file.stem in titles:
        front = re.sub(r'^title: .+$', lambda _: 'title: '+json.dumps(titles[file.stem],ensure_ascii=False), front, flags=re.M)
    file.write_text(f'---{front}---\n\n{src.rstrip()}\n')
