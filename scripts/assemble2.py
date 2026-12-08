# -*- coding: utf-8 -*-
import os, glob, re
D = "/root/workspace/waring"
def rd(p):
    return open(os.path.join(D,p), encoding="utf-8").read().strip()
def collect(base):
    p = os.path.join(D, base + ".md")
    if os.path.exists(p):
        return rd(base + ".md")
    parts = glob.glob(os.path.join(D, base + "-*.md"))
    def key(x):
        m = re.search(r"-(\d+)\.md$", x)
        return int(m.group(1)) if m else 999
    return "\n\n".join(open(x, encoding="utf-8").read().strip() for x in sorted(parts, key=key))
def split_first(path):
    t = rd(path)
    i = t.find("\n## 引文原文摘录（供核对）")
    if i < 0: raise SystemExit("no marker " + path)
    return t[:i].rstrip(), t[i:].lstrip()

REPS = {
 1: [("本文件只译到 §2 Setup 之前（止于 §1 末尾 Notation 段及其后的 AI 声明、致谢、资助、权利各段），§2 及以后不属于本文件。",
      "第一批（导读层）只译到 §2 Setup 之前；§2 及以后的全文译文已补入本文件正文。")],
 2: [("本次范围止于 §2.2 之前；§2.2 及以后（含 §3–§12、附录 A–D、参考文献）未译，故定理 2.3–2.7 的证明细节未纳入。",
      "第一批（导读层）止于 §2.2 之前；§2.2 及以后（含 §3–§12、附录 A–D）的全文译文已补入本文件正文；参考文献保留英文原文。"),
     ("本文 §1.2 对 [12] 方法的转述涉及许多未在本次范围内展开的技术细节",
      "本文 §1.2 对 [12] 方法的转述涉及许多在本论文 §1.2 中未展开的技术细节")],
 3: [("具体所指以正文第 12 节为准，本次范围未及，存疑。",
      "具体所指见正文第 12 节（本文件已全文译出）。")],
 4: [("本文件覆盖源 PDF 第 1–5 页的正文，从标题页、摘要到 §3 结束，止于 §4 “Averaging over the Taylor step” 之前；§1 的 $C$ 上界表与表 1 均已全译，§4 及以后未译。",
      "第一批（导读层）覆盖 PDF 第 1–5 页（题录、摘要、§1–§3）；§4–§12 的全文译文已补入本文件正文。")],
 5: [("按任务要求，本次只译题录与 §1 The Classical Waring Problem、§2 The Modern Problem、§3 General Upper Bounds for $G(k)$（含 Table 1），止于 §4 Cubes 之前。该综述其余部分（§4 Cubes 至 §17 Open Problems and Conjectures，以及文末参考文献 [1]–[159]）不在本次翻译范围，此处不译、不概述。",
      "第一批（导读层）只译题录与 §1–§3；§4–§17 的全文译文已补入本文件正文；文末参考文献保留英文原文。")],
}
def fix_tail(t, which):
    for a,b in REPS[which]:
        if a in t: t = t.replace(a,b)
        else: print("WARN doc",which,"pattern missing")
    return t

def woo_chunks():
    out = [rd("full/woo-main1.md"),
           "\n\n".join([rd("full/woo-main2-1.md"), rd("full/woo-main2-2.md"), rd("full/woo-main2-3.md")]),
           rd("full/woo-main3.md"),
           rd("full/woo-appA1.md")]
    a2 = rd("full/woo-appA2.md"); k = a2.find("**(O1) 完全化.**"); out.append(a2[k:])
    a3 = rd("full/woo-appA3.md"); k = a3.find("其中 $\\Omega(\\ell,\\ell_2)$"); out.append(a3[k:])
    out.append(rd("full/woo-bridge-7293-7313.md"))
    a4 = rd("full/woo-appA4.md"); k = a4.find("为负。"); a4 = a4[k:].replace("。[7] 的容许指数为", "。"); out.append(a4)
    a5 = rd("full/woo-appA5.md").replace("（承接上文）……[7] 的容许指数", "[7] 的容许指数"); out.append(a5)
    out += [rd("full/woo-appBC.md"), rd("full/woo-appD.md")]
    return out

docs = [
 (1, "trans/01-chow-dietmann.md", ["full/chow-rest"], "refs-chow.md"),
 (2, "trans/03-wooley-hexagon.md", "WOOLEY", "refs-woo.md"),
 (3, "trans/02-davidson-arxiv.md", ["full/darx-rest1","full/darx-rest2","full/darx-rest3"], "refs-darx.md"),
 (4, "trans/04-davidson-hexagon.md", ["full/hex-rest"], "refs-hex.md"),
 (5, "trans/05-vaughan-wooley-survey.md", ["full/wps-rest1","full/wps-rest2"], "refs-wps.md"),
]
names = ["一","二","三","四","五"]
for n, first, chunks, refs in docs:
    ch = woo_chunks() if chunks == "WOOLEY" else [collect(c) for c in chunks]
    body, tail = split_first(first); tail = fix_tail(tail, n)
    ai = ""
    if n == 2:
        m = "\n## 附：关于人工智能使用的声明"
        i = body.find(m)
        body = body[:i].rstrip()
        ai = rd("full/woo-ai-statement.md")
    pieces = [body] + ch
    if ai: pieces.append(ai)
    pieces.append("## 参考文献（原文照录，未译）\n\n" + rd(refs))
    pieces.append(tail)
    text = "\n\n".join(p for p in pieces if p.strip())
    if n == 2:
        text = text.replace("### 11. Weyl 型界与小数部分（Bounds of Weyl type, and small fractional parts）", "### 11. Weyl 型界与小分数部分（Bounds of Weyl type, and small fractional parts）")
        text = text.replace("#### 11.3. $\\alpha n^k$ 的小数部分（Small fractional parts of $\\alpha n^k$）", "#### 11.3. $\\alpha n^k$ 的小分数部分（Small fractional parts of $\\alpha n^k$）")
        text = text.replace("#### A.7. 数值. 计算（Numerical values. The computation）", "#### A.7. 数值计算（Numerical values. The computation）")
    fn = os.path.join(D, "全文-文献%s.md" % names[n-1])
    open(fn, "w", encoding="utf-8").write(text + "\n")
    print("wrote", fn, len(text))