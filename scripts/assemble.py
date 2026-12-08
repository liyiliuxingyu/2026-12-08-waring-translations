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
    parts = sorted(parts, key=key)
    if not parts: raise SystemExit("missing " + base)
    return "\n\n".join(open(x, encoding="utf-8").read().strip() for x in parts)

def split_first(path):
    t = rd(path)
    marker = "\n## 引文原文摘录（供核对）"
    i = t.find(marker)
    if i < 0: raise SystemExit("no excerpt marker in " + path)
    return t[:i].rstrip(), t[i:].lstrip()

def fix_tail(t, which):
    reps = {
      1: ("本文件只译到 §2 Setup 之前（止于 §1 末尾 Notation 段及其后的 AI 声明、致谢、资助、权利各段），§2 及以后不属于本文件。",
          "第一批（导读层）只译到 §2 Setup 之前；§2 及以后的全文译文已补入本文件正文。"),
      2: ("本次范围止于 §2.2 之前；§2.2 及以后（含 §3–§12、附录 A–D、参考文献）未译，故定理 2.3–2.7 的证明细节未纳入。",
          "第一批（导读层）止于 §2.2 之前；§2.2 及以后（含 §3–§12、附录 A–D）的全文译文已补入本文件正文；参考文献保留英文原文。"),
      3: ("本文件覆盖源 PDF 第 1–5 页的正文，从标题页、摘要到 §3 结束，止于 §4 “Averaging over the Taylor step” 之前；§1 的 $C$ 上界表与表 1 均已全译，§4 及以后未译。",
          "第一批（导读层）覆盖 PDF 第 1–5 页（题录、摘要、§1–§3）；§4–§12 与附录 A 的全文译文已补入本文件正文。"),
      4: ("本文件覆盖源 PDF 第 1–5 页的正文，从标题页、摘要到 §3 结束，止于 §4 “Averaging over the Taylor step” 之前；§1 的 $C$ 上界表与表 1 均已全译，§4 及以后未译。",
          "第一批（导读层）覆盖 PDF 第 1–5 页（题录、摘要、§1–§3）；§4–§12 的全文译文已补入本文件正文。"),
      5: ("按任务要求，本次只译题录与 §1 The Classical Waring Problem、§2 The Modern Problem、§3 General Upper Bounds for $G(k)$（含 Table 1），止于 §4 Cubes 之前。该综述其余部分（§4 Cubes 至 §17 Open Problems and Conjectures，以及文末参考文献 [1]–[159]）不在本次翻译范围，此处不译、不概述。",
          "第一批（导读层）只译题录与 §1–§3；§4–§17 的全文译文已补入本文件正文；文末参考文献保留英文原文。"),
    }
    a,b = reps[which]
    if a in t: t = t.replace(a,b)
    else: print("WARN: scope note not found for doc", which)
    return t

def assemble(which, first, chunks, refs):
    body, tail = split_first(first)
    tail = fix_tail(tail, which)
    ai = ""
    if which == 2:
        m = "\n## 附：关于人工智能使用的声明"
        i = body.find(m)
        if i >= 0:
            ai = body[i:].strip()
            body = body[:i].rstrip()
            ai = ai.replace("## 附：关于人工智能使用的声明（原文第 193–194 页）", "## 文末声明：人工智能的使用（原文第 193–194 页）")
    pieces = [body]
    for c in chunks:
        pieces.append(collect(c))
    if ai: pieces.append(ai)
    pieces.append("## 参考文献（原文照录，未译）\n\n" + rd(refs))
    pieces.append(tail)
    return "\n\n".join(p for p in pieces if p.strip())

docs = [
 (1, "trans/01-chow-dietmann.md", ["full/chow-rest"], "refs-chow.md"),
 (2, "trans/03-wooley-hexagon.md", ["full/woo-main1","full/woo-main2","full/woo-main3","full/woo-appA1","full/woo-appA2","full/woo-appA3","full/woo-appA4","full/woo-appA5","full/woo-appBC","full/woo-appD"], "refs-woo.md"),
 (3, "trans/02-davidson-arxiv.md", ["full/darx-rest1","full/darx-rest2","full/darx-rest3"], "refs-darx.md"),
 (4, "trans/04-davidson-hexagon.md", ["full/hex-rest"], "refs-hex.md"),
 (5, "trans/05-vaughan-wooley-survey.md", ["full/wps-rest1","full/wps-rest2"], "refs-wps.md"),
]
for n, first, chunks, refs in docs:
    out = assemble(n, first, chunks, refs)
    fn = os.path.join(D, "全文-文献%s.md" % ["一","二","三","四","五"][n-1])
    open(fn, "w", encoding="utf-8").write(out + "\n")
    print("wrote", fn, len(out), "chars")
