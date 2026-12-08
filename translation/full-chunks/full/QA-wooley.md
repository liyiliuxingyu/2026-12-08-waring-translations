# Wooley《Explicit linear bounds in Waring's problem》全文覆盖率 QA 报告

- 检查对象：/root/workspace/waring/wooley-hexagon.txt（PDF: wooley-hexagon.pdf，196 页）及其全部中译文件（trans/03-wooley-hexagon.md、full/woo-*.md）
- 快照时间：2026-12-08 19:21（QA 期间 full/ 目录仍在变动：附录 B/C 的分片已于 19:19 合并为 woo-appBC.md，附录 A 的 bridge 文件于 19:20 新增；本报告以此快照为准）
- 方法：
  1) 用 grep 提取源小节标题（共 70 条，含 16 个节/附录大标题）；
  2) 对每个译文文件取 markdown 标题，人工映射到源行号；
  3) 对每个文件的首/末非空行与相邻文件比对，检查拼接处是否连续（断档/重复）；
  4) 对疑似重叠区间（附录 A 的 A.1–A.2 与 A.2–A.3 边界）比对两文件中的相同句子。

## 一、总体结论

1. **标题覆盖：70/70，无缺失小节标题。** 源文 §1–§12、附录 A–D 的每一个编号小节在译文中都有对应标题（详见第二节清单）。
2. **章节衔接顺序正确**：trans/03（§1–§2.1）→ main1（§2.2–§4）→ main2-1（§5–§7）→ main2-2（§8）→ main2-3（§9）→ main3（§10–§12）→ appA1/A2/A3/bridge/A4/appA5（附录 A）→ appBC（附录 B、C）→ appD（附录 D），各边界均能对上源文（例外与重复见第三节）。
3. **发现的问题（均非"缺标题"）**：
   - 附录 A 有 **2 处重复翻译（重译重叠）**：appA1 末尾 ↔ appA2 开头；appA2 末尾 ↔ appA3 开头。
   - 附录 A 有 **1 处半句重复**：appA4 末尾 ↔ appA5-1 开头。
   - 附录 A 存在 **两套并存文件**：woo-appA5.md（A.7–A.11 合并版）与 woo-appA5-1/-2/-3.md（同一内容的分片版），总装时只能取一套。
   - 3 个标题的**格式不统一**、2 个标题**漏译 small**（见第四节）。
4. **未发现实质漏段**：除上述重复外，各文件的起止点都能与相邻文件首尾相接；附录 A 的 A.3→A.4 断口已由 woo-bridge-7293-7313.md 补齐（衔接完好，见第三节 3.3）。

## 二、已覆盖章节清单（源行号 → 译文文件）

| 源行号 | 章节 | 译文文件 | 状态 |
|---|---|---|---|
| 30 | 1. Introduction | trans/03 | ✓ |
| 31 | 1.0 Motivation | trans/03 | ✓ |
| 114 | 1.1 Results | trans/03 | ✓ |
| 336 | 1.2 The method | trans/03 | ✓ |
| 524 | 1.3 Organisation and notation | trans/03 | ✓ |
| 553 | 2. The explicit bound | trans/03 | ✓ |
| 554 | 2.1 Statement | trans/03 | ✓ |
| 795 | 2.2 Where the constant comes from | full/woo-main1 | ✓ |
| 846 | 3. Setup | full/woo-main1 | ✓ |
| 859 | 3.1 Parameters and sets | full/woo-main1 | ✓ |
| 896 | 3.2 Usable primes, and the decomposition | full/woo-main1 | ✓ |
| 991 | 4. Exponential sums to moduli dividing m^k | full/woo-main1 | ✓ |
| 1501 | 5. Large values on a fibre | full/woo-main2-1 | ✓ |
| 1626 | 6. The iterative inequality | full/woo-main2-1 | ✓ |
| 1761 | 7. Large values and mean values over smooth numbers | full/woo-main2-1 | ✓ |
| 1822 | 8. The potential and the main induction | full/woo-main2-2 | ✓ |
| 1828 | 8.1 Definitions | full/woo-main2-2 | ✓ |
| 2035 | 8.2 Shallow paths | full/woo-main2-2 | ✓ |
| 2087 | 8.3 The induction | full/woo-main2-2 | ✓ |
| 2254 | 9. The circle method | full/woo-main2-3 | ✓ |
| 2267 | 9.1 Arcs, admissible exponents, and the inputs | full/woo-main2-3 | ✓ |
| 2456 | 9.2 The proof of Theorem 2.3 | full/woo-main2-3 | ✓ |
| 2576 | 9.3 Almost all natural numbers | full/woo-main2-3 | ✓ |
| 2685 | 9.4 The mean value of f | full/woo-main2-3 | ✓ |
| 2719 | 10. Evaluation of the bound | full/woo-main3 | ✓ |
| 2724 | 10.1 The functions σ, θ* and I | full/woo-main3 | ✓ |
| 2923 | 10.2 Moderate k | full/woo-main3 | ✓ |
| 3011 | 10.3 Large k | full/woo-main3 | ✓ |
| 3261 | 10.4 Numerical verification | full/woo-main3 | ✓ |
| 3376 | 11. Bounds of Weyl type, and small fractional parts | full/woo-main3 | ✓（标题略去 small，见第四节） |
| 3403 | 11.1 Two bounds of Brüdern and Wooley | full/woo-main3 | ✓ |
| 3571 | 11.2 The arcs that decide the number of variables | full/woo-main3 | ✓ |
| 3702 | 11.3 Small fractional parts of αn^k | full/woo-main3 | ✓（标题略去 small） |
| 3839 | 12. Concluding remarks | full/woo-main3 | ✓ |
| 3840 | 12.1 Intermediate coefficients | full/woo-main3 | ✓ |
| 3890 | 12.2 What limits the constant | full/woo-main3 | ✓ |
| 3935 | 12.3 The constants in the paper of Chow and Dietmann | full/woo-main3 | ✓ |
| 3957 | Appendix A | full/woo-appA1 | ✓ |
| 4046 | A.1 Results | full/woo-appA1 | ✓ |
| 4287 | A.2 The estimate | full/woo-appA1 | ✓（A.2 正文跨 appA1–appA3） |
| 6487 | A.3 The saving function, rounding, and chains | full/woo-appA3 | ✓（末尾由 bridge 衔接） |
| 7352 | A.4 Potentials | full/woo-appA4 | ✓ |
| 7581 | A.5 A potential with a largest step, and large k | full/woo-appA4 | ✓ |
| 8402 | A.6 The steps of the potential as a recursion | full/woo-appA4（起点）/woo-appA5-1 或 woo-appA5（续） | ✓ |
| 8807 | A.7 Numerical values. The computation | full/woo-appA5-2 或 woo-appA5 | ✓ |
| 8999 | A.8 Fractional parts | full/woo-appA5-2 或 woo-appA5 | ✓ |
| 9184 | A.9 Proofs of the theorems | full/woo-appA5-3 或 woo-appA5 | ✓ |
| 9244 | A.10 Remarks | full/woo-appA5-3 或 woo-appA5 | ✓ |
| 9400 | A.11 Numerical verification | full/woo-appA5-3 或 woo-appA5 | ✓ |
| 9574 | Appendix B | full/woo-appBC | ✓ |
| 9583 | B.1 The tabulated numbers | full/woo-appBC | ✓ |
| 9792 | B.2 What the entries mean | full/woo-appBC | ✓ |
| 9955 | B.3 Computation | full/woo-appBC | ✓ |
| 10104 | Appendix C | full/woo-appBC | ✓ |
| 10120 | C.1 Results | full/woo-appBC | ✓ |
| 10177 | C.2 Potentials with a free switch point | full/woo-appBC | ✓ |
| 10281 | C.3 Truncated moments with an excess | full/woo-appBC | ✓ |
| 10336 | C.4 The minor arcs for the smooth Weyl sum | full/woo-appBC | ✓ |
| 10417 | C.5 The classical Weyl sum | full/woo-appBC | ✓ |
| 10458 | C.6 The combined bound | full/woo-appBC | ✓ |
| 10624 | C.7 Numerical values | full/woo-appBC | ✓ |
| 10688 | C.8 Tables of permissible exponents | full/woo-appBC | ✓ |
| 10833 | C.9 Remarks | full/woo-appBC | ✓ |
| 10871 | Appendix D | full/woo-appD | ✓ |
| 10882 | D.1 The parts of the constant | full/woo-appD | ✓ |
| 10918 | D.2 The bands of large D | full/woo-appD | ✓ |
| 10980 | D.3 Further van der Corput processes | full/woo-appD | ✓ |
| 11000 | D.4 Estimates beyond the processes A and B | full/woo-appD | ✓ |
| 11049 | D.5 Summary for large k | full/woo-appD | ✓ |
| 11072 | D.6 The program | full/woo-appD | ✓ |

## 三、重译、重复与断档

### 3.1 重复翻译（需要人工去重）

**(1) woo-appA1.md 末尾 ↔ woo-appA2.md 开头**（约 1 个定义段重复）
- appA1 最后一段（定义"系统"$\mathcal{F}$、扭的、重数、$|C|\leqslant\mu(\mathcal{F})M$ 等）与 appA2 第 1–4 行（定义"系统"$\mathfrak{F}$、twisted、重数等）内容重复；
- 两处记号不同：appA1 用 $\mathcal{F}$、$C$，appA2 用 $\mathfrak{F}$、$\mathcal{C}$——说明该段被两次翻译；
- 建议：保留一种（推荐 appA2 的起头，因其后有 (O1) 完全化的完整展开），删除 appA1 末段中与之重复的部分（从"并置 $|\mathcal{F}|:=\cdots$"起）。

**(2) woo-appA2.md 末尾 ↔ woo-appA3.md 开头**（约 5 个小段 / 源文 6173–6194 行重复）
- appA3 开头 1–10 行（"这就是条件 $jg_Dc\equiv b\ell\pmod A$……"、$\hat\psi_c^b$ 与 $\Lambda_b$ 的公式、$K_r(g)$ 的求和、频率对条件、"由于 $|b\ell-b'\ell_2|<4BL$……"、(A.35)）与 appA2 第 309–313 行及其后的 (A.35) 段落几乎逐字相同；
- 建议：保留 appA2 直到 (A.35) 的版本，删除 appA3 开头重复部分，从源文 (A.35) 之后（"其中 $\Omega(\ell,\ell_2)$ 是……"）接续；两处公式记号（$\widehat\psi$ vs $\hat\psi$、$\mathcal X$ vs $X$）需统一。

### 3.2 半句重复

**(3) woo-appA4.md 末尾 ↔ woo-appA5-1.md / woo-appA5.md 开头**
- appA4 末句为"……且 $T_k\geqslant T_7>48$。[7] 的容许指数为"；appA5-1 开头为"（承接上文）……[7] 的容许指数如引理 A.29(iii) 所取，于是……"——"[7] 的容许指数为"与"[7] 的容许指数如……"重复半句；
- 建议：拼接时删去 appA4 末尾的半句"[7] 的容许指数为"（或删 appA5-1 开头的重复引子），并去掉"（承接上文）……"标记。

### 3.3 断档与桥接（已解决，须按序拼接）

**(4) appA3 → bridge → appA4 的断口已由 woo-bridge-7293-7313.md 补齐**，且三文件首尾完全咬合：
- appA3 末句"当 $J=1$ 时这读作 $\vartheta\leqslant2-6t$，而此式"（句中截断）
- + bridge 首句"在 $t\leqslant\frac14$ 时成立；且对 $J\geqslant2$……"→ 合成完整句；
- bridge 末句"……因为每个 $x_\vartheta$"（句中截断）+ appA4 首句"为负。因此，……"→ 合成完整句。
- 结论：无内容缺失，但总装时必须按 appA3 → bridge → appA4 顺序拼接，切勿漏掉 bridge（1705 字节、源文 7293–7313 行）。

### 3.4 同一内容两套文件并存

**(5) 附录 A 的 A.7–A.11**：woo-appA5.md（350 行，含 A.7–A.11 全部标题）与 woo-appA5-1.md（132 行，承接上文，无标题）+ woo-appA5-2.md（147 行，A.7/A.8）+ woo-appA5-3.md（69 行，A.9–A.11）内容相同（字节数 22879+23893+25130 = 71902 与 appA5 的 71904 几乎相等，appA5 即三者拼接）。
- 建议：总装只取 **woo-appA5.md**，忽略 -1/-2/-3 三片（或反之，但切勿两套都拼入）。

### 3.5 已合并、无重复

**(6) 附录 B 与 C**：现由 woo-appBC.md 单文件覆盖 B.1–B.3 与 C.1–C.9（旧 appBC-1..5 分片已不在目录中），无重复。
**(7) 正文**：trans/03 → main1 → main2-1 → main2-2 → main2-3 → main3 各边界均连续，未发现重复或断档。
- 特例：trans/03 末尾 §2.1 与 main1 开头 §2.2 直接相接；main3 末尾以 §12.3 最后一句"……常数 $C_0$ 变为 $4+\log(8\cdot10^3)=12.99$。"结束，与附录 A 起点 appA1 之间无正文缺失（§12.3 是正文最后一节）。

## 四、标题格式与用词不一致

| 问题 | 位置 | 建议 |
|---|---|---|
| 小节号与标题之间用全角空格"A.1　结果" | appA1（A.1、A.2）、appBC（B.1–B.3、C.1–C.9） | 统一为"A.1. 结果"（与 A.3/A.4、D.x、正文 10.1 等一致） |
| 小节号后多余句点"数值. 计算" | appA5（A.7） | 改为"数值与计算"或"数值、计算" |
| 标题漏译 small | main3 §11 "Weyl 型界与小数部分"、§11.3 "αn^k 的小数部分" | 建议改为"Weyl 型界与小的小数部分""αn^k 的小的小数部分"，或按全文统一风格保留现译并在 QA 说明 |
| 分片标记未清理 | appA4 首行【译注：本分片自原文第 125 页中段起……】、appA5-1/appA5 首行"（承接上文）……" | 总装时删除 |
| 术语/记号不统一 | appA1（$\mathcal F$、$C$）vs appA2（$\mathfrak F$、$\mathcal C$）；appA2（$\widehat\psi$）vs appA3（$\hat\psi$，$\mathcal X$ vs $X$） | 去重后统一为一种记号（建议按 PDF 原字形：$\mathcal F$、$\mathcal C$、$\widehat\psi$） |

## 五、总装建议顺序（含去重清单）

1. trans/03-wooley-hexagon.md 的"正文翻译"部分（§1–§2.1，**不含**其"附：人工智能使用的声明"节，见 5.1）
2. full/woo-main1.md（§2.2–§4）
3. full/woo-main2-1.md → woo-main2-2.md → woo-main2-3.md（§5–§9）
4. full/woo-main3.md（§10–§12）
5. 附录 A：woo-appA1.md（删去末尾与 appA2 重复的定义段）→ woo-appA2.md（删去末尾与 appA3 重复段落，即 A.2 结束于 (A.35)）→ woo-appA3.md（删去开头与 appA2 重复的 1–10 行，自"其中 $\Omega(\ell,\ell_2)$"接续）→ woo-bridge-7293-7313.md → woo-appA4.md（删末半句"[7] 的容许指数为"）→ woo-appA5.md（删首行"（承接上文）……"重复引子）
6. full/woo-appBC.md（附录 B、C）
7. full/woo-appD.md（附录 D）
8. full/woo-ai-statement.md（文末 AI 声明；替换 trans/03 中的"## 附：关于人工智能使用的声明"节，避免重复）

### 5.1 AI 使用声明（任务 A 结论）

- 源：wooley-hexagon.txt 第 11080–11144 行（PDF 第 193–194 页）。
- 核对 trans/03-wooley-hexagon.md「## 附：关于人工智能使用的声明」：逐分句比对 33 个分句，**内容完整，无漏句、无压缩、无改写**；唯一问题是笔误——"指出**对数量**与 $\log P$ 成正比的二进区间的并集"应为"指出**数量**与 $\log P$ 成正比的各二进区间的并集"（多出一个"对"字，易误读为"对数"）。
- 已按"逐句完整重译"另存 full/woo-ai-statement.md（以 ## 文末声明：人工智能的使用（原文第 193–194 页） 开头），内容与现译一致并修正该笔误；可直接替换 trans/03 的对应节，或仅按笔误作最小改动。

## 六、复核用命令（可复现）

~~~bash
# 源小节标题
grep -nE '^ *[0-9]{1,2}\. [A-Z]|^ *[0-9]{1,2}\.[0-9]+\. [A-Z]|^ *Appendix [A-D]\.|^ *[A-D]\.[0-9]+\. [A-Z]' \
  /root/workspace/waring/wooley-hexagon.txt
# 译文标题
for f in /root/workspace/waring/trans/03-wooley-hexagon.md /root/workspace/waring/full/woo-*.md; do
  echo "== $f"; grep -nE '^#{1,4} ' "$f"; done
# 相邻文件首尾衔接（示例）
for f in /root/workspace/waring/full/woo-appA1.md /root/workspace/waring/full/woo-appA2.md; do
  echo "== $f"; tail -1 "$f" | cut -c1-120; done
~~~

（本报告只读，不修改任何他人文件；新增文件仅 woo-ai-statement.md 与本报告。）