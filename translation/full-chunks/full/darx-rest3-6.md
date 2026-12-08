### 附录 A 数值证书与复现（Numerical certificates and reproduction）

辅助压缩包 classical-waring-certificates.zip 包含下文所述的中间次数证书与导子证书。其 SHA-256 摘要为

3d2b2caced8a9ee7e0c6aff22bc6e536
5da678d3de9e0a72f0b821a7408ac707

第 7 节的精确中间次数递推位于 waring-audit/intermediate/。引理 5.1 中所用的互不相交导子带、有理指数对凸包、向上价格界与极限整数提升，实现在 waring-audit/code/independent_menus/ 中。要完整重放，请把 ZIP 解压到可写目录并在那里运行

python3 verify.py full

使用 Python 3.11 或更高版本、支持 128 位整数的 C++17 编译器以及 GMP C++ 库。该驱动还检查一个独立的导子划分以及关于三个立方数的若干有限计算。有理递推也可以用 python3 verify.py quick 单独运行。

子目录 conductor/ 包含 (37) 的精确数据与有效双系数阶。从该目录运行 python3 verify.py price 以重构仿射包络并对精确的胞腔积分，或运行 python3 verify.py finite 以处理有效阶。这两次重放只使用 Python 标准库。为所保存参数文件提供依据的解析估计在第 3.2 与 3.3 节中。

辅助目录 seventh/ 包含第 8 节的证明见证。从该目录运行 python3 verify_vw2000.py 与 python3 verify_old_global.py；两项计算都只使用 Python 标准库。前者检查十个有限矩轮次，后者检查十七个振幅区间与二十条相关的导子链。辅助程序 large-k/verify_tail.py 用精确有理算术验证第 5.2 节中的极限系数增量。

该压缩包包含逐文件的校验和清单，以及其验证程序所用的输入数据。

【译注：原文此处因换行将两个命令分别印作“python3ver ify_vw2000.py”与“python3verify_old_global.py”，按通常写法应为 python3 verify_vw2000.py 与 python3 verify_old_global.py；译文按后者处理。】
