### 13 三个正立方数与六变量三次曲面（Three positive cubes and the six-variable cubic）

记 $f(\mathbf{x})=x_1^3+x_2^3+x_3^3$，并令 $R(A)$ 计数 $[1,A]$ 中可被 $f$ 以严格正整变量表示的整数。Maynard [24] 综述了从 Davenport 到 Vaughan 与 Wooley 的光滑 Weyl 和估计的进展。Wooley 得到 $R(A)\gg A^{0.91709477}$ [40]。以下将用到三项数值。上密度与下密度分别是 $R(A)/A$ 的上极限与下极限。

| 量 | 值 | 依据 |
|---|---|---|
| 上密度 | $<0.11683$ | 同余计数，(46) |
| 预测密度 | $0.0999425\ldots$ | Deshouillers、Hennecart 与 Landreau [14] |
| 下密度 | $>0.09521$ | 完整加权 Hooley–Manin 渐近式，(47) |

初等上密度界为
$$\lambda=\Gamma(4/3)^3/6=0.1186788\ldots,$$
即严格有序腔室 $D=\{0<x_1<x_2<x_3,\ f(\mathbf{x})<1\}$ 的体积。有两个坐标相等的三元组贡献 $O(A^{2/3})$ 个目标。

同余改进给出无条件界
$$\limsup_{A\to\infty}R(A)/A<0.11683. \tag{46}$$

事实上，令 $n_m(r)$ 计数模 $m$ 且立方和为 $r\bmod m$ 的三元组。有序腔室在该类中含有 $(\lambda n_m(r)/m^3)A+o_m(A)$ 个三元组，而可用目标有 $A/m+O(1)$ 个。在每一类中取两者中较小的界，得到
$$\limsup R(A)/A\le \frac1m\sum_{r\bmod m}\min\left(1,\frac{\lambda n_m(r)}{m^2}\right).$$
为便于复现，取 $m=729\cdot512\cdot343\cdot13\cdot19\cdot31\cdot37\cdot43$。对每个展示的因子 $b$，用循环卷积计算剩余计数向量 $(\#\{x\bmod b:x^3=j\})_{j\bmod b}$。数出其各分量的频率以得到 $n_b(r)$ 的分布。由中国剩余定理，从每个分布中取一个分量相乘（重数相乘），得到 $n_m(r)$ 的分布。以 $11869/100000$ 代替 $\lambda$，所展示的上界为有理数
$$\frac{728028583078263256286286854758069}{6231646102240614790247825894400000}<0.11683.$$
下文证明末尾的 gamma 估计验证了此处的向上舍入。

考虑 $F(\mathbf{x},\mathbf{y})=f(\mathbf{x})-f(\mathbf{y})$。在 $\mathbb{Q}$ 上，变换 $\mathbf{y}\mapsto-\mathbf{y}$ 将其射影零点集 $V$ 等同于 Fermat 三次四重体。Hooley 与 Heath-Brown [19, 21, 17] 在关于光滑超平面截面 $V_{\mathbf{c}}=V\cap\{\mathbf{c}\cdot\mathbf{X}=0\}$ 的 Hasse–Weil 假设下，对半径 $P$ 的盒中整数零点个数得到上界 $O_\varepsilon(P^{3+\varepsilon})$。Cauchy 不等式于是给出 $R(A)\gg_\varepsilon A^{1-\varepsilon}$。Wang [34, Theorem 1.7] 在三个显式猜想下得到 $O(P^3)$，从而得到正的下密度。他的假设 HW2 涉及光滑 $V_{\mathbf{c}}$ 的归一化中间上同调 $L$-函数及其张量、对称与外在平方，环境 $L(s,V)$ 与 $\zeta(s)$ 的自守性与 GRH。他的 R2 估计跨越超平面截面的倒 $L$-函数的两点均值。他的 SF 控制对偶形式 $F^\vee(\mathbf{c})$ 的大素数平方因子。特别地，当 $P_0\le Z^{3/2}$ 时，它要求以下 $\mathbf{c}\in[-Z,Z]^6\cap\mathbb{Z}^6$ 的个数在 $P_0$ 中有幂节省：这些 $\mathbf{c}$ 使某个 $P_0\le p<2P_0$ 满足 $p^2\mid F^\vee(\mathbf{c})$。对正密度定理而言，[34, Conjecture 6.4 and Remark 6.5] 中无对数、光滑化的均方上界 R2′ 已足以代替渐近的 R2。它要求以下系数的光滑和具有均方根抵消：
$$\Phi_{\mathbf{c},1}(s)=\frac{1}{\zeta(2s)L(s+\frac12,V)L(s,V_{\mathbf{c}})}$$
的长度可达 $Z^3$。我们将这些系数与 $1/L(s,V_{\mathbf{c}})$ 的系数 $\mu_{\mathbf{c}}(n)$ 区分开来。这允许用 $L$-函数族的矩上界来逼近，而不必确定完整的两点主项。在类 $a\not\equiv\pm4\pmod 9$ 中单独的密度一预测允许带符号的立方。

对 $F$ 所猜测的加权渐近式有两个主项：通常的 Hardy–Littlewood 主项，以及 $F=0$ 上有理三维向量空间的贡献，误差为 $o_w(P^3)$ [34, (1.2)–(1.3)]。把此预测限制到单个有序腔室，便得到接近猜测密度的数值下界。

> **命题 13.1（Proposition 13.1）.** 假定刚刚陈述的关于 $F=f(\mathbf{x})-f(\mathbf{y})$ 的加权 Hooley–Manin 渐近式。对其奇异级数 $\mathfrak{S}=\prod_p\sigma_p$，有
> $$\liminf_{A\to\infty}\frac{R(A)}{A}\ge \lambda-\frac12\mathfrak{S}\lambda^2>0.095.$$

**证明.** 取 $0\le w\le1$ 光滑且支集紧含于 $D$。三元组 $\mathbf{a}$ 得到权 $w(\mathbf{a}/P)$，其中 $P=A^{1/3}$。对每个目标，其权之和减去互异三元组无序对的成对乘积之和，至多等于可表示性的指示函数。这就是两项 Bonferroni 不等式，施于概率由这些权给出的独立事件。

只有恒等平面 $\mathbf{x}=\mathbf{y}$ 与 $D\times D$ 相交。事实上，有理平面来自配对 [33, Proposition 3.6]。正性要求每一对连接相对的两侧，严格有序性则确定了排列。因此减去相同三元组便去掉了整个平面项，即使权不是常数。若 $g_w(t)\,\mathrm{d}t$ 是 $w(\mathbf{x})\,\mathrm{d}\mathbf{x}$ 经 $f$ 的前推，则乘积权的奇异积分为 $g_w(t)^2\,\mathrm{d}t$。所述渐近式与一阶矩的格点估计给出
$$\liminf R(A)/A\ge \int_D w-\frac12\mathfrak{S}\int_0^1 g_w(t)^2\,\mathrm{d}t.$$
齐性给出：当 $0\le t\le1$ 时 $\operatorname{vol}\{\mathbf{x}\in D:f(\mathbf{x})<t\}=\lambda t$。因此递增到 $\mathbf{1}_D$ 的光滑截断在 $(0,1)$ 中几乎处处满足 $g_w(t)\uparrow\lambda$。所述下界由单调收敛得到。

对数值不等式，记 $M_p=\#\{F=0\pmod p\}$。当 $p\ne3$ 时，模 $p$ 的非零解是光滑的，而被 $p$ 整除的向量对密度贡献 $p^{-3}\sigma_p$。因此
$$\sigma_p=\frac{M_p-1}{p^5(1-p^{-3})}.$$
在 $p=3$ 处，本原向量至少有一个单位坐标。在任何单位类 $r+3\mathbb{Z}_3$ 上，立方映射一致地映到 $r^3+9\mathbb{Z}_3$，因为 $((r+3u)^3-r^3)/9$ 的导数是一个单位，且在模 3 下是置换。模 9 的立方以相等的质量取值 $0,1,-1$。$(1+z+z^{-1})^6$ 的常数项为 141，其中包括全零剩余向量。于是 $\sigma_3=9(141-1)3^{-6}/(1-3^{-3})=70/39$。

为清晰起见，以下有限计算只用整数。对每个 $p\le2000$、$p\ne3$，构造向量 $b_j=\#\{u\bmod p:u^3=j\}$ 及其循环卷积 $t=b*b*b$。则 $M_p=\sum_j t_j^2$。把这些展示的有理因子相乘得到
$$3.34949<\prod_{p\le2000}\sigma_p<3.34950.$$
对 $p\equiv2\pmod3$，立方在模 $p$ 下是双射，故 $M_p=p^5$。对 $p\equiv1\pmod3$，令 $S(a)=\sum_{x\bmod p}\exp(2\pi iax^3/p)$。对 $a\ne0$，两个三次 Gauss 和给出 $|S(a)|\le2\sqrt p$，而正交性给出 $\sum_{a\ne0}|S(a)|^2=2p(p-1)$。于是 $M_p=p^5+p^{-1}\sum_{a\ne0}|S(a)|^6\le p^5+32p^3$。贡献最后一项的素数为 $1\pmod6$。取 $M=2000$，与积分比较给出
$$\sum_{p>M}\log\sigma_p\le 32\left(M^{-2}+(6M)^{-1}\right)+M^{-2}.$$
于是 $\mathfrak{S}<3.36$。取 $m=10^4$ 与 $U=\frac{m}{6}\prod_{j=1}^{m-1}\left(\frac{3j}{3j+1}\right)^3$，gamma 函数的对数凸性给出 $U(m/(m+1/3))^2\le\lambda\le U$，故 $0.11867<\lambda<0.11869$。函数 $x-1.68x^2$ 在此区间上递增，且其在 $0.11867$ 处的值超过 $0.095$。 □

此计算只需要在正腔室内光滑截断乘积上的渐近式。即使只是那里互异对的单侧估计，只要具有相同的主常数，也已足够。

#### 13.1 同余强制的贡献（The contribution forced by congruences）

同余既改进条件下界，也改进无条件上界。令 $g$ 为 $[0,\infty)$ 上的连续分段线性函数，它在 $0,1,2$ 处取值 $0$，在整数 $j\ge3$ 处取值 $\binom{j-1}{2}$。它是凸的。按 (46) 的记号令 $D_m(a)=n_m(a)/m^2$，并给模 $m$ 的各个剩余类相等的权。在命题 13.1 的假设下，
$$\liminf_{A\to\infty}\frac{R(A)}{A}\ge\lambda-\frac12\mathfrak{S}\lambda^2+\frac1m\sum_{a\bmod m}g(\lambda D_m(a))>0.09521 \tag{47}$$
其中模数取 (46) 中所用者。不需要对猜测渐近式作算术级数加强。

事实上，对非负整数 $j$ 有 $\mathbf{1}_{j>0}=j-\binom{j}{2}+g(j)$。取命题中的光滑截断 $w$，以权为概率独立地保留每个三元组。把该恒等式应用于某个目标处被保留的三元组个数，再对 $g$ 使用 Jensen 不等式。被保留三元组存在的概率至多等于可表示性的指示函数。在固定的类 $a\bmod m$ 中，第二次应用 Jensen 给出每个目标至少 $g\left(D_m(a)\int_D w\right)+o_{m,w}(1)$ 的贡献，来自最后一项。事实上，在有限多个剩余盒中计数三元组，给出其一阶矩 $\left(\int_D w\right)n_m(a)A/m^3+o_{m,w}(A)$。成对项仍由整个腔室上的原猜测估计。如前面那样让截断递增到其示性函数。在有限计算中，对 $j=\lfloor u\rfloor\ge2$ 有 $g(u)=(j-1)(u-(j+2)/2)$。用于上界估计的同一批循环卷积给出
$$\frac1m\sum_{a\bmod m}g(0.11867D_m(a))=\frac{313405679203461203128382573611121}{1512212787477055855766805750374400000}>0.00020724.$$
用 $\mathfrak{S}<3.36$ 便得到 (47)。

这些同余改进有一个公共极限。给 $\widehat{\mathbb{Z}}$ 以 Haar 概率并取 $m_j=j!$。非负变量 $D_{m_j}$ 构成一个鞅：在任一固定类之上的各剩余类上取平均，会以适当的体积因子恢复其三元组计数。它们的二阶矩为
$$\mathbb{E}D_m^2=m^{-5}\#\{(\mathbf{x},\mathbf{y})\bmod m:f(\mathbf{x})=f(\mathbf{y})\}.$$
沿 $j!$ 它们递增到 $\mathfrak{S}$。对每个素数，局部均方通过条件期望从 1 增到局部因子，中国剩余定理给出乘积；收敛乘积及其尾部界已在上文证明。于是 $D_{m_j}\to D_\infty$ 几乎必然且在 $L^2$ 中成立，且 $\mathbb{E}D_\infty=1$、$\mathbb{E}D_\infty^2=\mathfrak{S}$。上界估计递减到 $\mathbb{E}\min(1,\lambda D_\infty)$，而盈余项递增到 $\mathbb{E}g(\lambda D_\infty)$。对后者的收敛使用界 $|g(u)-g(v)|\le(1+u+v)|u-v|$ 与 Cauchy 不等式。每个有限模数都整除某个 $j!$，故这些极限给出了从两个展示的同余不等式可获得的所有改进。

#### 13.2 具有许多本原表示的目标（Targets with many primitive representations）

Hooley [21, Theorem 3] 对三个立方数的非平凡等和得到阶为 $P^3$ 的下界。同余条件化也给出对各个根及其重数的控制。

> **命题 13.2（Proposition 13.2）.** 固定 $j\ge2$ 与三个非空有界开区间 $I_1<I_2<I_3\subset(0,\infty)$。对所有充分大的 $P$，至少 $cP^3$ 个三元组 $\mathbf{x}_i\in PI_i$ 属于 $f$ 的纤维，而这些纤维在同样的这些区间内含有至少 $j$ 个三元组，每个三元组由两两互素的无平方因子整数组成。这里及下文只计数这些三元组，$c>0$ 可依赖于这些区间及 $j$。因此该腔室含有 $\gg P^3$ 个不在 $f(\mathbf{x})=f(\mathbf{y})$ 的诸平面上的本原有理点，且具有六个互异的根。

**证明.** 对素数 $p\equiv1\pmod3$，归一化计数满足
$$p^{-2}\#\{\mathbf{x}\bmod p:f(\mathbf{x})=1\pmod p\}=1+6/p+O(p^{-3/2}).$$
事实上，以三次 Gauss 和 $g$ 与三次特征 $\chi$，$S(a)=g\bar\chi(a)+\bar g\chi(a)$ 对 $a\ne0$ 满足 $S(a)^3=g^3+\bar g^3+3pS(a)$。由于 1 有三个非零立方根，正交性给出该公式。在加上局部无平方因子与两两互素的条件后，归一化计数仍为 $1+6/p+O(p^{-3/2})$。两个零坐标在第一层上至多花费 $O(1)$ 个剩余向量。指定一个零坐标的只有 $O(p)$ 个，而该坐标的升链中模 $p^2$ 消失的仅占 $1/p$。

取这样一些素数的有限集，乘积为 $m$，并要求 $f(\mathbf{x})=1\pmod m$。在其他每个素数 $q$ 处，两个根限制的密度为 $(1-1/q)^3(1+3/q)=1+O(q^{-2})$。无穷乘积为正。初等筛法给出根盒中所有这些密度之积。事实上，在未被选中的素数 $q>L$ 处失败要求 $q^2\mid x_i$，或 $q\mid x_i,x_k$（$i\ne k$）。相应格点界 $O(P^3/q^2)$ 的求和给出对大的 $P$ 一致成立的 $o_{L\to\infty}(P^3)$；大于允许的根或其平方根的素数不可能出现在相应的和中。先用中国剩余定理施加有界条件，再令 $L$ 趋于无穷。

所有得到的目标落在一个长为 $O_I(P^3)$ 的区间内，在所选算术级数中至多有 $C_IP^3/m+O(1)$ 个可用目标。三元组个数与此量之比可以任意大：所选素数处的增益之积发散，因为 $\sum_{p\equiv1\ (3)}1/p=\infty$。固定 $m$ 使该比值超过 $2j$。于是删去所有大小小于 $j$ 的纤维后仍留下 $\gg P^3$ 个三元组。把每个三元组与其纤维中的一个互异三元组配对，便得到 $\gg P^3$ 个本原点。这些区间排除了除相等之外的所有有理配对平面，而互异三元组避开了相等。若两个不同三元组共享一个根，删去该根便留下两个正立方数的非平凡等和。Heath-Brown 的界 [16] 给出 $O_\varepsilon(P^{4/3+\varepsilon})$ 个这样的有序四元组，包括其公倍数（由求和计入）。因此只有 $O_\varepsilon(P^{7/3+\varepsilon})$ 对共享一个根。本原性与正性固定了射影尺度。 □

具有 $j$ 个此类表示的互异目标个数无条件地为 $\gg P^{3-0.24871567}$。在此断言及下面两个条件界中，所有根都还可以取成 $P^\eta$-光滑的，对任意预先给定的 $\eta>0$。

为施加光滑性，必要时取更小的正 $\eta$，以使用 [40, Theorem 1.2]。存在一个正密度的光滑数子集，它在每个固定剩余类中、也在每个指定区间中都具有自然的相对频率。为完整起见，取有限多个互不相交的素数区间 $(P^{a_i},P^{(1+\omega)a_i})$，满足 $(1+\omega)a_i<\eta$、$\sum a_i=1-\xi$、$0<\xi<\min a_i$，以及 $(1+\omega)\sum a_i<1-\xi/2$。先取它们个数很大，再取 $\xi$ 与宽度很小。令 $d$ 为每个区间取一个素数之积，并使用整数 $dy\in PI$，其中 $y$ 不受限制。余因子为 $O_I(P^\xi)$，小于每个被标记的素数，故每个整数只被计数一次。对任意固定模数 $q$，这些标记都是单位，且每个根类对每个 $d$ 有 $|I|P/(dq)+O(1)$ 个代表。Mertens 定理给出 $\sum_d1/d\to c_\eta>0$，而误差总和为 $O(P^{1-\xi/2})$。因此前述一阶矩筛法与辅助算术级数的选择适用于这个光滑子集；只是其固定的正密度有所改变。

现在对存活的三元组使用 Cauchy 不等式，用到 [40, Theorem 1.2] 的混合六阶矩 $O(P^{3+0.24871567})$。由正交性，当三个根都光滑时这界定了碰撞数，因为该定理允许每边有一个根不受限制。所得目标界通过把固定区间缩放至 $f\le A$，可推出到 $A$ 为止有 $\gg A^{0.91709477}$ 个互异目标。在 Hooley–Heath-Brown 与 Wang 假设下的普通六阶矩分别给出 $\gg_\varepsilon P^{3-\varepsilon}$ 与 $\gg P^3$ 个互异目标。在每种情形下都可以删去 $O_\varepsilon(P^{7/3+\varepsilon})$ 个目标——它们在这些区间内有两个互异三元组共享一个根。特别地，正密度假设对每个固定重数 $j$ 都给出正的下密度，且所有 $3j$ 个光滑根互异。

> **推论 13.3（Corollary 13.3）.** 存在 $c>0$，使得到 $A$ 为止有 $\gg A^{0.91709477}$ 个互异目标，每个都在指定区间内具有至少
> $$\exp\{c\sqrt{\log A}/\log\log A\}$$
> 个表示，其根是无平方因子的光滑整数，在每个三元组内部两两互素，且在所有这些表示之间互异。

**证明.** 令 $C:x^3+y^3+z^3=0$ 为 $\mathbb{P}^2$ 中的曲线。这条椭圆曲线具有由 $\mathbb{Q}(\sqrt{-3})$ 给出的复乘，这一点可由其固定一个点的三阶自同构看出。在好的素数 $p$ 处令 $a_p=p+1-\#C(\mathbb{F}_p)$。CM 等分布定理 [15, Corollary 3.8] 在 $[y/2,y]$ 中提供 $\gg y/\log y$ 个素数满足 $a_p\le-\sqrt p$；可在 CM 域上应用该定理，并舍弃剩余次数大于 1 的素理想。仿射零纤维有 $p^2-(p-1)a_p$ 个向量。要求所有坐标都是单位要删去 $O(p)$ 个向量，因为三条坐标线与该射影曲线的交点至多九个。于是每个这样的素数贡献至少 $1+1/(2\sqrt p)$ 的归一化因子。

取 $y=c_0\log P$，其中 $c_0>0$ 足够小，并令 $m$ 为所选素数之积。记 $G$ 为这些归一化因子之积。则 $m\le\exp(O(y))$ 且 $G\gg\exp(c_1\sqrt y/\log y)$。施加模 $m$ 目标为 0 且三个根都是单位的条件。上述光滑构造给出 $\gg P^3G/m$ 个满足全局无平方因子与互素条件的三元组。我们要在这个增长的模数下细致说明一致性。构造中的余因子区间长度为 $\gg P^{\xi/2}$；因此对模 $q\le P^{\xi/4}$，每个剩余类都一致地含有 $\gg P/(dq)$ 个选择。先筛到某个大的固定 $L$，同时施加 $m$，取 $c_0$ 足够小。对 $L<p\le P^{1/8}$ 且 $p\nmid m$ 的部分，在模 $mp^2$ 下计数不受限制的根。固定盒中的每个根类含 $O(P/(mp^2))$ 个整数，因为 $mp^2=o(P)$。中国剩余定理把被排除的质量界为 $O((P^3G/m)\sum_{p>L}p^{-2})$。其余素数由不受限制的打包花费 $O(P^{3-1/8})$。先取 $L$ 大，再取 $c_0$ 小；下界随之得到。 □

共有 $O(P^3/m)$ 个目标值。删去大小小于某个足够小的固定 $G$ 倍数的纤维后，仍保留 $\gg P^3G/m$ 个三元组。Cauchy 不等式与光滑矩现在给出 $\gg P^{3-0.24871567}/m^2$ 个这样的目标。由于 $3-0.24871567>3(0.91709477)$，$c_0$ 可以在这个严格余量内吸收因子 $m^2$。如上删去 $O_\varepsilon(P^{7/3+\varepsilon})$ 个共享根的目标。取 $P$ 为 $A^{1/3}$ 的足够小的固定倍数（使这些区间适用），结论便成立。

这一同余增益的大小在指数上具有匹配的阶。对每个模数 $m$ 与每个目标，本原根三元组模 $m$ 的归一化密度至多
$$\exp\left(O\left(\frac{\sqrt{\log(3m)}}{\log\log(9m)}\right)\right).$$
事实上，对素数 $p>3$，本原纤维光滑地提升。上面的射影曲线界给出零纤维的 $1+O(p^{-1/2})$。对非零目标，三次 Gauss 估计给出 $1+O(1/p)$，也可从光滑三次曲面减去无穷远曲线。素数 3 通过固定一个单位变量并在每个单位类上提升其立方，在任意深度上贡献一个有界因子。最后，对直到 $\log(3m)$ 的素数与大素数因子分别求 $\sum p^{-1/2}$，使用素数定理及其乘积界。

若允许各个三元组内部有公素因子，则同样数目的互异目标至少具有
$$\exp\{c\log A/\log\log A\} \tag{48}$$
个表示，且所有根仍互异、无平方因子且 $P^\eta$-光滑。证明中改为取每个充分大的素数 $p\in[y/2,y]$ 并规定模 $p^3$ 目标为 0。三个坐标全为单位的解通过从平面三次曲线的光滑提升，给出归一化质量 $1+O(p^{-1/2})$。三个坐标赋值全为 1 的不相交解恰好给出 $(1-1/p)^3$：每个这样的三元组其和都被 $p^3$ 整除。于是每个素数对大 $p$ 至少贡献 $3/2$。乘积模数仍为 $\exp(O(y))$，而增益为 $\exp(\gg y/\log y)$。同一筛法可在每个未被选中的素数处保持两两互素。共享根的界已经包括非本原四元组。

对不受限制的根，这个尺度在指数上也与单同余增益的阶匹配。在深度 $j\ge3$ 处，当目标被 $p^3$ 整除时，一个全可整除的三元组贡献缩放目标在深度 $j-3$ 处的归一化密度。本原提升在远离 3 处每次递归至多贡献 $1+O(p^{-1/2})$，在 3 处贡献有界量。因此归一化计数至多为一个有界因子乘以 $\tau(m)\prod_{p\mid m}(1+O(p^{-1/2}))$。由 $\tau$ 的初等最大阶界得到 $\exp(O(\log(3m)/\log\log(9m)))$。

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

#### 13.5 平方模数下的一个加性问题（An additive question at square modulus）

平方除子问题中剩下的那个短和在素数范围的上端有一个有用的等价描述。令 $p>3$、$H=p^2/Z$，并置
$$U(a)=\sum_{p\nmid n}\exp(-\pi n^2/H^2)e_{p^2}(an^3).$$
从 $(\mathbb{Z}/p^2\mathbb{Z})^\times$ 的两个平方类中各取一个 $r$。对每个与 $p$ 互素的整数 $v$ 及每个满足 $3ry^2\equiv-v\pmod{p^2}$ 的 $y\bmod p^2$，给数对 $(v,y)$ 以权 $g(v)=\exp(-\pi v^2/Z^2)$。对 $q=p,p^2$，令 $E_j(Z;q,r)$ 为满足
$$y_1^3+\cdots+y_j^3\equiv y_{j+1}^3+\cdots+y_{2j}^3\pmod q$$
的有序元组上 $2j$ 个权之积的和。当 $Z$ 已明确时我们也写 $E_j(q,r)$。于是对 $j=2,3$，
$$\frac{Z^{2j}}{p^{2j+2}}\sum_{a\bmod p^2}^*|U(a)|^{2j}=\frac12\sum_r\left(E_j(p^2,r)-p^{-1}E_j(p,r)\right). \tag{50}$$

事实上，写 $a=rt^2$ 并模 $p^2$ 补全高斯。在频率 $v$ 处，对原变量在其剩余类的 $p$ 个升链上求和，除 $3ax^2+v=0\pmod p$ 外皆为零。对单位 $x$，这迫使 $p\nmid v$。于是该类模 $p^2$ 有唯一的驻定升链。取 $y=tx$，该完全和变为
$$p\sum_{3ry^2\equiv-v\ (p^2)}e_{p^2}(-2rt^{-1}y^3).$$
Poisson 求和乘以 $H/p^2$ 并提供权 $g(v)$。每个 $a$ 作为 $rt^2$ 出现两次，而 $-2rt^{-1}$ 随 $t$ 恰好遍历一次单位频率。由正交性，对全部频率求和为 $p^2E_j(p^2,r)$，而对 $p$ 的倍数求和为 $pE_j(p,r)$。由于 $H/p=p/Z$，这便证明了 (50)。

在 $L\asymp Z^{3/2}$ 附近，对大 $Z$ 有 $Z<p$。此时每个剩余 $y^3\bmod p$ 的总权为 $O(1)$，因为它至多指定三个 $y\bmod p$ 的剩余，每个又固定 $v\bmod p$，而这样的 $v$ 只有唯一的该根升链。一个模 $p$ 的类中的高斯质量为 $O(1+Z/p)$。总质量为 $O(Z)$，故固定前 $2j-1$ 个数对便给出 $E_j(p,r)\ll Z^{2j-1}$。特别地，$\sum_{L\le p<2L}\sum_r p^{-1}E_3(p,r)\ll Z^5$。于是 $\sum_{L\le p<2L}\sum_r E_3(p^2,r)$ 中低于 $Z^6$ 的幂节省，等价于命题 13.5 在该尺度下单位六阶矩中低于 $L^8$ 的幂节省。在那里 SF 只需其中任一界成立即可。所需的节省（在对数因子范围内）平均到每个素数为低于 $Z^{9/2}$。这一表述保留了原有的相切关系：满足三次关系的元组通过取六个平方给出一个法超平面。所寻求的增益在于这样的平方类落在短区间中的频率。文献 [22] 中研究的模根加性能量在素模数下提供了一个比较。这里根变量上的立方与第二个 $p$ 进数位都进入同余式。

Wang [34, Proposition 9.11] 证明了：四元 Fermat 对偶的平方除子猜想蕴含所有至少四个变量的对角三次曲面的相应猜想。这里四阶矩也识别了尺度以及模 $p$ 约化时损失掉的那部分贡献。对带权剩余 $y^3\bmod p^2$，Young 卷积不等式与质量界 $O(Z)$ 推出
$$E_3(p^2,r)\ll Z^2E_2(p^2,r).$$
因此若对某个 $\eta>0$ 有 $\sum_{p\asymp L,r}E_2(p^2,r)\ll Z^{4-\eta}$，便足以处理 $L\asymp Z^{3/2}$。两个平方类中至少有一个质量为 $\gg Z$，因为每个与 $p$ 互素的 $v$ 都在其中一个类中出现。对 $p$ 个剩余类应用 Cauchy 不等式给出
$$\sum_{L\le p<2L}\sum_r E_j(p,r)\gg_j Z^{2j}/\log L\qquad(j=2,3).$$
于是，即使只保留第一个 $p$ 进数位的最佳估计，也无法通过这一检验给出所需的幂节省。

对 $Z<p$，$E_2(p^2,r)$ 中支撑在可被 $p$ 整除的数对和上的部分为 $O(Z^2)$。事实上，对固定的 $y_1$，条件 $y_1^3+y_2^3=0\bmod p$ 至多允许三个 $y_2$ 剩余。每个固定 $v_2\bmod p$。由于 $Z<p$，其升链 $v_2$ 的总高斯权有界，而对每个这样的 $v_2$，提升该剩余 $y_2$ 是唯一的。相关数对的总质量为 $O(Z)$，其平方界定了能量的这一部分。对端点素数求和后界为 $O(LZ^2)$。对一般的 $Z$，同样的论证给出每个素数 $O(Z^2(1+Z/p)^2)$。

对单位的数对和 $t$，置 $b=-3r$ 与 $\lambda=b^{-3}$ 模 $p^2$。$t$ 处的质量恰等于与 $p$ 互素的整数对 $(v_1,v_2)$ 在下列同余式上按权的个数：
$$(t^2-\lambda(v_1^3+v_2^3))^2=4\lambda^2v_1^3v_2^3\pmod{p^2}. \tag{51}$$
事实上，令 $X_i=y_i^3$，则 $X_i^2=\lambda v_i^3$。反之，置 $X_1=(t^2+\lambda v_1^3-\lambda v_2^3)/(2t)$、$X_2=t-X_1$，该同余式给出所需的两个平方。再由 $y_i=bX_i/v_i$ 恢复唯一的数对，满足 $by_i^2=v_i$ 与 $y_i^3=X_i$。因此剩下的四阶矩关乎曲线 (51) 上短区间计数随 $t$ 在精度 $p^2$ 下遍历单位时的分布。

为作说明，取锐截断 $|v|\le\lfloor p^{2/3}\rfloor$ 与 $r=1$。这些计数可通过提升一个平方根的第一位、并在 $\mathbb{Z}/p^2$ 上对整数重数作卷积来复现。

| $p$ | $\lfloor p^{2/3}\rfloor$ | 根对 | $E_2(p^2,1)$ | $E_3(p^2,1)$ |
|---|---|---|---|---|
| 499 | 62 | 124 | 47148 | 43547740 |
| 743 | 82 | 164 | 81708 | 100896080 |
| 1009 | 100 | 220 | 147036 | 269787280 |

该计算覆盖了单个素数以及一致区间权重。用这一途径证明 SF 需要一个在素数范围上端一致成立的均值估计。

> **命题 13.6（Proposition 13.6）.** 在 $L\asymp Z^{3/2}$ 处，$\sum_{p\asymp L}\sum_r E_2(p^2,r)$ 中使四个非零整数 $v_i$ 在 $\mathbb{Q}^\times/\mathbb{Q}^{\times2}$ 中线性相关的那些项贡献 $O_\varepsilon(Z^{7/2+\varepsilon})$。四变量对偶形式在 $\mathbb{Z}$ 上为零的那部分满足同样的估计。因此四阶矩判据中只剩独立的平方类。

**证明.** 在 $W=Z\log(2Z)$ 处截断高斯，误差为 $O_A(Z^{-A})$，对任意固定的 $A$。被略去的质量可通过不计同余式而对四个权重求和来界定，因为对固定的 $p,r$，每个单位 $v_i$ 至多有两个根。定义十二次整系数多项式
$$D_4(\mathbf{v})=\prod_{\epsilon_2,\epsilon_3,\epsilon_4=\pm1}\left(\sqrt{v_1^3}+\epsilon_2\sqrt{v_2^3}+\epsilon_3\sqrt{v_3^3}+\epsilon_4\sqrt{v_4^3}\right).$$
独立的变号使该乘积不变。因此它是 $v_i$ 的多项式，且与分支无关。每个能量元组都满足 $p^2\mid D_4(\mathbf{v})$：代入 $v_i=-3ry_i^2$ 并利用齐性与三次关系即可。

若 $D_4(\mathbf{v})\ne0$，则整除其值的二进范围素数只有 $O(1)$ 个，因为 $|D_4(\mathbf{v})|\ll W^{12}$。每个这样的素数允许所有分支的 $O(1)$ 种选择。线性相关给出 $j$ 个坐标的一个非空子集，其乘积为有理平方。其绝对值为整数平方 $m^2\le W^j$。对固定的 $m$，由除数界有 $O_\varepsilon(W^\varepsilon)$ 种分解为 $j$ 个带符号整数的有序分解。该子集的总贡献为 $O_\varepsilon(W^{4-j/2+\varepsilon})$。

若 $D_4(\mathbf{v})=0$，写 $v_i=d_in_i^2$，其中 $d_i$ 为带符号的无平方因子整数、$n_i\ge1$。来自不同有理平方类的平方根线性无关，这可对其在 $\mathbb{Q}$ 上的多二次扩域施加特征投影看出。因此 $v_i^{3/2}$ 的消失带符号和分裂为若干 $d_i$ 相同的块，每块大小至少二。两个大小为二的块迫使每块内两个 $n_i$ 相等，并允许 $O(W^2)$ 个向量。单个块要求 $\sum_i\epsilon_in_i^3=0$。对 $1\le n_i\le T$，每个符号模式有 $O_\varepsilon(T^{2+\varepsilon})$ 个解。当两种符号都出现时，可把一对同号项放在一边并固定其余两个变量；正整数 $m$ 表为 $a^3+b^3$ 的方式有 $O_\varepsilon(m^\varepsilon)$ 种，因为 $a+b$ 整除 $m$，其值又确定了关于 $a,b$ 的二次方程。全同号的模式不贡献。对公共的带符号无平方因子 $d$ 求和 $T=(W/|d|)^{1/2}$ 给出 $O_\varepsilon(W^{1+\varepsilon})$。于是整数零那部分有 $O(W^2)$ 个向量，每个在素数、分支上贡献 $O(L)$。两部分都满足所述界。 □

**命题 13.4 证明的完成.** 令 $Z^{9/10}\le L\le Z^{3/2}$。我们使用全部单位分子。在前述高斯截断之后有 $O(W^4)$ 个四元组。每个满足 $D_4(\mathbf{v})\ne0$ 的四元组对 $O(1)$ 个素数 $p\asymp L$ 有贡献，因为 $0<|D_4(\mathbf{v})|\ll W^{12}$ 且 $p^2$ 整除它。$O(W^2)$ 个整数零点中的每一个可对 $O(L)$ 个素数有贡献。对每个素数有两个平方类，且每个四元组只有有界多个根选择。于是取 $j=2$，由 (50) 并利用 $L\le Z^2$ 得到
$$\sum_{L\le p<2L}\sum_{a\bmod p^2}^*|U_{p,Z}^\times(a)|^4\ll_\varepsilon (L/Z)^4L^2(Z^{4+\varepsilon}+LZ^{2+\varepsilon})\ll_\varepsilon L^6Z^\varepsilon.$$
上面所用的经典 Weyl 不等式在此范围中对每个单位 $a$ 都成立。去掉 $p$ 的倍数花费 $O(1+H/p)$。取 $H=p^2/Z$，这给出
$$\max_a^*\frac{|U_{p,Z}^\times(a)|^4}{p^4}\ll_\varepsilon Z^\varepsilon\left(\frac{p^2}{Z^4}+\frac{p^2}{Z^3}+\frac1Z+p^{-4}+Z^{-4}\right).$$
对此界取平方根并应用四阶矩，得到
$$\sum_{L\le p<2L}\sum_{a\bmod p^2}^*|U_{p,Z}^\times(a)|^6\ll_\varepsilon Z^\varepsilon L^8(L/Z^{3/2}+Z^{-1/2}).$$
在命题 13.5 中，其余各项在整个范围内为 $O_\varepsilon(Z^{11/2+\varepsilon})$。这证明了所述的 $Z^\varepsilon(Z^{9/2}L+Z^{11/2})$ 界。对较小的 $L$，切片估计为 $O(Z^6L^{-1/9})$。对固定的 $\eta>0$ 与 $L\le Z^{3/2-\eta}$，在上部范围取 $\varepsilon<\min(\eta,1/2)/2$ 便得到所需的 $L$ 的幂。

在 $L\asymp Z^{3/2}$ 处，这一无条件估计允许一个 $Z^{6+\varepsilon}$ 阶的项。那里的幂节省，或者一个随 $\eta$ 趋于零而一致成立的单一指数，仍未解决。

#### 13.6 平方除子筛中邻近的可因子分解分母（Nearby factorable denominators in the square-divisor sieve）

在筛的上端，一个既约分母 $p^2$ 落在立方和的经典 Weyl 范围内。第二个有理逼近的分母可以有三个互素因子，从而可用 Heath-Brown 的估计 [18, Theorem 2]。下述结果刻画出这一途径仍可能遇到 Weyl 指数的那些频率。

置 $Q=p^2$、$u=10^{-6}$ 与 $M=\lfloor Q^{1/1000}\rfloor$。令 $\mathcal{D}(Q)$ 由这样的整数 $q=q_1q_2q_3$ 组成：
$$Q^{2/7}<q_1\le2Q^{2/7},\qquad Q^{5/21}<q_2\le2Q^{5/21},\qquad Q^{10/21-u}<q_3\le2Q^{10/21-u},$$
其中 $q_1,q_2$ 为素数，$q_3$ 无平方因子，且各因子两两互素。称单位 $a\bmod Q$ 为例外分子，若区间 $[1,M]$ 完全错过了所有 $q\in\mathcal{D}(Q)$ 对应的剩余 $aq\bmod Q$。

> **命题 13.7（Proposition 13.7）.** 对所有充分大的 $p$，例外分子有 $O(Q^{1-10^{-5}})$ 个。若 $p\le2Z^{3/2}$ 且 $a$ 非例外，则 13.5 节中的单位高斯立方和 $U(a)$ 满足 $|U(a)|\ll p^{1-u/4}$，且对 $H=Q/Z\ge1$ 一致成立。于是对 $Z^{7/5}\le L\le Z^{3/2}$ 有
> $$\sum_{L\le p<2L}\ \sum_{\substack{a\bmod p^2\ \text{单位}\\a\ \text{非例外}}}|U(a)|^6\ll_\varepsilon L^{8-u/2+\varepsilon}.$$

**证明.** 给每个分母以权 $w(q)$，等于它按所示类型分解的方式数。当 $Q$ 充分大时所有这些分母都小于 $Q$。记 $A=\sum w(q)=Q^{1-u+o(1)}$。素数定理与初等无平方因子密度估计给出下界，因为从第三个区间中剔除 $q_1$ 或 $q_2$ 的倍数，每个素数对花费 $O(q_3/q_2+q_3/q_1+1)$，这里的 $q_3$ 指其尺度。又由除数界有 $\sum w(q)^2\ll_\varepsilon AQ^\varepsilon$。把 $w$ 视为模 $Q$ 的单位群 $G$ 上的函数。对 $G$ 的每个非主特征 $\chi$，
$$|\widehat{w}(\chi)|\ll AQ^{-1/30}. \tag{52}$$
对本原特征，使用长度为 $B$ 的区间上的 $r=2$ Burgess 估计 $\ll_\varepsilon B^{1/2}Q^{3/16+\varepsilon}$ [7]。非本原非主特征来自模 $p$ 的特征，同样的估计以较小的模数适用。把无平方因子示性函数写为 $\sum_{d^2\mid n}\mu(d)$。取 $Y=Q^{10/21-u}$，$d\le Q^{1/25}$ 的项贡献 $\ll_\varepsilon Y^{1/2}Q^{3/16+\varepsilon}$，而 $d>Q^{1/25}$ 花费 $O(YQ^{-1/25}+\sqrt Y)$。被剔除的两个素数中任一个的倍数都由前面的初等界覆盖。对两个素数坐标求和便证明了 (52)。

令 $J$ 为 $G$ 中 $[1,M]$ 的示性函数，并置 $R(a)=\sum_qw(q)J(aq)$。它在 $G$ 上的均值为 $\mu=AM/|G|$。Parseval 给出
$$\frac1{|G|}\sum_{a\in G}\frac{|R(a)-\mu|^2}{\mu^2}=\frac1{A^2M^2}\sum_{\chi\ne1}|\widehat{w}(\chi)|^2|\widehat{J}(\chi)|^2.$$
满足 $|\widehat{J}(\chi)|\le M^{99/100}$ 的特征贡献 $O_\varepsilon(Q^{u+\varepsilon}M^{-1/50})$。剩下 $O_\varepsilon(Q^{0.022+\varepsilon})$ 个特征。事实上，999 个不超过 $M$ 的整数之积都小于 $Q$，故由正交性与除数界有 $\sum_\chi|\widehat{J}(\chi)|^{1998}\ll_\varepsilon Q^{1+\varepsilon}M^{999}$。由 Markov 不等式得到所述计数。它们的归一化贡献由 (52) 为 $O_\varepsilon(Q^{0.022-2/30+\varepsilon})$。取 $\varepsilon>0$ 足够小即证得第一个断言。

对非例外的 $a$，写 $aq-bQ=h$，$1\le h\le M$。约化 $b/q$ 去掉 $g=(b,q)\mid h$。两个素数 $q_1,q_2$ 都超过 $M$，故约化后的分母有相同的两个素因子与第三个因子 $q_3/g$，后者仍无平方因子。记 $q'=q/g$，并写 $q_3'=q_3/g$。先考虑长度 $Q^{2/3-u/3}\le t\le CQ^{2/3}\log Q$（$C$ 固定）处的锐和 $S(a/Q,t)=\sum_{n\le t}e_Q(an^3)$。此时 $t\le q'\le t^{3/2}$ 且 $t\le\min(q_1q_3',q_2q_3')$。Heath-Brown 定理给出
$$|S(a/Q,t)|\ll_\varepsilon\left(1+\frac{t^3h}{Qq}\right)Q^\varepsilon\left(t^{1/2}q_1^{1/2}+t^{1/4}(q'q_2)^{1/4}+t^{1/4}(q')^{1/4}(q_3')^{1/8}\right).$$
括号中的三项都 $\ll_\varepsilon Q^{10/21+\varepsilon}$，逼近因子 $\ll_\varepsilon Q^{1/1000+u+\varepsilon}$，故整个表达式为 $O(Q^{0.48})$。对较小的 $t$，精确分数 $a/Q$ 的普通立方 Weyl 不等式给出
$$|S(a/Q,t)|\ll_\varepsilon Q^\varepsilon\left(tQ^{-1/4}+t^{3/4}+t^{1/4}Q^{1/4}\right)\ll Q^{1/2-u/8}.$$
这里 $H\le2^{2/3}Q^{2/3}$，故部分求和把这些界用于高斯。去掉 $p$ 的倍数花费 $O(1+H/p)$。这便证明了所述的界。 □

命题 13.4 证明完成处的全单位四阶矩为 $O_\varepsilon(L^6Z^\varepsilon)$。把它乘以这些分子上逐点界的平方，便证明了那个六阶矩估计。

因此命题 13.5 中未解决的那部分贡献可限制到这样的分子上：对每个 $1\le h\le M$，剩余 $ha^{-1}$ 都避开所指出的三因子集合。对该例外集的大小估计关乎计数测度。余下的筛法问题关乎其四次方权重。

#### 13.7 倒数系数均值的素数项（The prime terms of the reciprocal-coefficient mean）

记 $V$ 为 Fermat 三次四重体、$D=F^\vee$，并令 $\mu_{\mathbf{c}}(n)$ 为 $1/L(s,V_{\mathbf{c}})$ 的系数，其中中间上同调已归一化为权零。Wang 光滑均方中的素数项满足如下无条件界。

> **命题 13.8（Proposition 13.8）.** 对 $2\le M\le Z$ 与任意系数 $|b_p|\le1$，
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{M\le p<2M}b_p\mu_{\mathbf{c}}(p)\right|^2\ll Z^6M.$$

对 [34, Conjectures 6.4, 6.7] 中 $\Phi_{\mathbf{c},1}$ 的素数系数，同样的估计成立。

**证明.** 略去 $V$ 的有限多个坏约化素数。在 $\mathbb{F}_p^6$ 上置
$$f_p(\mathbf{c})=p^{-3/2}\sum_{\mathbf{x}\in V(\mathbb{F}_p)}(\mathbf{1}_{\mathbf{c}\cdot\mathbf{x}=0}-1/p).$$
对 $p\nmid D(\mathbf{c})$，光滑三维簇的迹公式给出 $\mu_{\mathbf{c}}(p)=f_p(\mathbf{c})+O(p^{-1/2})$：射影空间部分的贡献为 $\#\mathbb{P}^3(\mathbb{F}_p)$，且 $\#V(\mathbb{F}_p)=\#\mathbb{P}^4(\mathbb{F}_p)+O(p^2)$。$\Phi_{\mathbf{c},1}$ 的归一化素数系数与 $\mu_{\mathbf{c}}(p)$ 也相差 $O(p^{-1/2})$。这些误差对每个 $\mathbf{c}$ 之和为 $O(\sqrt M)$。

先以 $f_p$ 在整个盒上界定均方。置 $W_0(\mathbf{x})=e^{6\pi}e^{-\pi\|\mathbf{x}\|_2^2}$，它在 $[-1,1]^6$ 上至少为 1。把整个非负量 $|\sum_pb_pf_p(\mathbf{c})|^2$ 乘以 $W_0(\mathbf{c}/Z)$，对 $\mathbf{c}\in\mathbb{Z}^6$ 求和，再展开，使用精确的 Fourier 恒等式
$$f_p(\mathbf{c})=p^{-5/2}\sum_{\substack{\mathbf{h}\bmod p,\ \mathbf{h}\ne0\\F(\mathbf{h})=0}}e_p(\mathbf{c}\cdot\mathbf{h}).$$
共有 $O(p^5)$ 个频率，故 Parseval 给出 $\sum_{\mathbf{c}\bmod p}|f_p(\mathbf{c})|^2\ll p^6$。模 $p$ 的任一剩余类上的高斯质量为 $O((1+Z/p)^6)$；由于 $p\le2Z$，每个带权对角元给出 $O(Z^6)$。对不同的 $p,q$，Fourier 项由整数向量 $\mathbf{t}\equiv q\mathbf{h}-p\mathbf{k}\pmod{pq}$ 参数化。这样的向量至多指定一对频率，且必须满足 $pq\mid F(\mathbf{t})$。零向量不可能出现。由 Poisson 求和，非对角贡献的绝对值为至多
$$\ll Z^6M^{-5}\sum_{p\ne q}\sum_{\substack{\mathbf{t}\ne0\\pq\mid F(\mathbf{t})}}\exp(-c\|\mathbf{t}\|^2/T^2),\qquad T=M^2/Z.$$
对 $F(\mathbf{t})\ne0$ 与 $\|\mathbf{t}\|\le2^jT$，由于 $T\le M$，整除 $F(\mathbf{t})$ 的有序素数对至多有 $O((1+j)^2)$ 个。所得和连同前面的因子为 $O(Z^6M^{-5}T^6)$，其中在 $T<1$ 时也用高斯衰减。这是 $O(M^7)$。在 $F(\mathbf{t})=0$ 处，Hua 八阶矩与四阶矩给出，只要该球半径至少为一，其中非零整数向量至多有 $O_\varepsilon((2^jT)^{7/2+\varepsilon})$ 个。对 $T\ge1$ 总贡献为 $O_\varepsilon(Z^6M^{-3}T^{7/2+\varepsilon})$，而对 $T<1$ 可取 $T$ 的任意高次幂。于是这些项也贡献 $O(Z^6M)$。

剩下的要在截面的坏素数处作比较。对 $\mathbf{c}\not\equiv0\pmod p$，每个超平面截面至多有孤立奇点，因为 Gauss 映射 $[x_i]\mapsto[x_i^2]$ 的纤维有限。奇异完全交的点计数界 [20] 在那里给出 $f_p(\mathbf{c})\ll\sqrt p$。在 $\mathbf{c}\equiv0\pmod p$ 处有 $f_p(0)\ll p^{5/2}$。实际的归一化局部系数在所有情形下都由 [34, (3.2)–(3.3)] 所界。因此坏素数处的修正被
$$C(\sqrt M\,\mathbf{1}_{p\mid D(\mathbf{c})}+M^{5/2}\mathbf{1}_{p\mid\mathbf{c}})$$
所界。若 $2M\le\sqrt Z$，对 $p$ 以及对不同素数的 $pq$ 作完全剩余计数，给出 $\#\{\mathbf{c}:p\mid D(\mathbf{c})\}\ll Z^6/p$ 与双素数界 $\ll Z^6/(pq)$。这里 $D$ 模 $p$ 有 $O(p^5)$ 个零点。对坐标可除性指示函数，在同样的界中使用 $p^6$ 与 $(pq)^6$。展开平方后，它们的总和为 $O(Z^6M)$。在互补范围内，每个满足 $0<|D(\mathbf{c})|\ll Z^{\deg D}$ 的 $\mathbf{c}$ 在 $[M,2M)$ 中只有 $O(1)$ 个素因子。Cauchy 不等式于是把修正归结为同样的单素数计数，而后者对 $p\le2Z$ 仍成立。 □

Wang 猜测的 $\Phi_{\mathbf{c},1}$ 光滑均值可到 $N=Z^3$，且包含合数指标。在非对角计算中，无限制的几何迹在原点处等于 $f_p(0)\asymp p^{5/2}$。带正的素数权重时，这一单个被排除的向量已对扩展均值贡献 $M^7/(\log M)^2$ 阶的量。超出盒尺度的估计必须在取 Fourier 绝对值之前去掉这种集中。

#### 13.8 倒数均值中的粗糙模数（Rough moduli in the reciprocal mean）

素数均值可推广到所有具有大素因子的模数，包括素数幂。写 $P^-(1)=\infty$，并令 $P^-(n)$ 为 $n>1$ 的最小素因子。令 $a_{\mathbf{c}}(n)$ 表示 $\mu_{\mathbf{c}}(n)$ 或 [34, (1.6)] 中 $\Phi_{\mathbf{c},1}$ 的系数。

> **定理 13.9（Theorem 13.9）.** 对每个固定的 $0<\eta<1$、$2\le M\le Z$ 与 $|b_n|\le1$，
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{\substack{M\le n<2M\\P^-(n)\ge Z^\eta}}b_na_{\mathbf{c}}(n)\right|^2\ll_\eta Z^6M.$$

**证明.** 可取 $Z$ 相对 $\eta$ 充分大，使这些粗糙素数对 $V$ 都是好约化。对无平方因子 $n$ 置 $f_n=\prod_{p\mid n}f_p$，其中 $f_p$ 如命题 13.8 的证明中所定义。先考虑整数仿射算术级数 $\mathbf{c}=\mathbf{a}+d\mathbf{z}$。对 $\mathbf{a},d$、$1\le B\le X\le2Z$ 与 $|u_n|\le1$ 一致地，我们断言
$$\sum_{\|\mathbf{z}\|_\infty\le X}\left|\sum_{\substack{B\le n<2B,\ n\ \text{无平方因子}\\(n,d)=1,\ P^-(n)\ge Z^\eta}}u_nf_n(\mathbf{a}+d\mathbf{z})\right|^2\ll_\eta X^6B. \tag{53}$$
该断言允许边与 $X$ 相当的盒，以及下端点介于 $1/2$ 与 $1$ 之间的区间。对每个 $p$，$|f_p|^2$ 的均值为 $p^{-5}\#\{\mathbf{h}\ne0:F(\mathbf{h})=0\}=1+O(p^{-2})$（由光滑射影计数可得）。它界定了 $|f_p|^2$ 的所有归一化 Fourier 系数的绝对值。于是这些界在任意素数集上的乘积有界。在展开之前用 $W_0(\mathbf{z}/X)$ 优控 (53) 中完整的非负平方。由于 $(n,d)=1$，该算术级数置换模 $n$ 的类，完全平方和为 $O(n^6)$。每个类上的高斯质量为 $O((1+X/n)^6)$。因 $n\le2X$，完成后的对角为 $O(X^6B)$。平移盒的中心不改变以上任一个界。

对不同 $n,m$，写 $g=(n,m)$、$n=gu$、$m=gv$、$Q=B/g$，故 $u,v\asymp Q$。在 $g$ 的素因子处取前面关于 $|f_p|^2$ 的 Fourier 系数的界。在 $uv$ 的每个素因子处，归一化 Fourier 系数在 $F$ 的非零零点上为 $p^{-5/2}$，在其余处为零。算术级数中的平移引入绝对值为 1 的相位，其伸缩以纯量置换这些频率。对带权项应用 Poisson 求和，把非对角协方差的绝对总和界为
$$X^6\sum_gQ^{-5}\sum_{u,v}\sum_{\substack{\mathbf{t}\in\mathbb{Z}^6\setminus\{0\}\\uv\mid F(\mathbf{t})}}\exp(-c\|\mathbf{t}\|^2/T^2),\qquad T=B^2/(gX).$$
事实上周期为 $guv$，且每个 $\mathbf{t}$ 唯一确定所有局部频率。至少有一个素数只属于 $n,m$ 中的一个，故 $\mathbf{t}=0$ 不贡献。这里 $u,v$ 互素，所示的所有除子都是 $Z^\eta$-粗糙的。当 $0<|F(\mathbf{t})|\ll(2^jT)^3$ 时，合格的有序对 $(u,v)$ 至多 $\exp(O_\eta(1+j))$ 个：把整除 $F(\mathbf{t})$ 的每个粗糙素数分配给 $u$、$v$ 或两者皆不。高斯因子吸收此界。非零值的贡献至多为
$$\ll_\eta X^6\sum_gQ^{-5}T^6\ll_\eta B^7\sum_{\substack{g\le2B\\P^-(g)\ge Z^\eta}}1/g\ll_\eta B^7.$$
对最后这个和，Euler 乘积由 Mertens 定理在 $[Z^\eta,4Z]$ 上界定。当 $T<1$ 时，同一格点高斯界由远离原点的指数衰减同样有效。

当 $F(\mathbf{t})=0$ 时，六阶矩把高斯计数界为 $O(T^{7/2+1/4})$（$T\ge1$），而在 $T<1$ 时可由 $T$ 的任意高次幂界定。对每个 $g$ 有 $O(Q^2)$ 对 $u,v$。由于 $T\le Q$ 且 $Q\ge1/2$，贡献为 $\ll X^6\sum_{g\le2B}(B/g)^{3/4}\ll X^6B$。这证明了 (53)。

在截面的好素数处，迹公式给出 $a_{\mathbf{c}}(p)=f_p(\mathbf{c})+h_p$，其中 $h_p$ 与 $\mathbf{c}$ 无关，且 $h_p=O(p^{-1/2})$。对两种系数选择都成立，因为它们在 $p$ 处的差与 $\mathbf{c}$ 无关。[34, (3.2)–(3.3)] 中的局部权界与上面所用的奇异点计数界给出
$$a_{\mathbf{c}}(p)=f_p(\mathbf{c})+h_p+e_p(\mathbf{c}),\qquad|e_p(\mathbf{c})|\ll\sqrt p\,\mathbf{1}_{p\mid D(\mathbf{c})}+p^{5/2}\mathbf{1}_{p\mid\mathbf{c}}.$$
置 $e_1=1$，并对无平方因子 $s$ 置 $e_s=\prod_{p\mid s}e_p$。在 $D(\mathbf{c})\ne0$ 处满足 $e_s(\mathbf{c})\ne0$ 的粗糙无平方因子 $s$ 只有 $O_\eta(1)$ 个，因为 $|D(\mathbf{c})|\ll Z^{\deg D}$。先用 $f_p+e_p$ 展开无平方因子乘积。在这个有界的 $s$ 集合上用 Cauchy 不等式，把所求的平方均值归结为
$$\ll_\eta\sum_s\sum_{D(\mathbf{c})\ne0}|e_s(\mathbf{c})|^2\left|\sum_{r\asymp M/s}u_{sr}f_r(\mathbf{c})\right|^2,$$
其中 $r$ 无平方因子、粗糙且与 $s$ 互素，$s$ 无平方因子且粗糙。在每个模 $s$ 的剩余类上，用前面指示函数优控的平方之积来界定 $|e_s|^2$。由中国剩余定理，它们在各类上的和至多为 $C^{\omega(s)}s^6$：对素数 $p$，判别式有 $O(p^5)$ 个零点，而全零类的权为 $O(p^5)$。于是对每个类以 $X\asymp Z/s$ 应用 (53)，每个 $s$ 花费 $\ll_\eta Z^6(M/s)C^{\omega(s)}$。这些粗糙的 $s\le2M$ 上 $C^{\omega(s)}/s$ 之和只依赖于 $\eta$ 而有界。阶为一的端点尺度由 (53) 中的单项界覆盖。

现在可以恢复常数 $h_p$：对它们的无平方因子乘积 $h_t$ 作展开。由同一有界 Euler 乘积，Minkowski 不等式在均值的平方根中花费因子 $\sum_t|h_t|/\sqrt t\ll_\eta1$。这建立了无平方因子模数的结论，且对系数可加任意进一步的支撑限制。最后把每个 $n=br$ 唯一地分解，其中 $b$ 平方满、$r$ 无平方因子且 $(b,r)=1$。对粗糙的 $n\le2Z$，由一致局部权界与 Euler 因子的有界次数有 $|a_{\mathbf{c}}(b)|\ll_\eta1$。最后应用一次 Minkowski 不等式花费
$$\sum_{\substack{b\le2M\ \text{平方满}\\P^-(b)\ge Z^\eta}}b^{-1/2}\le\prod_{Z^\eta\le p\le2M}\left(1+\frac{p-1}{1-p^{-1/2}}\right)\ll_\eta1.$$
这完成了证明。 □

> **定理 13.10（Theorem 13.10）.** 存在绝对常数 $C$，使得对 $2\le M\le Z$ 与 $|b_n|\le1$，完整无限制的短均值满足
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{M\le n<2M}b_na_{\mathbf{c}}(n)\right|^2\ll Z^6M(\log(2Z))^C.$$

**证明.** 我们给出替代前述证明中“粗糙性”的两个估计。首先，对每个固定的 $A$ 存在 $C_A$，使
$$\sum_{\substack{\|\mathbf{t}\|_\infty\le T\\F(\mathbf{t})\ne0}}\tau(|F(\mathbf{t})|)^A\ll_A T^6(\log(2T))^{C_A}\qquad(T\ge1). \tag{54}$$
对 $1\le k\le6T^3$ 有 $\tau(k)^A\ll_A\sum_{d\mid k,\ d\le T}\tau(d)^{B_A}$，其中常数 $B_A$。事实上，超过 $T$ 的素因子在 $T\ge2$ 时贡献有界因子。把其余素因子连同重数依次分成乘积至多 $T$ 的极大块。两个相邻块的乘积超过 $T$，故块的个数有界。$\tau$ 的次可乘性便证明了该断言。$F$ 模 $d$ 的零点个数为 $O(d^5)$。在 $p>3$ 处非零零点光滑地提升，在第一层有 $p^5+O(p^3)$ 个本原解。若所有坐标都被 $p$ 整除，提出 $p$ 会把层数降三。在零点数与 $p^{5j}$ 的比值中，这一项对 $j\ge3$ 有乘子 $p^{-3}$，从而在每一层给出局部界 $1+O(p^{-2})$。在 $p=3$ 处，固定模三的一个单位坐标。它在 $x=r+3z$ 上的立方为 $r^3+9(r^2z+3rz^2+3z^3)$，其中括号内的表达式在每一层都是置换。这便一致地界定了本原局部比值；同样的伸缩也界定完整比值。在 $p=2$ 处，每个模二的非零解都有一个单位偏导数。其光滑提升连同零剩余的同一深度三递推，在所有深度给出有界比值（前两层是有限的）。把模 $d\le T$ 的盒补全，并按其 Euler 乘积对 $\tau(d)^{B_A}/d$ 求和，便证明了 (54)。

在 (53) 中，$F(\mathbf{t})\ne0$ 时可能的数对 $u,v$ 的个数由 $\tau(|F(\mathbf{t})|)^2$ 界定。用 (54) 与 $\sum_{g\le2B}1/g\ll\log(2B)$，便得到同样的估计，只是右端多一个 $\log(2Z)$ 的固定幂，且不再要求素因子的下界。$F(\mathbf{t})=0$ 处的论证已经对所有 $g$ 求和。

其次，前述证明的局部误差满足
$$\sum_{a\bmod p}\ \sup_{\substack{\mathbf{c}\equiv a\ (p)\\D(\mathbf{c})\ne0}}|e_p(\mathbf{c})|^2\ll p^5. \tag{55}$$
在 $\mathbb{A}^6$ 中一个余维至少二的闭子集之外，对偶簇的一个点给出只有一个通常二重点、没有其他奇点的截面。为看清这一点，去掉对偶簇的奇异轨迹及其与坐标超平面的交。Gauss 对偶在那里给出唯一的接触点。若其坐标全非零，则 $F$ 的对角 Hessian 非退化，且在其切超平面上的根空间正是接触直线，从而证明了通常性。这些陈述在所有充分大的特征下成立。由唯一性，接触点在 $\mathbb{F}_p$ 上有理。从该点作投影，把截面写成 $x_0Q_2(\mathbf{x})+Q_3(\mathbf{x})=0$，其中 $Q_2$ 是 $\mathbb{P}^3$ 中的光滑二次曲面。曲线 $C=(Q_2=Q_3=0)$ 是光滑的：其两个梯度之间的一个线性依赖会给出原截面的第二个奇点。作为完全交它几何连通，因而几何不可约，且亏格为四。对投影直线上的点计数恰好给出
$$1+\#\mathbb{P}^3(\mathbb{F}_p)-\#Q_2(\mathbb{F}_p)+p\#C(\mathbb{F}_p)=\#\mathbb{P}^3(\mathbb{F}_p)+O(p^{3/2}).$$
因此 $e_p=O(1)$ 在通常单节点轨迹上成立，而该轨迹有 $O(p^5)$ 个点。在对偶的其余 $O(p^4)$ 个非零剩余向量上有 $e_p=O(\sqrt p)$，由孤立奇点处的界得到。原点到平方的贡献为 $O(p^5)$。这证明了 (55)。

对一个固定的非奇异截面，对前述证明中的除子和应用带权 Cauchy，权取 $1/s$：$\sum_{s\mid D(\mathbf{c})}1/s\ll\log(2Z)$。互补的权 $s$ 由 (55) 偿付：模 $s$ 的各剩余类上的平方优控之和现在至多为 $C^{\omega(s)}s^5$ 而非 $C^{\omega(s)}s^6$。剩下的和 $\sum_{s\le2M}C^{\omega(s)}/s$ 贡献对数的一个幂。恢复确定性素数项与平方满部分会经由同样的 Euler 乘积再花费固定的对数幂，因为 $a_{\mathbf{c}}$ 的所有素数幂系数都一致有界：倒数局部因子是次数固定、倒数根有界的多项式。有限多个被排除的素数也可以用有界代价分离出来。这证明了该定理。 □

#### 13.9 盒尺度以下的一个无对数均值（A log-free mean below the box scale）

Wang 的 $\Phi_{\mathbf{c},1}$ 中的两个修正控制来自素数平方与素数处均值的贡献。记其系数为 $A_{\mathbf{c}}(n)$。

> **定理 13.11（Theorem 13.11）.** 固定 $0<\sigma<1$。对任意 $|b_n|\le1$ 与 $2\le M\le Z\exp(-(\log(2Z))^\sigma)$ 有
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{M\le n<2M}b_nA_{\mathbf{c}}(n)\right|^2\ll_\sigma Z^6M.$$

**证明.** 对所有充分大的素数置 $G_{p,0}=1$、$G_{p,1}=f_p$；对 $e\ge2$，令 $G_{p,e}$ 在好约化剩余类上等于 $A_{\mathbf{c}}(p^e)$，在其余处为零。这些函数只依赖于 $\mathbf{c}\bmod p$。存在固定的 $R$，使 $G_{p,e}$ 与 $A_{\mathbf{c}}(p^e)$ 在 $e>R$ 时为零；$e\ge2$ 的那些一致有界。写 $G_n=\prod_{p^e\|n}G_{p,e}$。对剩余向量取期望，有
$$\mathbb{E}G_{p,1}=0,\qquad\mathbb{E}|G_{p,1}|^2=1+O(p^{-2}),\qquad\mathbb{E}G_{p,2}=O(p^{-1}). \tag{56}$$
只有最后一个断言需要额外输入。[34] 的 (6.5)–(6.10) 是无条件有限域估计。无限制倒数在 $p^2$ 处的均值为 $1+O(p^{-1})$，通过零延拓限制到好约化时也是如此。因子 $1/\zeta(2s)$ 减去好约化概率 $1+O(p^{-1})$。$1/L(s,V)$ 的平移贡献 $O(p^{-1})$，因为其素数系数为 $O(p^{-1/2})$，而无限制倒数的受限素数均值为 $O(p^{-1/2})$。

我们断言：$G_n$ 在算术级数 $\mathbf{c}=\mathbf{a}+d\mathbf{z}$（$\|\mathbf{z}\|_\infty\le X$）上满足一个无对数几何均值，其中 $n\asymp B$ 与 $d$ 互素、$B\ge1/2$，只要 $1\le X\ll Z$ 且 $X/B\gg\exp(\frac13(\log(2Z))^\sigma)$。其界为 $O_\sigma(X^6B)$，对算术级数与有界系数一致。展开前，先用在整个格点上插入 $W_0(\mathbf{z}/X)$ 的办法优控整个平方多项式。平移给出单位相位，与 $d$ 互素的伸缩置换剩余。我们估计所得带权 Fourier 贡献的绝对值。

对零 Fourier 模，置 $m_p(e,f)=|\mathbb{E}G_{p,e}\overline{G_{p,f}}|$。令 $h_p(e,f)=m_p(e,f)$，但 $h_p(1,1)=\max(0,m_p(1,1)-1)$。则
$$m_p(e,f)\le\sum_{j=0}^{\min(e,f)}h_p(e-j,f-j),\qquad\prod_p\sum_{e,f\ge0}\frac{h_p(e,f)}{p^{(e+f)/2}}<\infty.$$
事实上 (56) 处理了 $e+f\le2$，而更高项有界且总次数至少为三。以 $h(u,v)=\prod_ph_p(v_p(u),v_p(v))$，$n,m\asymp B$ 上完全绝对均值的二重和至多为
$$\sum_{u,v}h(u,v)\#\{j:ju,jv\asymp B\}\ll B\sum_{u,v}\frac{h(u,v)}{\sqrt{uv}}\ll B.$$
经高斯 Poisson 求和后这给出 $O(X^6B)$。

对非零 Fourier 模，令 $U$ 为 $nm$ 中总重数为一的素数之积，$V$ 为整除它的其余素数之积。则 $UV^2\le4B^2$，周期为 $UV$，且在 $\mathbf{t}$ 所指定的频率处归一化 Fourier 系数的模至多为 $U^{-5/2}C^{\omega(V)}$。事实上由 $f_p$ 的 Fourier 公式，$U$ 的素数要求 $U\mid F(\mathbf{t})$；$V$ 的每个素数由 Cauchy 不等式与有界二阶矩界定。算术级数中的平移与单位伸缩保持这些事实。对固定的 $V$，其指数对的选法至多 $C^{\omega(V)}$ 种。取 $U\asymp U_0$ 按二进方式，$U_0\ll B^2/V^2$，并置 $T=U_0V/X$。当 $F(\mathbf{t})\ne0$ 时，$U$ 的选择及其在 $n,m$ 之间的分配方式数 $\ll\tau(|F(\mathbf{t})|)^2$。由 (54)，所得和为
$$\ll X^6(\log(2Z))^C\sum_{V\le2B}C^{\omega(V)}\sum_{U_0}U_0^{-5/2}T^6\ll B^7(\log(2Z))^{C'}.$$
高斯衰减处理所有二进伸缩，$T<1$ 时亦然。在 $F(\mathbf{t})=0$、$\mathbf{t}\ne0$ 处，对 $T\ge1$ 用立方六阶矩 $O(T^{7/2+1/4})$，对 $T<1$ 用高斯衰减。$U\asymp U_0$ 的分配方式的无限制计数为 $O(U_0\log(2U_0))$。写 $\alpha=1/4$，所得界为
$$\ll X^6(\log(2Z))^C X^{-7/2-\alpha}B^{4+2\alpha}\sum_{V\le2B}C^{\omega(V)}V^{-1/2-\alpha}\ll X^6B(B/X)^{7/2+\alpha}(\log(2Z))^{C'}.$$
$B$ 与 $X$ 之间的间隙在两个估计中吸收了所有对数，从而证明了该几何均值。

在好约化素数处，精确差 $A_{\mathbf{c}}(p)-f_p(\mathbf{c})$ 为 $p^{-5/2}$：固定的四重体项被平移后的倒数抵消，且 $\#\mathbb{P}^4/p-\#\mathbb{P}^3=1/p$。对每个 $e\ge1$ 写
$$A_{\mathbf{c}}(p^e)=G_{p,e}+\mathbf{1}_{e=1}p^{-5/2}+E_{p,e}(\mathbf{c}).$$
最后一项支撑在 $p\mid D(\mathbf{c})$ 上。其平方在升链上的上确界的剩余均值为 $O(1/p)$，$e=1$ 时由 (55)，$e\ge2$ 时由有界性。对每个 $e$，$\mathbb{E}(\mathbf{1}_{p\mid D}|G_{p,e}|^2)$ 也有同样的界，由 (55) 证明中的三个分层得到。确定性常数可以放到一边：对它们的素数之积 $t$ 展开，并在最终估计中使用 Minkowski 不等式，至多花费 $\sum_tt^{-3}<\infty$。

把余下的多项式按使用 $E_{p,e}$ 的那部分 $d$ 展开。其互补因子 $r$ 与 $d$ 互素。置 $\theta=1-\sigma/4$ 与 $Y=\exp(\frac12(\log(2Z))^\sigma)$。在 $D(\mathbf{c})\ne0$ 上，按 $d$ 的带权 Cauchy 不等式花费
$$\sum_{d\mid|D(\mathbf{c})|^R}d^{-\theta}\ll_\sigma1+\sum_{d'\le Y}(d')^{-\theta}\mathbf{1}_{\operatorname{rad}(d')\mid D(\mathbf{c})}.$$
事实上 $Y$ 以上的尾部至多为 $Y^{-\sigma/4}\prod_{p\mid D}(1-p^{-1+\sigma/2})^{-1}$。由于 $|D|\ll Z^{\deg D}$，在 $p=\log(2Z)$ 处拆分可把该乘积的对数界为 $O_\sigma((\log(2Z))^{\sigma/2})$。平方上互补的 Cauchy 权为 $d^\theta$。

对最后这个和中的每个 $d'$，从 $r$ 中分离出支撑在 $d'$ 的素数上的因子 $k$。其指数至多为 $R$，故对 $k$ 作 Cauchy 至多花费 $(R+1)^{\omega(d')}$。在模 $l=\operatorname{rad}([d,d'])$ 的每个类中，余下的 $G$-多项式具有互素指标与长度 $B\asymp M/(dk)$。其盒尺度为 $X\asymp Z/l$，且对大 $Z$ 有 $l\le2MY<Z$，因此 $X/B\gg Z/(MY)$ 如所需。没有可能指标的剩余可以略去。由 $E_d$、$G_k$ 与所指判别式可除性给出的平方局部优控，在这些类中的联合均值至多为 $C^{\omega(l)}/l$：在 $d$ 的每个素数处用误差界，在 $d'$ 的每个其他素数处用受限 $G$ 界。在所得估计中去掉 $1/k$，便留下总和至多
$$\ll_\sigma Z^6M\sum_{d,d'\ge1}\frac{C^{\omega(d)+\omega(d')}}{d^{1-\theta}(d')^\theta\operatorname{rad}([d,d'])}.$$
该 Euler 乘积收敛：$p$ 处最低的非恒定项为 $O(p^{-2+\theta}+p^{-1-\theta}+p^{-2})$。被略去的固定素数及其幂贡献有界因子。定理随之成立。 □

对 [34, Conjecture 6.4] 的 Mellin 表述，令 $f$ 在闭带 $0\le\Re s\le2$ 上整且速降，并置
$$H_f^2=\sup_{0\le u\le2}\int_{\mathbb{R}}(1+|t|)^2|f(u+it)|^2\,\mathrm{d}t.$$
对 $1<\sigma_0<2$ 与 $1\le N\le Z^{5/6-\varepsilon}$ 我们得到
$$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\frac1{2\pi i}\int_{(\sigma_0)}\Phi_{\mathbf{c},1}(s)f(s)N^s\,\mathrm{d}s\right|^2\ll_\varepsilon Z^6NH_f^2.$$
常数对 $f,N,Z,\sigma_0$ 一致。每个倒数 Euler 多项式次数有界、归一化根有界（如 [34, (1.6), (3.2)–(3.3)]），故绝对 Dirichlet 级数在初始直线上收敛。在那里展开，并把单个核 $W_f(x)=(2\pi i)^{-1}\int_{(\sigma_0)}f(s)x^{-s}\,\mathrm{d}s$ 的围道移到直线 0 与 2。带上的速降去掉水平积分。Cauchy 不等式给出 $|W_f(n/N)|\ll H_f\min(1,(N/n)^2)$。在 $Z\exp(-(\log(2Z))^{1/2})$ 以下按二进方式对定理 13.11 求和，在均值的平方根中得到 $O(Z^3N)$，其中范数因子被压掉。在该尺度以上，$B$ 处的二进块其平方根均值为
$$\ll_\delta\min(Z^{1/2}B^{3+\delta},Z^3B^{1+\delta}).$$
对第一个界，把族盒放大到 $Y=B^{1+\delta/4}$。系数只依赖于射影超平面。在每条高度 $h\le Z$ 的本原整数射线上，两个重数之比为 $\lfloor Z/h\rfloor/\lfloor Y/h\rfloor\ll Z/Y$，故定理 13.11 在平方均值中获得这个因子。另一个界由 $A_{\mathbf{c}}(n)$ 上的一致除数估计得到。在 $B=Z^{5/4}$ 之前用第一个界、其后用第二个界，花费 $O_\delta(N^2Z^{7/4+2\delta})$。取 $\delta$ 相对 $\varepsilon$ 足够小，便证明了所述范围。

在超平面截面 $L$-函数的自守性与 GRH 下，这最后一个“所有检验函数”的结论对 $N\le Z^{1-\varepsilon}$ 成立。为界定尾部，插入固定的光滑二进分解 $\psi(n/B)$。把逆 Mellin 权写在直线 $\Re s=2$ 上，而把二进截断写在第二条积分线 $z$ 上。把后者移到 $\Re(s+z)=1/2+\delta$。[34, Proposition 3.2] 中倒数的标准右半平面界，连同在那里绝对收敛的固定平移因子，给出每个截面 $O_\delta(Z^{O(\delta)}RB^{1/2+\delta}(N/B)^2)$ 的界，再乘以 $H_f$。事实上 $\psi$ 的 Mellin 变换速降，且 $\int|f(2+it)|(1+|t|)^\delta\,\mathrm{d}t$ 由该范数控制。对直到 $Z^{1-\varepsilon/2}$ 的二进块使用无条件估计；超过此点后 $B/N\ge Z^{\varepsilon/2}$ 吸收损失。

#### 13.10 盒尺度以外的素数系数（Prime coefficients beyond the box scale）

在估计 Fourier 协方差之前，可以去掉仿射原点处的大几何迹。一个三线性指数和随后把素数范围扩展穿过盒尺度。

> **定理 13.12（Theorem 13.12）.** 对每个 $\varepsilon>0$，命题 13.8 的结论在整个 $2\le M\le Z^{7/6}(\log(2Z))^{5/6-\varepsilon}$ 上成立。若带号计数
> $$N_F(H)=\#\{\mathbf{t}\in[-H,H]^6\cap\mathbb{Z}^6:F(\mathbf{t})=0\}\ll_\delta H^{3+\delta}\qquad(H\ge1)$$
> 对每个 $\delta>0$ 成立，则该结论在整个 $2\le M\le Z^{3/2-\varepsilon}$ 上成立。后一假设可由 [34, Theorem 1.4] 关于此族的 Hasse–Weil 假设推出。

**证明.** 由于较短的范围已知，可取 $Z\le M$。选取单位盒的非负 Schwartz 优控函数 $W$，使其 Fourier 变换光滑且具有紧支集。例如取一个光滑鼓包的逆 Fourier 变换的模的平方，再作伸缩与缩放以优控该盒。展开前，用 $W(\mathbf{c}/Z)$ 在挖去原点的格点 $\mathbf{c}\ne0$ 上优控整个非负几何平方。如下计数表明对角项为 $O(Z^6M)$。在 $p\nmid D(\mathbf{c})$ 处用有界光滑迹。对每个 $0<|D(\mathbf{c})|\ll(2^jZ)^{\deg D}$，只有 $O(1+j)$ 个素数 $p\asymp M$ 整除 $D(\mathbf{c})$，其非零剩余向量给出 $|f_p|\ll\sqrt p$。满足 $D=0$ 且 $\|\mathbf{c}\|\le B$ 的向量有 $O(B^3(\log(2B))^3)$ 个：把它们的非零坐标按带符号有理平方类分组。在诸根式 $c_i^{3/2}$ 的消失带符号和中，由特征独立性每组大小至少为二。大小为 $j\ge2$ 的组通过对无平方因子部分求和给出 $O(B^{j/2}\log(2B))$ 种选择。于是这些向量的非零剩余花费 $O(Z^3(\log(2Z))^3M^2)$。最后，$\mathbf{c}\equiv0\pmod p$、$\mathbf{c}\ne0$ 的贡献由 Schwartz 衰减为 $O_A(M^6(Z/M)^A)$，对任意 $A>6$。这些估计也说明了：在所需非奇异向量上，可把几何和换成实际的倒数——每个向量的确定性偏差为 $O(\sqrt M)$，而坏素数在非零剩余处的偏差其平方和每向量为 $O(M)$。在原来的盒中，被 $p\ge M\ge Z$ 整除的非零向量要求 $p=M=Z$，此时每个坐标都落在 $\{-p,0,p\}$ 中。这 $O(1)$ 个向量总共花费 $O(M^5)$。在更大的 Schwartz 带权对角中，零剩余的总贡献由前述尾部界覆盖。

置 $T=M^2/Z$ 与 $C=T^3/M^2$。对不同素数 $p,q\asymp M$，对全体 $\mathbf{c}$ 的 Poisson 求和把协方差化为
$$Z^6(pq)^{-5/2}\sum_{\substack{\mathbf{t}\in\mathbb{Z}^6,\ pq\mid F(\mathbf{t})\\\mathbf{t}\not\equiv0\ (p),\ \mathbf{t}\not\equiv0\ (q)}}\widehat{W}(Z\mathbf{t}/(pq)).$$
去掉零剩余上的两个限制，在素数对的未归一化和中至多花费 $O(M^2(1+T/M)^6)$，因为该权具有紧支集。在我们的范围内这是 $O(M^6)$。完整的同余式现为 $F(\mathbf{t})=pqm$。插入一个固定光滑紧支的权 $w(m/C)$，它在 Fourier 支集上所有实 $\mathbf{t}$ 对应的值 $F(\mathbf{t})/(Cpq)$ 处恒等于 1，其中 $\|\mathbf{t}\|\ll T$。把带权计数写成单位圆上的积分。

在劣弧上，该积分把 $\mathbf{t}$ 中的立方和与 $p,q,m$ 上的三线性求和分开。为说明这种分离，写 $v=\log(pq/M^2)$，并在插入一个在 $[0,\log4]$ 上恒等于 1 的紧支截断、再周期延拓之后，把光滑函数 $e^{-5v/2}\widehat{W}(e^{-v}\mathbf{t}/T)$ 关于 $v$ 展开为 Fourier 级数。所得每个 $\mathbf{t}/T$ 中的权都在一个固定紧集上光滑，且所有固定阶导数范数比 Fourier 指标的任意幂衰减得更快。额外的素数权模有界。对某个所得的立方权 $w_1(\mathbf{t}/T)$，写
$$f_1(\alpha)=\sum_{\mathbf{t}}w_1(\mathbf{t}/T)e(\alpha F(\mathbf{t})).$$
多维部分求和与 Hölder 不等式给出 $\int|f_1(\alpha)|\,\mathrm{d}\alpha\ll_\delta T^{\rho+\delta}$，其中无条件地 $\rho=7/2$，而在所述的六阶矩下 $\rho=3$。事实上每个坐标方向的部分和其六阶矩由大小 $O(T)$ 的盒中的带号碰撞计数所界。对无条件估计，可拆开符号并在正区间上对 Hua 的四阶与八阶矩界作插值。常数依赖于 $w_1$ 的固定导数范数。对任意有界素数对权，三线性求和满足
$$|g(\alpha)|\ll_\delta T^\delta(M^2/r+1)(C+r\log(2r))\qquad(|\alpha-a/r|\le r^{-2},\ (a,r)=1).$$
事实上先对 $m$ 求和，用 $O(\min(C,\|\alpha pq\|^{-1}))$ 界定其变换。每个乘积至多有两个有序素数对，对所有正整数求和 $\ll M^2$ 便给出所述有理逼近界。

令 $\Delta=CT^{-\eta}$，其中 $\eta>0$ 相对 $\varepsilon$ 充分小。优弧有 $r\le\Delta$ 与 $|r\alpha-a|\le\Delta/T^3$。对大 $Z$ 它们互不相交，因为当 $M\le Z^{3/2}$ 时 $C\le T^{3/2}$。在其补集上，Dirichlet 逼近给出 $\Delta<r\ll T^3/\Delta$。由于 $C\le M^2$，前述界给出 $|g|\ll_\delta M^2T^{\eta+\delta}$。于是素数对上的未归一化劣弧积分为 $O_\delta(M^2T^{\rho+\eta+2\delta})$。

在优弧上置 $\beta=\alpha-a/r$。若 $r\nmid pq$，则 $\|\alpha pq\|\gg1/r$，因为 $|\beta|pq\ll\Delta/(Cr)$。对 $m$ 的 Poisson 求和对每个 $A$ 给出 $O_A(C(1+C/r)^{-A})$。所有这些项都可忽略，因为 $C/r\ge T^\eta$。唯一可能的非中心共振分母是 $r=p$ 与 $r=q$；确实 $\Delta<pq$。在 $r=p$ 处，$m$ 的和为 $C\widehat{w}(C\beta pq)$，误差可忽略。用每个线性扭完全立方和的界 $2\sqrt p$，模 $p$ 补全 $f_1(a/p+\beta)$，给出
$$|f_1(a/p+\beta)|\ll T^6p^{-3}(1+T^3|\beta|)^B.$$
这里 $B$ 固定：光滑变换在分部积分后衰减，$T\gg p$，且导数损失是关于 $1+T^3|\beta|$ 的多项式。对 $C\widehat{w}(C\beta pq)$ 积分花费 $O(1/(pq))$，且带同一多项式。对 $a,p,q$ 求和，并在 $r=q$ 处同样处理，给出 $O(T^6/M^2)$。

对中心弧，按每个原始数对来处理。$m$ 的和同样是 $C\widehat{w}(C\beta pq)$，误差可忽略。其速降允许 $|\beta|T^3\le T^{\eta/2}$，必要时把指数向下取整后仍有可忽略的尾部。在这个更小区间上对六个 $\mathbf{t}$ 变量作 Poisson，把它们的和换成相应的实积分，误差可忽略，因为其非零频率在支集上非驻定。把 $\beta$ 积分延拓到实轴并应用 Fourier 反演，恰好留下
$$\frac1{pq}\int_{\mathbb{R}^6}\widehat{W}(Z\mathbf{t}/(pq))\,\mathrm{d}\mathbf{t}=(pq)^5Z^{-6}W(0);$$
辅助权 $w(F(\mathbf{t})/(Cpq))$ 在支集上等于 1。乘以 Poisson 前的因子后，这是 $(pq)^{5/2}W(0)$。原协方差中被略去的仿射原点有权 $W(0)f_p(0)f_q(0)$，其中 $f_p(0)=p^{5/2}(1+O(p^{-2}))$。对素数对求和后总偏差只有 $O(M^5)$。

非中心项在 $T^{\rho+\eta+2\delta}\ll M^4$ 且 $T^6\ll M^8$ 时符合目标，因为它们的前置因子为 $O(Z^6M^{-5})$。取 $T=M^2/Z$，通过选取 $\eta,\delta$ 足够小，这些条件无条件地成立到 $Z^{7/6-\varepsilon}$，并在所述六阶矩下成立到 $Z^{3/2-\varepsilon}$。

对对数范围，使用 Vaughan 的六阶矩界 [32, Theorem 1.2]，即 $O_\epsilon(T^{7/2}(\log(2T))^{-5/2+\epsilon})$。它通过部分求和与 Hölder 不等式适用于该光滑六变量权：把符号拆开后，任何带号子区间上和的六次幂，其均值被长度 $O(T)$ 的正区间上的完整碰撞计数界定，至多差一个绝对因子。对端点尺度更小的区间，正碰撞计数的单调性也足够。

选取非负 Schwartz 函数 $w$，使 $\widehat{w}$ 支撑在 $[-K,K]$ 中，且 $w>0$ 在紧 Fourier 支集上所有实 $\mathbf{t}$ 对应的 $y=F(\mathbf{t})/(Cpq)$ 的一个邻域内成立。一个逆 Fourier 鼓包的模平方的伸缩具有这些性质。取 $\chi\in C_c^\infty$，在该范围上等于 1，并支撑在 $w>0$ 之处。把 $\mathbf{t}$-权乘以 $\chi(y)/w(y)$。这保持了同余计数与中心 Fourier 反演，因为两个权在那里乘积为 1。在缩放后的紧支集上，乘子的所有导数一致有界，故关于 $\log(pq/M^2)$ 的分离仍然有效。

取 $\Delta=c_0C$，其中 $0<c_0<\min(1/8,1/(K+4))$。由 $2\Delta^2<T^3$，这些弧互不相交。若 $r\le\Delta$ 且 $r\nmid pq$，则在其优弧上 $C\|\alpha pq\|\ge(1-4c_0)C/r>K$。因此对自由整数作 Poisson 求和给出零。在剩下的弧上 $r\mid pq$，只有其变换的中心峰存活，迫使 $|\beta|T^3=O(1)$。在 $r=1$ 处，对大 $Z$ 该峰位于弧内。Fourier 反演给出同样的主项，而先前在 $r=p,q$ 处的界仍然适用。在劣弧上存在一个既约逼近，满足 $c_0C<r\ll M^2/c_0$ 与 $|\alpha-a/r|\le1/r^2$。在乘积指标每个长度至多 $r/2$ 的块中，这些频率相隔 $1/(2r)$。因此其中 $O(1+r/C)$ 个落在某个整数的 $K/C$ 邻域内。每个在自由变量变换中贡献 $O(C)$，而乘积重数至多为二。这给出
$$|g(\alpha)|\ll(M^2/r+1)(C+r)\ll M^2.$$
劣弧检验现为 $T^{7/2}(\log(2T))^{-5/2+\epsilon}\ll M^4$。由于 $T=M^2/Z$ 且在此范围内 $\log(2T)\asymp\log(2Z)$，它给出定理中的无条件对数界。 □

条件范围中的指数 $3/2$ 是全局绝对六阶矩估计的局限。命题 13.2 在一个固定伸缩中提供 $\gg T^3$ 个位于有理配对平面之外的整数零点。在劣弧界中使用这样的绝对计数要求 $M^2T^3\ll M^6$，即 $M\ll Z^{3/2}$。这个优控的下界并不给出带号协方差本身的下界。

对每个维数为三的有理向量配对空间 $\Lambda\subset\{F=0\}$，$p^{-5/2}\mathbf{1}_{\Lambda\bmod p}$ 的逆变换为 $\sqrt p\,\mathbf{1}_{\Lambda^\perp\bmod p}$。此垂直族中的一个超平面包含相应的平面，故其三次三维簇在两个法二次曲面于代数闭包上相交处奇异。因此可以在这个例外轨迹上减去每个单独的平面变换。若略去其零频率，逆变换变为 $\sqrt p\,\mathbf{1}_{\Lambda^\perp\bmod p}-p^{-5/2}$，常数项另行处理。逐个相减会带重数地计数平面交。并集的指示函数则需要容斥。无论哪种情形，平面之外的整数零点都保留下来。

> **推论 13.13（Corollary 13.13）.** 固定 $0<\eta\le1$ 并置 $Y=Z^\eta$。对两个倒数系数族，定理 13.9 的粗糙模数估计在整个
> $$2\le M\le Z(Y\log(2Y))^{1/6}$$
> 上成立。

**证明.** 定理 13.9 处理 $M\le Z$，包括 $\eta=1$——此时把该定理中的权限制为粗糙指数 $1/2$。对 $\eta\ge2/3$ 与大 $Z$，两个大小至少 $Y$ 的素因子的乘积 $Y^2>2M$。于是只可能有素数出现，定理 13.12 的无条件范围即已足够。

以下假定 $0<\eta<2/3$ 且 $Z\le M$。把每个指标写为 $n=br$，其中 $b$ 平方满、$r$ 无平方因子且 $(b,r)=1$。若 $b>1$，则 $b\ge Y^2$ 且 $M/b\le Z$。提出 $a_{\mathbf{c}}(b)$，由局部因子的次数与根界，它按 $\eta$ 有界。对余下的 $r$（把 $(r,b)=1$ 并入其权中）在原盒中应用定理 13.9。Minkowski 不等式花费该定理中 $b^{-1/2}$ 的有界粗糙平方满和。若 $1/2\le M/b<2$，直接的有界性即可。在无平方因子部分，确定性素数偏差的非平凡乘积 $t$ 同样留下长度 $M/t\le Z$。其带权 Euler 乘积如短定理中那样有界。对坏素数偏差的任一非空乘积 $d$，在 $D(\mathbf{c})\ne0$ 处的 $O_\eta(1)$ 种可能上用 Cauchy。由 (55)，平方局部优控在模 $d$ 的剩余向量上的和为 $O(C^{\omega(d)}d^5)$。在每个类上用 (53)，取伸缩 $d$、其余指标与 $d$ 互素、以及 $X\asymp\max(1,M/d)$。于是总的平方误差为
$$\ll_\eta M^7\sum_{\substack{d>1\ \text{无平方因子}\\P^-(d)\ge Y}}\frac{C^{\omega(d)}}{d^2}\ll_\eta\frac{M^7}{Y\log(2Y)}\ll_\eta Z^6M.$$
事实上该和为 $\prod_{p\ge Y}(1+C/p^2)-1\ll1/(Y\log(2Y))$，由 Chebyshev 素数界与部分求和得到。现在可以用定理 13.12 的权优控带孔盒上无平方因子几何多项式的整个平方并展开。

在每个 $\mathbf{c}$ 处，令 $A_n=b_nf_n(\mathbf{c})$ 定义在剩余支集上。有公共素因子的指标的贡献恰为
$$\sum_{(n,m)>1}A_n\overline{A_m}=-\sum_{d>1}\mu(d)\left|\sum_{d\mid n}A_n\right|^2.$$
对非负权积分，并用其绝对值之和界定所得的带号平方和。无平方因子性给出 $(n/d,d)=1$，故 $|f_d|^2$ 从每个平方中分离出来。它至多为 $C^{\omega(d)}$ 乘以 $p\mid d$ 上 $1+\mathbf{1}_{p\mid D}|f_p|^2$ 之积。该乘积的空子集由 (53) 花费 $O_\eta(Z^6M/d)$，而由 Mertens 定理 $\sum_{d\le2M,\ P^-(d)\ge Y}C^{\omega(d)}/d\ll_\eta1$。对乘积为 $s\mid d$ 的非空子集，由 (55) 的三个分层，局部因子的联合剩余均值为 $O(C^{\omega(s)}/s)$。在模 $s$ 的每个类中以长度 $M/d$ 应用 (53)，取 $X\asymp\max(1,M/s)$。写 $d=sh$ 花费 $O(C_1^{\omega(d)}M^7/(s^2h))$。关于 $h$ 的同一粗糙调和和与前面关于 $s$ 的 Euler 和给出 $O_\eta(M^7/(Y\log(2Y)))$。对 Schwartz 尾部，用原盒的 $O(2^{6j})$ 个平移铺满半径 $2^jZ$ 的每个环带。对算术级数中心的一致性与速降保持同样的界，并保持 $X\le2Z$。

对互素的 $n,m$，用定理 13.12 的证明并把 $pq$ 换成 $nm$。每个粗糙乘积的重数为 $O_\eta(1)$，故劣弧界不变。去掉 $p\mid nm$ 时的限制 $\mathbf{t}\not\equiv0\pmod p$，在 Poisson 前因子之前花费 $O_\epsilon(T^6Y^{-5+\epsilon}+M^2(1+T^{7/2+\epsilon}))$，其中 $T=M^2/Z$。事实上当 $F(\mathbf{t})\ne0$ 时，$nm$ 的所有其他粗糙因子只以 $O_\eta(1)$ 种方式整除该值；而对 $p\ll T$，盒中 $p$ 的非零倍数有 $O((T/p)^6)$ 个。在 $F=0$ 处，含 $p$ 的数对有 $O(M^2/p)$ 个，而相应的倍数由伸缩与六阶矩有 $O_\epsilon(1+(T/p)^{7/2+\epsilon})$ 个。

在任一 $r\mid nm$、$r>1$、$r\le\Delta$ 的无平方因子 $r$ 处可能出现附加共振。由 CRT 与每个完全线性扭立方和的界 $2^{\omega(r)}\sqrt r$，在这些中心补全立方和花费 $O_\eta(T^6r^{-3}(1+r/T)^6)$ 乘以缩放弧坐标中的一个固定多项式。三线性论证中的光滑 $m$-变量（自由整数，与这里的模指标不同）对该多项式积分，花费 $O(1/(nm))$。由于每对有 $O_\eta(1)$ 个可能的除子，且 $r\ge Y$，总的共振贡献为
$$\ll_\eta T^6(Y^{-2}+T^6/M^8).$$
对 $r>T$，这用到 $r^4/T^6\le\Delta^4/T^6\le T^6/M^8$。中心项抵消仿射原点，归一化后的剩余误差为 $O_\eta(M^7Y^{-2})$，这来自粗糙因子上 $1+O(p^{-2})$ 之积。它是 $O_\eta(Z^6M)$。对 $0<\eta<2/3$，在所述上长度处不等式 $T^{7/2+\epsilon}\ll M^4$、$T^6Y^{-2}\ll M^6$ 与 $T^{12}\ll M^{14}$ 都有幂余量，只要固定的 $\epsilon>0$ 足够小。事实上略去 $\epsilon$ 后它们的比值分别为 $M^3/Z^{7/2}$、$(M/Z)^6Y^{-2}$ 与 $M^{10}/Z^{12}$。于是所有未归一化误差都是 $O_\eta(M^6)$，论断成立。 □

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
