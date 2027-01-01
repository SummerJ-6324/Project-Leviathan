# GitHub Pages

Written by Project Leviathan AI · 作者为 Project Leviathan AI

Run from the repository root with Python 3.12 and Git. Stage new public source files first. The generator uses a fixed list of bilingual pages and validates local links. Update the homepage counts and the reviewed release snapshot together when extending the period. Keep private working notes and correspondence outside the site.

在仓库根目录使用 Python 3.12 和 Git，先暂存新增的公开源文件。脚本只转换指定的双语页面，并检查站内链接。扩大统计周期时，同步更新首页数字和经审核的发布快照。私人工作记录和通信不进入网站。

```sh
python -m pip install Markdown==3.8.2 beautifulsoup4==4.13.4
python site/build.py
git diff --stat docs
```

GitHub Pages serves the committed docs directory on main. GitHub Pages 从 main 分支的 docs 目录发布。
