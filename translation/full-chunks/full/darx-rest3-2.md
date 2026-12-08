#### 13.3 平方除子筛的一个范围（A range of the square-divisor sieve）

令 $F(\mathbf{h})=h_1^3+\cdots+h_6^3$，并令 $D=F^\vee$ 为对偶超曲面的本原方程。对 $1\le L\le Z^{3/2}$ 定义
$$B(Z,L)=\#\{\mathbf{c}\in[-Z,Z]^6\cap\mathbb{Z}^6:\ p^2\mid D(\mathbf{c})\ \text{对某个素数}\ L\le p<2L\}.$$
Wang 的猜想 SF 要求在整个范围内 $B(Z,L)\ll Z^6L^{-\delta}$，其中 $\delta>0$ 固定 [34, Conjecture 1.6]。对含素数 $p$ 的固定二进区间，由 $D$ 的齐性，$p^2\mathbb{Z}^6$ 中的向量全被计入。因此 SF 中的节省体现在 $L$ 上。下面的界用原来的三次曲面控制其除子。

> **命题 13.4（Proposition 13.4）.** 对每个 $0<\eta<3/2$，存在 $\delta(\eta)>0$ 使得
> $$B(Z,L)\ll_\eta Z^6L^{-\delta(\eta)}\qquad(1\le L\le Z^{3/2-\eta}).$$
> 更精确地，对 $Z^{9/10}\le L\le Z^{3/2}$ 有
> $$B(Z,L)\ll_\varepsilon Z^\varepsilon(Z^{9/2}L+Z^{11/2}).$$

**对预备范围 $L\le Z^{4/3-\eta}$ 的证明.** 可略去有限多个素数，调整隐含常数。称剩余 $\mathbf{c}\bmod p$ 为好的，若 $D(\mathbf{c})=0$、其所有坐标非零，且 $\nabla D(\mathbf{c})\ne0$ 模 $p$。其余的零点落在一个固定的、余维至少二的集合上，因为 $D$ 绝对不可约，且没有任何坐标或固定非零导数 $\partial_1D$ 能被 $D$ 整除。对 $p\le2Z$，这样的集合有 $O(p^4)$ 个剩余向量，贡献 $O(Z^6/p^2)$ 个整数向量。对 $L\ge Z/2$，坏集之并贡献 $O(Z^5\log(2Z))$。为看清这一点，用固定的幺模矩阵在 $\mathbb{Z}$ 上作坐标变换，使 $D$ 作为最后一个变量的多项式具有非零的常首项系数。由齐性，选取 $D$ 非零的一个本原末方向便可做到。取 $D$ 与 $(\prod c_i)\partial_1D$ 在该变量中的结式。消去此非零结式的 $O(Z^4)$ 个基点花费 $O(Z^5)$。在其他情形，素数必整除其多项式有界的非零值。可能的素数有 $O(\log(2Z))$ 个，每个素数对应 $O(1+Z/p)$ 个末坐标。

在好的剩余处有一个偏导数可逆。固定其余五个坐标后，所得的单根由 Hensel 引理给出 $O(1)$ 个模 $p^2$ 的类。特别地
$$B(Z,L)\ll Z^6/L+Z^5L\qquad(1\le L\le Z).$$

这对 $L\le Z^{9/10}$ 已足够。其余范围用 Poisson 求和处理。记 $e_m(t)=\exp(2\pi it/m)$，并写
$$T_p(\mathbf{h})=\sum_{\substack{\mathbf{c}\bmod p^2:\ D(\mathbf{c})=0\bmod p^2\\ \mathbf{c}\bmod p\ \text{为好的}}}e_{p^2}(\mathbf{h}\cdot\mathbf{c}).$$
此变换由对称性为实值。若 $p\nmid\mathbf{h}$，对一个固定好剩余 $\bar{\mathbf{c}}$ 的各升链求和，其结果除 $\bar{\mathbf{h}}$ 在 $\bar{\mathbf{c}}$ 处垂直于对偶簇外皆为零。在后一情形，它等于 $p^5$ 乘以任一个升链处的特征。[34, proof of Proposition 9.11] 的 Gauss 映射论证在两个簇的光滑接触轨迹上把它们等同起来。法线恢复 $F=0$ 上唯一的接触点 $[\bar{\mathbf{h}}]$，且 $[\bar{\mathbf{c}}]=[\nabla F(\bar{\mathbf{h}})]$。作为初等验证，在远离坐标超平面处添入 $c_i$ 的平方根。$D$ 在那里分解为诸和 $\sum_i\pm c_i^{3/2}$，其符号模式在同时变号下等同 [34, Sect. 1]。光滑性意味着恰好一个因子为零。它的梯度与相应的带符号平方根向量成比例。法线与接触恒等式随之成立。反之，对 $F(\mathbf{h})=0\bmod p$，剩余 $\nabla F(\bar{\mathbf{h}})$ 除可能在六维仿射空间中的一个维数至多四的固定集 $E$ 上之外都是好的。可取 $F=0$ 中某个坐标或 $h_i^3$ 的某个非空真子和为零的那部分。例外集的方程与 $p$ 无关，且 $\#E(\mathbb{F}_p)\ll p^4$。

把非零接触点提升为 $\tilde{\mathbf{h}}\equiv\mathbf{h}\pmod p$，且 $F(\tilde{\mathbf{h}})=0\pmod{p^2}$。则 $\mathbf{c}_0=\nabla F(\tilde{\mathbf{h}})$ 提升出一个接触超平面，满足 $D(\mathbf{c}_0)=0\pmod{p^2}$，因为多项式 $D(\nabla F)$ 在除去有限多个素数外可被 $F$ 整除。Euler 恒等式与 Taylor 展开给出 $\mathbf{h}\cdot\mathbf{c}_0\equiv F(\mathbf{h})\pmod{p^2}$。该超平面模 $p$ 的 $p-1$ 个非零纯量倍数因此提供 Ramanujan 因子 $p^5(p\mathbf{1}_{p^2\mid F(\mathbf{h})}-1)$。若 $p\nmid F(\mathbf{h})$，则没有接触贡献；若该接触超平面被排除，贡献为零。于是对 $p\nmid\mathbf{h}$ 有单侧界
$$T_p(\mathbf{h})\le p^4\sum_{a\bmod p^2}^*e_{p^2}(aF(\mathbf{h}))+p^5\mathbf{1}_{\bar{\mathbf{h}}\in E}. \tag{49}$$

特别地，排除一个奇异超平面在这一不等式中只需花费一个负 Ramanujan 项的大小。

对 $\mathbf{h}=p\mathbf{k}$、$p\nmid\mathbf{k}$，改为对 $D=0$ 的每个好射影点的纯量倍数求和。除落在 $\mathbf{k}\cdot\mathbf{c}=0$ 上的点外，所有点都给出因子 $-1$，而落在其上的点给出 $p-1$。总共有 $O(p^4)$ 个点，在任一这样的超平面上有 $O(p^3)$ 个，故 $|T_p(p\mathbf{k})|\ll p^9$。对 $p^2\mid\mathbf{h}$，平凡界为 $O(p^{10})$。在任一类非本原频率处，(49) 右端的 Ramanujan 项非负。

用常数倍的高斯 $\exp(-\pi|\mathbf{c}|^2/Z^2)$ 优控原来的盒。模 $p^2$ 的 Poisson 求和给出因子 $Z^6/p^{12}$ 与对偶高斯 $\exp(-\pi|\mathbf{h}|^2/H^2)$，其中 $H=p^2/Z$。其非负性使单侧估计 (49) 可用。带权的剩余计数把例外频率界为 $O(p^4(1+H/p)^6)$，把 $p$ 可整除者界为 $O((1+H/p)^6)$，把 $p^2$ 可整除者界为 $O(1)$。归一化后，来自这些集合的所有误差为
$$\ll (Z^6/p^{12})\{p^9(1+H/p)^6+p^{10}\}\ll Z^6/p^2+p^3.$$

现在不受限制的 Ramanujan 项分解为六个一维和。记 $U(a)=\sum_n\exp(-\pi n^2/H^2)e_{p^2}(an^3)$。其贡献的绝对值为至多 $(Z^6/p^8)\sum_a^*|U(a)|^6$。这里 $p\asymp L$、$Z^{9/10}\le L\le Z^{4/3}$ 且 $H\gg1$。经典的立方 Weyl 不等式，取精确有理逼近 $a/p^2$，给出
$$\max_a^*|U(a)|^4\ll_\varepsilon Z^\varepsilon(H^4/p^2+H^3+p^2H).$$

部分求和与在 $H\log(2Z)$ 处截断验证了高斯形式。此外，由正交性，
$$p^{-2}\sum_{a\bmod p^2}|U(a)|^2\ll_\varepsilon Z^\varepsilon H,$$
因为每个单位 $n$ 模 $p^2$ 至多有三个立方等价类，而所有非单位合计贡献 $O((1+H\log(2Z)/p)^2)$。代入 $H=p^2/Z$ 可知 Ramanujan 贡献为 $O_\varepsilon(Z^\varepsilon(Z^2p^2+Z^4))$。对素数求和并计入坏剩余，便把大 $L$ 范围界为
$$B(Z,L)\ll_\varepsilon Z^\varepsilon(Z^6/L+Z^5+L^4+Z^2L^3+Z^4L).$$
若 $Z^{9/10}\le L\le Z^{4/3-\eta}$ 且 $\varepsilon$ 相对 $\eta$ 足够小，则每一项都节省 $Z$ 的一个固定幂。这证明了预备范围以及切片估计。

在 $L=Z^{3/2}$ 处，此方法中的项 $Z^2L^3$ 为 $Z^{13/2}$，而例外频率误差 $L^4$ 为 $Z^6$。我们在命题 13.6 之后用四阶矩论证完成命题 13.4 的无条件证明。

在 Hooley 与 Heath-Brown 的 Hasse–Weil 假设下还有一条独立途径。设 $F$ 在半径为 $Y$ 的带号盒中的整数零点个数 $N_F(Y)$ 满足 $N_F(Y)\ll_\varepsilon Y^{3+\varepsilon}$，如 [34, Theorem 1.4]。则对每个固定的 $\eta>0$，同样的筛法节省可保持到 $L\le Z^{3/2-\eta}$。

为验证这一点，保留前述证明中非负的 Fourier 优控，并在应用均值之前对 $p$ 求和单位频率贡献。令 $H=L^2/Z$ 与 $U_s(\alpha)=\sum_{|n|\le s}e^{2\pi i\alpha n^3}$。尺度 $p^2/Z$ 处的高斯和是 $U_s$ 以概率密度 $2\pi s(Z/p^2)^2\exp(-\pi s^2(Z/p^2)^2)$（$s>0$）取的平均。对 $L\le p<2L$，这些密度被尺度 $4H$ 处的密度的一个常数倍所界。由凸性，只需对 $U_s(\alpha)^3$ 在既约分数 $a/p^2$ 处应用加性大筛法。这些分数模一相隔 $\gg L^{-4}$，而该多项式的频率落在 $[-3s^3,3s^3]$ 中。其系数序列的平方范数为 $N_F(s)$，这通过对最后三个变量变号可见。把所得大筛法界对共同的高斯测度积分，给出
$$\sum_{L\le p<2L}\sum_{a\bmod p^2}^*|U(a)|^6\ll_\varepsilon(L^4+H^3)H^{3+\varepsilon}\qquad(H\ge1).$$

这里左端的 $U(a)$ 仍取原来的、依赖于 $p$ 的尺度。对 $L\le Z^{3/2}$ 有 $H^3\le L^4$。乘以 $Z^6/L^8$ 后，在所考虑范围内剩下 $O_\varepsilon(Z^{3+\varepsilon}L^2)$。其余误差为 $O_\varepsilon(Z^\varepsilon(Z^6/L+Z^5+L^4))$。这些估计一直节省到 $Z^{3/2-\eta}$ 的幂。常数随 $\eta$ 减小而变差，端点 $L\asymp Z^{3/2}$ 仍需一个估计。

#### 13.4 在筛的上端计数接触分支（Counting contact branches at the upper end of the sieve）

另一种权重从前述 Fourier 分析中去掉了例外的本原频率。特别地，SF 的顶部范围化为一个六阶矩，且没有额外的 $L^4$ 阶误差。

> **命题 13.5（Proposition 13.5）.** 对 $Z^{9/10}\le L\le Z^{3/2}$，置
> $$U_{p,Z}^\times(a)=\sum_{\substack{n\in\mathbb{Z}\\p\nmid n}}\exp(-\pi Z^2n^2/p^4)e_{p^2}(an^3).$$
> 则
> $$B(Z,L)\ll_\varepsilon Z^\varepsilon(Z^6/L+Z^5+L^{7/2}+ZL^3)+\frac{Z^6}{L^8}\sum_{L\le p<2L}\sum_{a\bmod p^2}^*|U_{p,Z}^\times(a)|^6.$$
> 四个误差项在所述范围内都节省 $Z$ 的一个固定幂。因此，若所示的二重和有一致至任意固定 $Z^{3/2-\eta}$ 到 $Z^{3/2}$ 的界 $\ll L^{8-\delta}$，便会给出 SF 在该部分上的幂节省。对 $B(Z,L)$ 的同一上界在把 $U_{p,Z}^\times$ 换成对所有整数 $n$ 的、不受限制的和 $U_{p,Z}$ 时也成立。

**证明.** 用前面预备论证中的余维二估计，从原来的 $\mathbf{c}$-盒中去掉奇异与坐标为零的剩余。对每个剩下的素数，用模 $p^2$ 的单位 $a,x_1,\ldots,x_5$ 的解的个数优控模 $p^2$ 的好解指示函数：
$$x_1^3+\cdots+x_5^3+1=0,\qquad\mathbf{c}=a(x_1^2,\ldots,x_5^2,1).$$
【译注：原文此处 PDF 排版作“qquadc”无空格，显然为“\qquad \mathbf{c}”的笔误，译文按 $\mathbf{c}=a(\ldots)$ 处理。】 事实上 $a=c_6$，且在模 $p$ 的每个光滑点处，唯一接触方向在剩余域上有理。把其末坐标归一化为 1。具有这些固定剩余的 $c_i/c_6$ 的平方根唯一地提升。$D$ 局部分解为对应的立方的带符号和，这说明它们所选的带符号和模 $p^2$ 为零，因为其他因子都是单位。于是该参数化恰好计数每个原先保留下来的解。它也以非负权重计数某些奇异剩余之上的不同接触分支。

记 $T_p'(\mathbf{h})$ 为此新权重的 Fourier 变换。对 $p\nmid\mathbf{h}$，对一个固定的 $(a,\mathbf{x})$ 剩余的各升链求和，要求 $\sum_{i\le5}h_ix_i^2+h_6=0$ 以及 $h_ix_i=bx_i^2$（$1\le i\le5$，某个模 $p$ 的纯量 $b$）。这些条件可由先变动 $a$、再取 $\sum x_i^3+1=0$ 的切向量得到。由于 $x_i$ 是单位，第一个条件给出 $h_6=b$，其余五个给出 $h_i=bx_i$。因此每个 $h_i$ 都必须是单位。$\mathbf{x}$ 的剩余在存在时唯一，且恰在 $F(\mathbf{h})=0\bmod p$ 时存在。对每个非零纯量剩余，参数有 $p^5$ 个升链。如同在 (49) 中那样，提升接触向量并用 Euler 恒等式可看出：其纯量相位模 $p^2$ 消失恰在 $p^2\mid F(\mathbf{h})$ 之时。于是对纯量剩余求和给出本原频率的精确恒等式
$$T_p'(\mathbf{h})=\mathbf{1}_{p\nmid\prod h_i}\,p^4\sum_{a\bmod p^2}^*e_{p^2}(aF(\mathbf{h})).$$

于是六个高斯的 Fourier 和分解开来，并带有 $p\nmid n$ 的限制。其绝对值的贡献至多为 $(Z^6/p^8)\sum_a^*|U_{p,Z}^\times(a)|^6$。对不受限制的情形，使用 $|U_{p,Z}^\times(a)-U_{p,Z}(a)|\ll1+H/p$，其中 $H=p^2/Z$。每个素数处的附加六阶矩为 $O(p^2(1+H/p)^6)$。乘以 $Z^6/p^8$ 后为 $O(1+Z^6/p^6)$，在求和后被所示的误差吸收。

对 $\mathbf{h}=p\mathbf{k}$、$p\nmid\mathbf{k}$，对纯量求和给出
$$T_p'(p\mathbf{k})=p^5(pN_{\mathbf{k}}-N),$$
其中 $N$ 是三次四重体 $F=0$、所有坐标非零的射影点在 $\mathbb{F}_p$ 上的个数，而 $N_{\mathbf{k}}$ 还要求 $\sum k_ix_i^2=0$。Lang–Weil 估计给出 $N=p^4+O(p^{7/2})$。若
$$\prod_{\emptyset\ne J\subset\{1,\ldots,6\}}\sum_{j\in J}k_j^3\ne0\pmod p,$$
则三次曲面与二次曲面横截相交，因为在奇异交点处它们的梯度会迫使非零的 $x_i$ 成为 $k_i$ 的公共纯量倍，而三次方程恰好给出这样一个消失的子和。该完全交是光滑的、在此维数上几何连通，因而几何不可约。其齐次理想不含线性方程，故去掉坐标墙只花费 $O(p^2)$ 个点。一致有界次数的 Lang–Weil 估计给出 $N_{\mathbf{k}}=p^3+O(p^{5/2})$，从而 $|T_p'(p\mathbf{k})|\ll p^{17/2}$。对任何非零的 $\mathbf{k}\bmod p$，二次曲面不能包含该三次曲面，而维数界给出 $|T_p'(p\mathbf{k})|\ll p^9$。最后 $|T_p'(\mathbf{0})|\ll p^{10}$。

$\mathbf{k}$ 上的高斯尺度为 $H/p=p/Z$，小于 $p$。定义例外 $\mathbf{k}$ 的固定非零多项式在有效盒中有 $O((1+H/p)^5(\log(2Z))^{O(1)})$ 个零点，这由在互异剩余网格上的初等多项式零点界得到。超过 $(1+H/p)\log(2Z)$ 的尾部可忽略。零模与所有 $p^2$ 可整除的频率在带权变换和中花费 $O(p^{10})$。经 Poisson 归一化后，一个素数处的非本原贡献为
$$\ll_\varepsilon\frac{Z^{6+\varepsilon}}{p^{12}}\{p^{10}+p^{17/2}(1+H/p)^6+p^9(1+H/p)^5\}\ll_\varepsilon Z^\varepsilon(Z^6/p^2+p^{5/2}+Zp^2).$$
求和，连同本原频率恒等式与初始结式估计，证明了该命题。 □
