# 五项数组的等和禁配（A247728）

**证明署名：** Chain.Ren · 独立研究 · [完整证明](PROOF.md) · 版本日期：2026-11-26

[固定版本证明](https://github.com/Asakitan/oeis-a247728/blob/proof-v1.0.0/PROOF.md) · [GitHub Release 与公开时间](https://github.com/Asakitan/oeis-a247728/releases/tag/proof-v1.0.0) · [引用信息](CITATION.cff)

证明了 OEIS 所列五项数组的普通生成函数和按奇偶分支的计数式。

[OEIS 原条目](https://oeis.org/A247728) · [完整证明](PROOF.md) · [MIT 许可证](LICENSE)

## 复核

Python 3.9+，仅使用标准库。 在仓库根目录运行：

~~~bash
python -B verify.py
~~~

解析证明按中间三项分类；脚本检查有理函数的整数多项式恒等式，并独立枚举每个奇偶分支所需的点。

本工作给出可复核证明，不主张最早提出公式或全球首证。
