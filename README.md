# Waring 问题五文献：全文逐段中译（2026-12-08）

本仓库收录 2026 年 12 月 8 日完成的五篇数学文献（2026 年 11 月底—12 月初最新版本）的**全文逐段中文翻译**，以及按 ctexbook 默认格式排版的 PDF。

## 日期与版本

- 翻译与排版日期：2026-12-08
- 底本：arXiv v2（2026-12-04/05）与 Hexagon v2（2026-11-29/12-04）；详见各篇题录
- 合计约 358 页原文、约 80.5 万字符译文

## 收录文献

1. S. Chow, R. Dietmann, *A linear bound in Waring's problem*, arXiv:2611.29821v2（19 页）
2. T. D. Wooley, *Explicit linear bounds in Waring's problem*, Hexagon:2611.01301v2（196 页）
3. M. Davidson, *Linear bounds and restricted moments in Waring's problem*, arXiv:2611.38306v2（73 页）
4. M. Davidson, *An improved asymptotic coefficient for Waring's problem*, Hexagon:2612.00087v2（30 页）
5. R. C. Vaughan, T. D. Wooley, *Waring's Problem: A Survey*（2002，40 页）

## 文件说明

- docs/Waring五文献-全文逐段中译.md — 合订本 Markdown（含导读、五篇全文、附录）
- docs/Waring五文献-全文逐段中译-ctexbook.pdf — ctexbook 默认格式 PDF（A4，436 页，XeLaTeX 编译）
- docs/Waring五文献-全文逐段中译-ctexbook.tex — LaTeX 源文件（改后执行 xelatex 两遍即可重排）
- docs/fenpian/ — 五篇文献的分篇 Markdown
- docs/导读版-Waring问题五文献-严谨中译.md — 第一批译文（题录、摘要、引言与主要结果）

## 编译方法

在本目录执行（需要 TeX Live 与 ctex 宏包、Fandol 字体）：

    xelatex Waring五文献-全文逐段中译-ctexbook.tex
    xelatex Waring五文献-全文逐段中译-ctexbook.tex

## 关于 AI 参与

- 本译文由 AI 辅助翻译与排版完成，可能存在错误；请以原文为准。
- 五篇源文献中有四篇明确写有 AI 参与声明（GPT-6.2 Astra、Claude、GPT-Astra 6.2 等），相关声明均按原文逐字译出，详见各篇译文。

## 版权与许可

版权归各原文作者/出版方所有；本仓库仅为学习研究用途。各来源的许可状态与注意事项见 [NOTICE.md](NOTICE.md)。如权利人认为本仓库内容侵犯其权利，请提出，我会及时删除相关内容。
