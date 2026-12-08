# 示例（全部为真实运行产物）

每个示例 = 指令源（`.txt`）+ 成品（`.ggb`，双击可打开）+ 预览图（见 `../assets/`）+ 复现说明。
生成方式：`tools/export_ggb.mjs` 在无头浏览器中调用官方 GeoGebra 引擎，逐条执行、核验后导出；
带按钮/脚本的示例再用 `tools/ggb_patch.py` 注入脚本并回读校验。

| # | 示例 | 教学主题 | 亮点 | 文件 |
|---|---|---|---|---|
| 1 | 导数定义 | 割线趋近切线 | 滑块 h 双侧逼近 0，动态文本显示割线斜率 | `demo1-derivative-definition.txt` / `.ggb` |
| 2 | 线性变换 | 矩阵作用于单位正方形 | 矩阵元素滑块 + 行列式动态文本 | `demo2-linear-transform.txt` / `.ggb` |
| 3 | 球面截交 | 平面截球面的交线圆（3D） | 3D 视图，导出时自动切换渲染 | `demo3-sphere-cross-section.txt` / `.ggb` |
| 4 | 按钮割线 | 按钮控制取点位置 | `onClick` 脚本注入（ggb_patch） | `demo4-button-secant.*` |
| 5 | 正 n 边形逼近圆 | 序列 + 面积对比 | 播放/停止/重置按钮对，n 动画 | `demo5-polygon-circle.*` |
| 6 | 泰勒近似 | 多项式逐阶逼近函数 | 阶数滑块 + 误差可视化 | `demo6-taylor.*` |
| 7 | 抛硬币频率 | 随机模拟与频率稳定 | "重新抛掷"（UpdateConstruction 重抽）+ 重置 | `demo7-coin-toss.*` |

### 中学（K12）示例（24 个，均真机导出 + 回读通过）

| # | 示例 | 教学主题 | 亮点 / 踩过的坑 | 文件 |
|---|---|---|---|---|
| 8 | 二次函数三参数 | 初中 · y=ax²+bx+c | 顶点/对称轴/Δ 联动；`a=0` 用 `If` 兜底不崩 | `k12-quadratic-abc.txt` / `.ggb` |
| 9 | 圆的切线 | 初中 · 切线 ⊥ 半径 | `Angle` 是有向角，取错一侧显示 270°（已修） | `k12-circle-tangent.txt` / `.ggb` |
| 10 | 位似与相似 | 初中 · 位似比 k | 拖动原三角形，对应边比恒为 \|k\| | `k12-similar-homothety.txt` / `.ggb` |
| 11 | 勾股定理拼图 | 初中 · a²+b²=c² | 用 `Segment` 而非 `Polygon`，避开自动边标签（A17） | `k12-pythagoras.txt` / `.ggb` |
| 12 | 将军饮马 | 初中 · 最短路径 | 对称点用 `Reflect` 派生，拖动后仍对称 | `k12-shortest-path.txt` / `.ggb` |
| 13 | 一次函数与不等式 | 初中 · 图象与解集 | 拖动 t 看 f(t) 的符号，零点随 k、b 变 | `k12-linear-inequality.*` |
| 14 | 反比例与 k | 初中 · k 的几何意义 | 矩形面积恒为 \|k\|，拖动 t 不变 | `k12-inverse-proportion.*` |
| 15 | 垂径定理 | 初中 · 圆 | 半径/弦心距/半弦构成直角三角形，弦线隐藏 | `k12-perpendicular-chord.*` |
| 16 | 圆周角与圆心角 | 初中 · 圆 | 圆周角恒为圆心角一半（`Point(圆弧)` 不可用，改参数化点） | `k12-inscribed-angle.*` |
| 17 | 全等变换 | 初中 · 平移/旋转/轴对称 | 四份全等图形分区摆放，v 与角度可调 | `k12-congruence-transforms.*` |
| 18 | 频率估计概率 | 初中 · 随机 | 拖动 n 重抽，频率稳定在 0.5 | `k12-frequency-probability.*` |
| 19 | 频数分布直方图 | 初中 · 统计 | `CountIf` 三段式 + 加粗线段当柱（避开 Histogram） | `k12-histogram-frequency.*` |
| 20 | 正弦型函数 | 高中 · 三角函数 | A/ω/φ 三滑块，周期实时显示 | `k12-sinusoid.*` |
| 21 | 单位圆定义 | 高中 · 三角函数 | 交点坐标即 (cos t, sin t)，投影线同步 | `k12-unit-circle.*` |
| 22 | 指数与对数 | 高中 · 反函数 | 两图象关于 y=x 对称，a 可调 | `k12-exp-log.*` |
| 23 | 抛物线定义 | 高中 · 圆锥曲线 | \|QF\| 与 \|QH\| 恒相等 | `k12-parabola-focus.*` |
| 24 | 圆锥曲线离心率 | 高中 · 圆锥曲线 | e 连续变化：椭圆→抛物线→双曲线 | `k12-conic-eccentricity.*` |
| 25 | 向量加法 | 高中 · 向量 | 平行四边形法则，和向量为对角线 | `k12-vector-addition.*` |
| 26 | 线性规划 | 高中 · 不等式 | 可行域 + 等值线平移（`Inequality` 不可用） | `k12-linear-programming.*` |
| 27 | 导数几何意义 | 高中 · 导数 | 切线斜率即 f'(a)，切线方程随 a 更新 | `k12-derivative-tangent.*` |
| 28 | 定积分 | 高中 · 积分 | n 增大矩形和逼近精确值 | `k12-definite-integral.*` |
| 29 | 数列极限 | 高中 · 数列 | 点列逼近 y=1，项数可调 | `k12-sequence-limit.*` |
| 30 | 圆锥截面 | 高中 · 立体几何（3D） | 水平面截圆锥，截面圆随高度变小 | `k12-cone-section.*` |
| 31 | 二项分布与正态 | 高中 · 概率 | 显式 pmf 柱 + 正态密度曲线 | `k12-binomial-normal.*` |

> 中学主题的完整清单（初中 12 + 高中 12）与中学专属坑见 `../references/k12-routing.md`。

> 其中 `*.scripts.json` 为按钮脚本注入清单（配合 `ggb_patch.py` 使用）。

## 复现

需要 Node 18+ 与本机 Chrome/Edge（首次联网加载官方引擎）：

```bash
# ① 导出（以示例 1 为例）
node ../tools/export_ggb.mjs --page ../tools/page.html \
  --cmds demo1-derivative-definition.txt --out demo1.ggb --png preview.png

# ② 带按钮的示例（demo4–demo7）：在导出结果上注入脚本
python ../tools/ggb_patch.py --ggb demo4-button-secant.ggb \
  --spec demo4-button-secant.scripts.json --out demo4-button-secant.ggb
```

每个 `.ggb` 交付前均通过：静态双验证（L1+L2）→ 真机逐条核验（对象/数值/样式）→ 回读结构校验。

### 坏图复现包（6 个「刻意做坏」的样例，v1.10.0）

每个文件都对应一条真实求助 + 一条能抓住它的规则；清单与「用户会怎么说 / 修法」见 `../data/broken-samples.json`，用法见 `../references/qa-diagnosis.md` §9。

| 文件 | 现象 | 谁抓得住 |
|---|---|---|
| `broken-degenerate-slider.txt` | 滑块初值 0，线不显示 | L1 `degenerate-hint` |
| `broken-lowercase-point.txt` | 小写名 + 坐标变向量，连线报错 | L1 `lowercase-point` |
| `broken-reserved-name.txt` | 与内置函数同名，引用失败 | L1 `reserved-name` |
| `broken-text-newline.txt` | `Text` 里 `\n` 不换行 | L1 `text-backslash-n` |
| `broken-button-two-args.txt` | `Button` 二参，点了没反应 | L2 `button-script` |
| `broken-engine-unsupported.txt` | `Eigenvalues` 在导出引擎不可用 | L1 `engine-unsupported` |

> 回归断言：`smoke_test.py` 要求每个坏样例**必须**被指定规则抓住——抓不到就是验证器漏了。
