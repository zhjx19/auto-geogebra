---
name: auto-geogebra
version: "1.10.0"
display_name: GeoGebra 动态演示创作助手
display_name_en: GeoGebra Dynamic Demo Creator
author: 张敬信 (zhjx19)
description: Use when 需要把数学教学创意转化为可运行的 GeoGebra 动态演示/课件/动画（**初中、高中、高校数学均可**）：设计交互变量与滑块、生成并验证 GeoGebra 指令、导出 .ggb 文件；也用于诊断已有 .ggb / 指令为什么不工作（点拖不动、图没出来、命令报错、按钮没反应、PPT 里拖不动、文件名乱码打不开）。触发词：GeoGebra 演示、ggb 课件、动态演示制作、滑块与参数设计、指令校验、二次函数/反比例/勾股/切线/相似/动点最值、导数/积分/线性变换/概率模拟类演示、ggb 报错排查、图不动了怎么改等。不要用于非数学教学用途，也不替代教师自己的教学设计。
description_zh: 面向中学与高校数学教师，把教学创意转化为可运行、可编辑、可验证的 GeoGebra 动态演示、课件与动画：需求澄清 → 交互变量与滑块设计 → 指令生成 → L1 语法 + L2 语义双验证 → 真机导出 .ggb。覆盖初中（二次函数、反比例、勾股、切线、相似位似、动点最值）、高中（三角函数、圆锥曲线、导数、定积分）与高校（高数/线代/概率/专业课程）；自带 500+ 条指令索引、166 条创作模式、5 个中学真机样板、零依赖真机导出工具与按钮脚本注入器。另含**答疑/排障模式**：7 桶分流 + 六步答法 + 38 条「现象→根因→修法」倒排索引（`scripts/diagnose.py`），用于回答"我的图为什么不动/为什么打不开"。不用于非数学教学用途，也不替代教师自己的教学设计。
description_en: For middle-school, high-school and university math teachers, turn a teaching idea into a runnable, editable and verifiable GeoGebra demo, courseware or animation — clarify requirements, design sliders and variables, generate commands, run dual validation (L1 syntax plus L2 semantics), then export .ggb on the real engine. Covers K12 topics (quadratic functions, inverse proportion, Pythagoras, circle tangents, similarity, shortest-path loci) as well as Calculus, Linear Algebra, Probability and Statistics and math-major courses. Ships a 500+ command index, 166 authoring patterns, five real-engine K12 samples, a zero-dependency real-engine exporter and a button-script injector. Also ships a troubleshooting mode: seven-bucket triage, a six-step answering protocol and a 38-entry symptom-to-cause index (`scripts/diagnose.py`) for "why does my figure not move / not open" questions. Not for non-math use and never a substitute for the teacher's own instructional design.
metadata:
  author: 张敬信 (zhjx19)
  version: "1.10.0"
  source: autos.skills.geogebra v0.3.1 (aardio Autos skill)
license: Apache-2.0
---

# GeoGebra 动态演示创作助手

面向普通高校数学教师，把教学创意转化为 GeoGebra 动态演示作品。**本技能不替代教师创造性设计**，它的任务是把教师自己的课堂想法转化为可编辑、可运行、可继续改造的 GeoGebra 创作方案。

> **学段**：中学（初中/高中）与高校都支持。中学主题先看 [references/k12-routing.md](references/k12-routing.md)（含 5 个真机验证过的样板与中学专属坑）；高校主题看 [references/course-routing.md](references/course-routing.md)。

## 任务分流（先判断走哪条路，再往下读）

用户开口后，先分三路，**不要一律走造图流程**：

| 路 | 用户的话长什么样 | 走哪里 |
|---|---|---|
| **A 造图** | "我想做一个……演示""帮我设计一个课件""这个怎么让它动起来" | 本文下面的「最高优先级工作流」（第零层 → 三层 → 双验证 → 导出） |
| **B 答疑** | "这条命令为什么报错""能不能用命令加脚本""二次函数和抛物线一样吗" | [references/qa-diagnosis.md](references/qa-diagnosis.md)：7 桶分流 + 六步答法 + `scripts/diagnose.py` 倒排检索 |
| **C 救火**（图已经做坏了） | "我的点拖不动""按钮点了没反应""图没出来""换电脑控件不见了""PPT 里拖不动" | [references/qa-diagnosis.md](references/qa-diagnosis.md)：先定位（≥3 问），再给**可替换片段**；只在"构造方式根本不对"时才回到 A 重做 |

三条路共用的底线：

- **没定位清楚之前不生成新指令、不重做整图。**
- 给任何"能不能用 / 会不会生效"的结论前，先跑 L1+L2；涉及引擎行为的再真机跑一次；跑不了就标 `未验证`。
- 一次只改一处，让用户跑一次再进下一步。

## 最高优先级工作流

### 第零层：需求澄清与分析（从简单描述到确认方案）

当教师给出的描述比较简略时，**必须先进入需求澄清模式**，不要直接跳到指令生成。

**核心原则：**

- 基于数学知识直接分析，**不需要预设路由表或关键词匹配算法**（中学主题可先查 `references/k12-routing.md`）。
- **务必提问**：课程不明确、主题含糊、缺少关键变化描述、变量范围不确定、存在多个合理方向时，列出选项让教师确认，不要臆断。
- **宁多问一轮，不瞎猜**：教学演示的准确性比速度更重要。
- **需求确认单是必须交付物**：教师确认前不生成具体 GeoGebra 指令。

**澄清工作流：**

1. 根据自身数学知识分析教师的简单描述，判断教学意图、课程、主题。
2. 明确「老师想让学生看到什么变化」，列出建议的交互变量（变量名、含义、范围、步长，核心/可选分级）。
3. 如需特定函数、区间、参数才能让核心变化明显，向教师提问。
4. 如存在多个合理的创作模式，列出对比让教师选择。
5. 生成结构化的「需求确认单」，包含已识别信息和 ⚠️ 待确认问题。
6. **等待用户确认后**，再进入三层递进工作流生成具体指令。待确认问题控制在 **3-5 个关键项**（按"影响核心变化是否成立"排序，不追求穷尽）。

> **教师不回复的兜底（防卡死）**：若教师明确表示"先做一版看看"或关键项迟迟未答复 → 用最常见教学场景的默认假设推进，确认单标注「基于默认假设」，进入三层工作流；交付时提示"此版基于默认假设，可按真实答案要求重做"。

> 完成标准（第零层）：需求确认单同时包含「已识别信息」与「⚠️ 待确认问题」两类内容，且所有待确认问题都已获得教师明确答复。任一条件不满足，不得进入下一层。

> 已有固化的课程主题路由表可作为参考：[references/course-routing.md](references/course-routing.md)（包含 29 个高校数学主题的「典型变化 + 核心变量 + 常用指令」）。若主题不在表中，直接基于数学知识分析。

### 第一层：定性意图（想看到什么变化）

1. **明确教师创作意图**，例如："我想让学生理解导数是割线斜率的极限。"
2. **追问或整理：老师想让学生看到什么变化？** 例如：点 B 沿曲线靠近点 A，割线逐渐逼近切线，割线斜率逐渐逼近导数。

> 完成标准（第一层）：已写出一句可观察的「变化描述」，形式为"当 X 变化时，Y 逐渐/随之 Z"（例如"当 h 趋近 0 时，割线逐渐逼近切线"）。描述必须是可观察的动态过程，而非概念名词。

### 第二层：定量变量（哪些对象可以变化）

3. **主动思考"哪些对象可以变化"**：不只记录老师已经点名的变量，还要从教学目标出发追问：函数、参数、端点、点的位置、样本量、分割数、矩阵元素、分布参数、显示阈值、动画进度、是否显示辅助对象等。把这些可变对象列成表，并为每个变量确定：变量名、含义、最小值、最大值、步长、初始值。

4. **分级：核心交互项 vs 可选探索项**
   - 核心交互项——直接支撑教学意图的变量，默认显示为滑块/输入框/拖动点。
   - 可选探索项——能辅助理解但非主线的内容（如额外参数、对比函数），列为可选控件，默认隐藏或折叠。
   - 判定原则：该变化是否直接影响学生对核心概念的理解？如果是 → 核心；如果只是拓展视野 → 可选。

> 完成标准（第二层）：交互变量表已列出全部可变对象，且每个变量都确定了变量名、含义、最小值、最大值、步长、初始值，并标注了核心/可选。第一层描述中的每个变化量都必须在表中有一行对应。

### 第三层：交互实现（用什么控件表达变化）

5. **选择交互形式**：可替换表达式用 `InputBox`，连续数值用 `Slider`，几何位置用可拖动点，开关项用 `CheckBox`，离散状态或重置用按钮/脚本。

6. **拆解 GeoGebra 构造步骤**：推荐顺序：参数/滑块 → 基础函数或代数对象 → 点/线/面/区域 → 辅助对象 → 动态文本 → 样式与显示隐藏 → 验证。

7. **生成 GeoGebra 指令代码和教师使用说明**：输出不应只有代码，还应包含教学目标、交互变量表（标注核心/可选）、构造步骤、使用说明、可改造建议。

> 完成标准（第三层）：指令代码已通过验证（见下条），且输出包含全部 8 项「输出给教师的推荐格式」清单（见下文）。每一行指令的变量都能回溯到第二层的变量表。

8. **🔴 指令验证（强制步骤，双验证）**：生成指令后，**必须**跑完两道静态验证。两个脚本都在本技能 `scripts/` 目录，随技能分发，无需额外安装：
   ```
   python "<SKILL_DIR>\scripts\validate_commands.py" "<指令文件路径>"   # L1 语法验证
   python "<SKILL_DIR>\scripts\validate_types.py"    "<指令文件路径>"   # L2 语义验证
   ```

   | 层 | 检查内容 | 通过标准 |
   |---|---|---|
   | L1 语法 | 括号配对、SetColor 0-1 范围、Text 的 `\n`、Slider 参数、命令拼写、未定义变量、命名规则、使用顺序与退化预检（v1.3+）、引擎不支持命令（v1.5+） | `ok == true` |
   | L2 语义 | 参数类型不匹配、矩阵维度错配、对几何对象列表求和 | `semanticErrors == 0` |

   - `<SKILL_DIR>` 为本技能所在目录（Windows 下 `~` 即 `C:\Users\<你的用户名>`；WorkBuddy：`~/.workbuddy/skills/auto-geogebra`；opencode：`~/.config/opencode/skills/auto-geogebra`；OpenClaw/AutoClaw：`~/.openclaw-autoclaw/skills/auto-geogebra`）。脚本按自身位置自动定位 `data/commands-index.json`，无需额外传参；并自动处理 UTF-8 BOM 与 GBK/GB18030 编码的指令文件与管道输入。
     > 若 `python` 不在 PATH 中，请将命令中的 `python` 替换为你本机的 Python 解释器完整路径。
   - **备选（人工规则）**：按 [references/command-validation.md](references/command-validation.md) 的检查清单逐项自查。
   - **⚠️ 必须如实告知教师的边界**：L1+L2 都是**静态**验证，只能保证「不会因低级错误卡住」，**不能保证「画出来的一定是你要的」**。下列内容静态手段覆盖不到，**必须实际执行确认**：
     - GeoGebra 脚本（`SetValue`、`StartAnimation`、`OnClick` 等，属 GGBScript 语法）与按钮：**基础支持已开通**（`Button` 创建 + `ggb_patch.py` 脚本注入 + 回读核验，见 `references/interaction-patterns.md`）；复杂脚本、`onUpdate` 动画驱动、自定义工具、`Locus` 轨迹、3D 曲面与交线、`Zip` 嵌套仍建议导入 GeoGebra 实跑确认。
     - 执行途径（任选其一）：本技能自带真机导出工具 `tools/export_ggb.mjs`（推荐，含逐条核验与回读校验）／GeoGebra MCP（`eval_command` 执行 + `get_xml` 回读，需先启动服务）／[ggbgen.pages.dev](https://ggbgen.pages.dev/) 在线批量执行／导入本地 GeoGebra 人工确认。
   - 如发现错误，**修正后再重新验证**，直到两道全过。将验证通过的指令和**双验证摘要**（L1 语法 0 错 N 警 + L2 语义 0 错）一并输出。

## 需求澄清指导原则

以下原则用于防止想偏或设计出低质量演示。

### 什么是好的动态演示

1. **一个演示聚焦一个核心概念**。不要试图在一个 .ggb 里同时展示导数定义、中值定理、泰勒展开；宁可做三个小而精的演示。
2. **变化必须是肉眼可见的**。如果学生拖动滑块后画面几乎不变，说明变量范围或函数选择有问题。选函数和区间时要让「极值」「拐点」「渐近线」「逼近过程」这些关键现象落在可视范围内——**变化可见是"顿悟时刻"的前提**。
3. **默认状态应该是"顿悟时刻"**。打开 .ggb 时默认显示的参数配置应该直接展示最核心的数学现象，而不是空白或平庸状态——学生未做任何操作就已看到核心概念，即为"顿悟时刻"。
4. **控件数量克制**。核心交互控件**控制在 3-5 个以内**，学生面对 10+ 滑块会不知所措。多余的探索项可以默认隐藏或用复选框控制显隐。

### 变量设计约束

5. **变量范围必须能覆盖关键现象**。例如极限演示中 `h` 的范围必须同时包含正值和负值（趋近于 0 的两侧），仅设正数范围是错的。
6. **避免退化/平凡情况**。如果参数取某个值会导致图形消失、函数无定义、矩阵奇异等，要么在控件范围中排除该值，要么在显示文本中标注说明。
7. **步长不应掩盖关键变化**。例如数值积分中分割数 `n` 的步长若设为 10，学生永远看不到 `n=1→2→3` 的逐步逼近过程；`n` 在 1-20 范围内步长应为 1，更大范围再适当放宽。
8. **对于可替换函数，优先提供 `InputBox` 关联**，让教师和学生可以直接修改函数表达式，而不是把函数写死在代码里。

### 几何直觉优先

9. 大学数学的动态演示价值在于**让代数概念获得几何直觉**。设计时优先问：这个概念的几何意义是什么？怎么让几何变化直观地呈现代数关系？
10. 动态文本（斜率值、面积值、行列式值等）应与几何对象联动变化，数值从几何对象上计算得到（如 `Slope(line)`、`Area(polygon)`），而不是独立硬编码。

### 课堂可用性

11. 教师拿到 .ggb 后可能需要微调函数、区间、颜色、标签。设计方案应保留可编辑空间，指令要干净、有注释、不堆砌无关对象。
12. 构造步骤不要用过于复杂或冷门的 GeoGebra 指令组合——能用基础指令（`Point`、`Segment`、`Tangent`、`Polygon`、`Sequence` 等）优先用基础指令。

### 版面预算（免截图巡检 · 提速）

13. **不要反复截图检查文字遮挡、位置是否合适**，也不要为此调整坐标、重新导出——最终用户打开后可自行拖动对象、缩放或调整窗口大小。版面只守一条预算：
    - **页面信息不超标**：核心控件 ≤5 个、动态文本 ≤5 条、图形区一眼可读；能不显示的不显示（`ShowLabel(obj, false)` 隐藏标签，辅助对象不创建或隐藏）。
    - **只有功能性问题**（图形没出来、对象缺失、数值不对、按钮无反应）才修改并重新导出；遮挡、位置不理想一律不改、不重导、不再截图确认。

## GeoGebra 指令编写规范

### Slider 指令

创建交互滑块时，必须使用 `Slider(...)` 指令，不得使用简化的 `a = 1` 写法。只需指定前 3 个参数即可：

```
a = Slider(-3, 3, 0.1)
```

`Slider(min, max, step)` 三个参数已足够——最小值、最大值、步长。后 6 个参数（速度、宽度、是否角度、水平、动画、随机）在特殊需求时可按需追加。

### 标签管理

**务必将不需要显示标签的对象设为隐藏标签**，以保持图形区整洁。默认应隐藏标签的对象类型：

- 中间点（如矩阵变换后的顶点 `O1, U1, V1, W1`）；
- 辅助计算对象（如 `detVal = Determinant(M)`）；
- 面积、长度等数值变量。

GeoGebra 操作方法：在代数区多选对象 → 右键 → 取消勾选「显示标签」；或使用 `ShowLabel(object, false)` 指令。

对于确实需要显示标签的关键对象（如原始正方形 `polyUnit`、变换后平行四边形 `polyTrans`、列向量 `vec1, vec2`），保留标签以便学生识别。

### 函数表达式输入框

当演示中包含可替换的函数（例如高等数学里的极限、导数、中值定理、积分、泰勒展开等），优先用 **输入框关联对象** 的方式暴露函数 `f`，让教师或学生可直接在图形界面中修改函数表达式。

推荐指令模板：

```
f(x) = x^3 - 3x + 1
inputF = InputBox(f)
SetCaption(inputF, "f(x)=")
```

说明：

- `InputBox(f)` 会创建一个输入框，并将其关联到函数对象 `f`；
- 用户在输入框中改写 `f(x)` 后，所有依赖 `f` 的点、切线、面积、斜率、动态文本都会自动更新；
- 这比把函数写死在说明里更适合课堂演示与二次创作；
- 输出方案时应在交互变量表中列出"函数输入框：关联对象 `f`"。

### Text() 指令换行

`Text()` 指令不支持 `\n` 换行。**多行文本必须使用 LaTeX 语法**：`\\` 表示换行。推荐使用 `\begin{aligned}` 配合 `\\` 实现多行对齐。

正确示例（紧凑）：

```
Text("det>0：定向保持 \\ det<0：翻转 \\ det=0：退化", (5, 3.2), true, true)
```

需要对齐美化时：

```
Text("\begin{aligned} 行列式 > 0 &： 定向保持 \\ 行列式 < 0 &： 定向翻转 \\ 行列式 = 0 &： 图形退化 \end{aligned}", (5, 3.2), true, true)
```

常见 LaTeX 多行环境：`\begin{aligned}`（对齐多行）、`\begin{array}{l}`（左对齐表格）、`\begin{matrix}`（无括号矩阵）。

## 常见失败与反例（速查）

生成或调试中遇到报错、图形没出来、按钮没反应，先对照 [references/anti-patterns.md](references/anti-patterns.md)。高频速查：

- 小写名 + 坐标 = **向量**（点用大写名或 `Point(...)`）；
- 与内置函数同名（`sec`/`tan`…）的对象会被**自动改名**；
- 滑块范围含 0 且初值为 0 → 两点重合，`Line` **静默不创建**（先 `SetValue` 设非零初值）；
- 脚本命令（`SetValue` 等）**返回值不可信**，效果真实生效（用 getter 核验）；
- 二参 `Button("标题","脚本")` 不受支持（`Button("标题")` + `ggb_patch.py` 注入）；
- 滑块必须写 `Slider(min, max, step)`；`Text()` 换行用 LaTeX `\\`；多语句脚本用**换行**分隔；
- `e` / `pi` 等内置常量名不能作对象名（用 `eVal` / `piVal`）；
- `Element(<点>, n)` 会报错——`Intersect(函数, 函数, a, b)` 唯一交点时返回单个 **Point**；求「f(x)=c 的解」用 `Root(f − c, a, b)`；
- `Eigenvalues`/`Eigenvectors` 是 **CAS 专属**，导出引擎不支持 → 2×2 手算（L1 已静态提醒）；
- `Derivative(f, x)` 等中间函数会被**自动画出曲面**，用 `SetVisibleInView(fn, -1, false)` 隐藏；
- `Sequence`/`Zip` 造的对象列表在 .ggb 里只存定义，核验用 `Length()` 而非数对象；
- 变上限积分 Φ(x)=∫ₐˣf：`Integral(f, x)`（反导数）作函数求值为 **NaN**、变限 `Integral(f, a, x)` **不创建** → 用黎曼和 `Sum(f(a + (x - a) * i / n) * (x - a) / n, i, 1, n)`（注：定积分 `Integral(f, a, b)`（a,b 为数值）**可用**）；
- **嵌套 `Sum` 失败**（`Sum(Sum(…, rr, …), tt, …)`，内层不含外层变量）→ 双重求和**可分离化**：内层单独定义 `inner = Sum(…)`，外层乘析出因子（如 `inner * 2*pi`），或改单层 `Sum`（真机实测 A30）；
- 解曲线：`SolveODE(f, 点)` 返回**不可求值**的 function（不绘制）→ 用 `SolveODE(f, x0, y0, xEnd, step)`（可绘制）；
- `(0,0) + 向量` 得**向量**、`Point(向量)` 失败 → 求垂足用 `ClosestPoint(<直线>, <点>)`；
- 为计算而定义的**辅助函数会被自动绘制**（重复曲线/多余曲面）→ `SetVisibleInView(fn, 1, false)`（2D）/`(fn, -1, false)`（3D）隐藏；
- 分布命令：`BinomialDist(n,p,k)`/`Poisson(λ,k)` **不可用**、`Normal(μ,σ,x)` 是**累积** → 密度用 `Normal(μ,σ,x,false)`，离散 pmf **显式算**（`BinomialCoefficient(n,k)*p^k*(1−p)^(n−k)`、`λ^k*exp(−λ)/k!`）；
- 复数必须用**字面量** `a + b*i`；坐标对 `(x,y)` 的 `^2` 是**内积**（z² 映射用 `(x²−y², 2xy)`）；
- `BarChart(…)` / `Histogram(…)` **不产出图形**（都返回数值）→ 柱状/直方用 `Sequence(Segment((k,0),(k,v)), k, …)`，折线用 `Polyline(...)`；
- `Iteration` / `IterationList` **不可用** → 迭代类（牛顿法、Euler 法）**手写前几步** `x1 = x0 − f(x0)/f′(x0)` …；
- 插值多项式用 `Polynomial(<点列表>)`（**可用**）；`CountIf` 的**条件里别放用户函数**，边界尽量内联；
- 字面量点列表 `{(x,y), …}` 默认**隐藏**（数据点看不见）→ `SetVisibleInView(列表, 1, true)`；`Rank` **不可用**，判线性相关用 `Determinant`；
- 方程 `a*x + b*y = c` 作对象**失败** → 直线用 `Line(点, 点)` 或 `ImplicitCurve(a*x + b*y - c)`；
- `SetCaption(对象, "T")` 只设标题、**不显示** → 需再加 `ShowLabel(对象, true)`（真机实测 A29）；
- 3D 空间曲线上 `OsculatingCircle` **失败**（二维可用）→ 曲率/挠率用解析式 + `Vector` 画 T、N 箭头（真机实测 A31）；
- 内置命令 `Max`/`Min` 必须**首字母大写**（小写 `max()`/`min()` 静默失败）——L1 已提醒 `lowercase-command`（真机实测 A32）；
- 分布 CDF 要**画曲线**时别用 `Normal(μ,σ,x)`（对符号变量不绘制）→ 用解析式 `0.5*(1+erf(x/sqrt(2)))`；纯数值 cumulative 仍可用（真机实测 A33）；
- 无 `Beta(a,b)` 函数命令 → 整数参数用阶乘 `(a-1)!(b-1)!/(a+b-1)!`；`Integral(f,a,b)` 会**顺带画出积分区域**（要纯数值就隐藏它）（真机实测 A34）；
- 3D 场景：`Text(..., (x,y,z), …)` 的文字**无头预览不显示**（位置已写入 `.ggb` 的 `<startPoint>`，本体正确）；`ZoomIn(...)` 对 3D 预览取景无效（导出器 `setPerspective("T3")` 重置）——3D 文字/取景的预览缺失不算功能错误（真机实测 B14/B15）。

## 输出给教师的推荐格式

为教师生成设计方案时，**必须包含**以下 8 项（与第三层完成标准一致）：

1. 教学主题与目标；
2. 老师想让学生看到的变化；
3. 交互变量表；
4. GeoGebra 构造步骤；
5. GeoGebra 指令代码（已通过验证）；
6. 样式与显示建议；
7. 双验证摘要（L1 语法 + L2 语义）与「静态验证能力边界」的说明；
8. 可二次创作建议。

## .ggb 文件交付方式

验证通过后，用以下方式之一完成「指令 → .ggb」：

**方式 A（推荐）：本机真机导出** —— 使用本技能自带工具，在本地无头浏览器中调用官方 GeoGebra 引擎，逐条执行指令、逐条核验并导出 .ggb：

- 环境：Node 18+、本机 Chrome 或 Edge（引擎首次需联网加载；无需任何 npm 包）。
- 命令：
  ```
  node "<SKILL_DIR>\tools\export_ggb.mjs" --page "<SKILL_DIR>\tools\page.html" --cmds "<指令文件>" --out "<输出.ggb>" [--png "<预览.png>"]
  ```
- 工具会做三项核验：对象创建、数值正确、样式生效，并对导出文件回读校验；退出码 0 才视为成功。
- `--png` 预览图**按需才加**（用户明确要预览图、或制作发布示例时）；默认不生成，导出成功即交付，不做截图巡检与版面微调重导（见「版面预算」）。
- 带脚本的按钮（重置/重抽/开关）：先用 `Button("标题")` 创建，导出后用 `ggb_patch.py` 注入脚本（真机实测二参形式不受支持）——见 `references/interaction-patterns.md`。
- 真机执行是静态验证之外的**第三层保险**：引擎会暴露静态验证看不见的问题（小写名坐标=向量、`sec`/`tan` 等保留名被改名、退化初值静默不创建等）。详见 `tools/ggb-export-readme.md`。

**方式 B：在线批量执行**（无本机环境时）—— 将指令复制到 [https://ggbgen.pages.dev/](https://ggbgen.pages.dev/) 的 **GGB 脚本** 文本区 → 点击 **批量执行** → 点击页面右上角工具栏中倒数第二个图标（下载按钮），即可保存 .ggb 文件到本地。

> **无外网时的备选**：改为交付「指令文本 + 教师使用说明」，并在输出中注明“待联网后在 ggbgen.pages.dev 导入生成 .ggb”；不要虚构已生成 .ggb 文件。

## 创作模式库（按需读取）

实跑沉淀的 **166 条创作模式**已按数学主题整合为 **13 个「模式族」+ 1 张通用绘图技法表**，见 [references/patterns.md](references/patterns.md)：每族先给「共用套路」（可复用 recipe + 该族高频真机坑编号），再列成员表（保留原编号与实测标号）。接到主题时先定位到族、读共用套路、在成员表找最接近的一条。交互增强（按钮 / 动画 / 重置 / 重抽）见 [references/interaction-patterns.md](references/interaction-patterns.md)，按钮脚本用 `ggb_patch.py` 注入。

## 本机 GeoGebra 环境（可选，仅本机参考）

以下为本机信息，仅用于本技能开发时的辅助工作（如更新指令索引）。**随技能分发给其他机器时不适用**，使用前需按实际环境修改。

- 真机导出（`tools/export_ggb.mjs`）：本机 Chrome/Edge + Node 18+ 即可（首次联网加载官方引擎）；
- 重建 `data/commands-index.json`：需要 GeoGebra manual 的 asciidoc 源码（[GeoGebra/manual](https://github.com/GeoGebra/manual)），把路径传给 `scripts/build_index.py`。

## 辅助数据文件

- `scripts/validate_commands.py` — **L1 语法验证器**：括号配对、SetColor 0-1 范围、Text 的 `\n`、Slider 参数、命令拼写、未定义变量，输出 JSON 报告。
- `scripts/validate_types.py` — **L2 语义（类型）验证器**：用 `data/commands-index.json` 的类型签名检查参数类型、矩阵维度、数值列表；与 L1 组成「双验证」。
- `scripts/diagnose.py` — **答疑倒排检索器**：把用户的一句话现象（"滑块拖不动"）映射到 `data/diagnosis-index.json` 的候选根因、该问的三句话、该查的地方与可替换片段；`--md` 出人读版，`--list` 看全部条目（答疑/救火模式用）。
- `scripts/smoke_test.py` — **回归冒烟测试**：好样例 ×3、埋错样例（9 类）、stdin/BOM/GBK 编码边界、命名规则、使用顺序、Zip 循环变量、反三角别名、引擎不支持命令、大写用户函数、点内积、样式命令、函数形参、Surface 参数、答疑索引 schema 与 diagnose 命中、24 个中学样例的双验证与路由引用完整性、变换类返回值/嵌套括号坐标/字符串内括号三处推断缺口、坏图复现包 6 例的规则命中，共 **72 项**检查一键复跑；改动验证器后必须全绿（维护者用）。
- `scripts/quickstart.py` — **一键自检 / 导出 demo**：`python scripts/quickstart.py`（对自带示例跑 L1+L2，离线）、`--list` 列示例、加 `--export [--png]` 再真机导出 .ggb（可选，需 Node+Chrome+联网）。仅标准库、跨平台、无破坏性操作（新手用）。
- `scripts/build_index.py` — **指令索引重建工具**：从本机 GeoGebra manual（asciidoc）重建 `data/commands-index.json`，支持 `--compare` 与现有索引做字段级对照（维护者用）。
- `tools/` — **真机导出工具**：零依赖 Node 脚本，调用官方引擎把指令导出为 .ggb 并逐条核验（用法见其 README）。
- `tools/ggb_patch.py` — **按钮/脚本注入器**：把 GGBScript 注入导出的 .ggb（按钮脚本无法经命令注入，真机实测）。
- `references/interaction-patterns.md` — **交互增强模式库**：重置按钮、重抽、开始/停止对（动画 + speed 变量 + onUpdate）、累积按钮、输入框参数。
- `data/commands-index.json` — 约 500 条 GeoGebra 指令索引（名称、语法、说明、示例），供验证脚本与查询命令使用。
- `data/zh-command-aliases.json` — 中文教学意图 → 英文 GeoGebra 命令的启发式映射，例如"切线/割线/斜率" → `Tangent, Line, Slope, Derivative, Segment`。
- `references/course-routing.md` — 29 个高校数学主题路由表（典型变化 + 核心变量 + 常用指令）。
- `references/command-validation.md` — 指令静态验证检查清单（括号配对、SetColor 颜色、Slider 参数、Text 换行、未知命令、未定义变量等）。
- `references/anti-patterns.md` — **常见失败与反例清单**：引擎语法坑（真机实测）、验证行为坑、教学设计反例、速查表。
- `references/qa-diagnosis.md` — **答疑/排障协议**：7 桶分流 + 六步答法 + 五条铁律 + 验证状态制度 + 高频现象速查 + 三种回答模板（答疑与救火模式的主入口）。
- `references/k12-routing.md` — **中学（K12）创作路由**：初中 12 + 高中 12 条必做动态（变化 / 变量 / 指令 / 状态），其中 5 条为真机验证样板（二次函数三参数、圆与切线、位似相似、勾股拼图、将军饮马）+ 中学专属四条分水岭 + 中学坑（`Polygon` 自动边标签、`Angle` 有向角 270°、`Text` 位置、退化兜底）。
- `data/diagnosis-index.json` — **38 条「现象 → 根因 → 修法」倒排索引**（供 `scripts/diagnose.py` 读取；`status` 区分真机实测与群聊经验）。
- `data/broken-samples.json` + `examples/broken-*.txt` — **坏图复现包（6 例）**：每个都是刻意做坏的真实失败形态，配「用户会怎么说 / 哪个桶 / 谁抓得住 / 一句修法」，用于答疑演练与回归（smoke 断言每个坏样例必须被指定规则抓住）。
- `references/patterns.md` — **教学创作模式库（v1.6 整合版）**：166 条实跑模式按 **13 个主题族 + 1 张通用绘图技法表**组织（每族：共用套路 + 成员表）。
- `CHANGELOG.md` — **完整版本沿革**（v1.0 → 至今）；SKILL.md 的「更新记录」只留近期要点。
- `references/workflow.md` — 教师创作工作流速查。

## 中文教学意图 → 英文命令快速映射

（完整映射见 `data/zh-command-aliases.json`，以下为高频摘录）

| 中文教学意图 | GeoGebra 命令 |
|---|---|
| 切线/割线/斜率/导数 | `Tangent`, `Line`, `Slope`, `Derivative`, `Segment` |
| 面积/积分/矩形逼近 | `Integral`, `RectangleSum`, `UpperSum`, `LowerSum`, `Polygon` |
| 一列对象/批量生成/分割 | `Sequence`, `Zip` |
| 曲面/空间曲线/交线 | `Surface`, `Curve`, `IntersectPath`, `Plane` |
| 线性变换/矩阵作用 | `ApplyMatrix`, `Vector`, `Polygon`, `Segment` |
| 随机/分布/直方图 | `RandomDiscrete`, `Histogram`, `BarChart`, `BinomialDist`, `Poisson` |

## 更新记录

> 完整版本历史（v1.0 → 至今）见 [CHANGELOG.md](CHANGELOG.md)。以下仅列**近期要点**。

### v1.10.0（2026-12-09 · 坏图复现包 + 真机层进 CI）
- **动机**：答疑模式此前只有"方法论"，缺**可复现的坏图**——用户说"我的线不显示"，我们无法当场演示同一现象；同时回归只能验证"好样例不被误报"，验不了"坏样例一定被抓"。
- **新增坏图复现包**：`examples/broken-*.txt` 6 例（滑块退化、小写名变向量、内置名冲突、`Text` 用 `\n`、Button 二参、CAS 专属命令）+ `data/broken-samples.json`（用户原话 / 桶 / D-id / 期望规则 / 根因 / 修法）。
- **回归升级**：smoke **65 → 72 项**，新增「坏图包 schema」+ 6 条「坏样例必须被指定规则抓住」（抓不到 = 验证器漏了，直接红）。
- **CI 加真机层**：`.github/workflows/smoke.yml` 新增 `real-export` job（ubuntu + Node 20 + 真实 Chrome，包一层 `--no-sandbox` 脚本），对 3 个代表样例（高校 / 中学函数 / 中学几何）逐条真机导出并上传 `.ggb` 产物；3 次重试，与静态冒烟分开成独立 job，偶发网络失败不拖垮静态门。
- **答疑文档**：`qa-diagnosis.md` 新增 §9「演练素材」——6 例速查表 + 三段式用法（先复现 → 给依据 → 给修法）。

### v1.9.0（2026-12-09 · 中学 24 条全部真机验证 + 三处验证器推断缺口修复）
- **动机**：v1.8.0 只验了 5 条中学样板，其余 19 条标着 `待真机`——而"未验证的样板"等于隐患。本轮把 24 条全部真机跑通（`export_ggb.mjs` 逐条导出、回读、逐张核对预览）。
- **新增 19 个真机样板**：一次函数与不等式、反比例与 k 的几何意义、垂径定理、圆周角与圆心角、全等变换（平移/旋转/轴对称）、频率估计概率、频数分布直方图、正弦型、单位圆定义、指数对数反函数、抛物线定义、圆锥曲线离心率、向量加法、线性规划、导数几何意义、定积分、数列极限、圆锥截面（3D）、二项分布与正态。
- **修 3 处验证器推断缺口**（都是这 19 条实跑撞出来的误报/漏报）：
  1. `validate_types.py` 的 `SAME_AS_ARG` 把 `Translate/Rotate/Reflect/Dilate/Stretch/Shear` 的"同类型参数"错标成第 2 位 → `Rotate(点,…)` 被当成 Number、`Reflect(点,线)` 被当成 Line，导致 `Segment(...)` 连环误报（10 条假阳性）。改为第 1 位（`ApplyMatrix` 仍为第 2 位）。
  2. `Circle(...)` 的返回类型写成 `Conic` → `Arc(圆, 点, 点)` 误报类型不匹配；改为 `Circle`，并让 `Number` 可作为 `Angle` 传入（弧度），坐标对识别支持嵌套括号 `(r*cos(t), r*sin(t))`。
  3. `validate_commands.py` 的括号配对把**字符串字面量内**的 `[` `)` 也算进去 → `Text("区间 [a,b)")` 误报"括号不配对"。改为先剥掉字符串再计数。
- **沉淀 8 条中学真机坑**（写进 `k12-routing.md` §5.5）：`Point(圆弧)` 返回未定义、`Inequality` 不可用、`Polygon` 自动边标签、`Angle` 有向角 270°、`Text` 位置出界、量级差异必须 `ZoomIn`、希腊字母预览缺字形、3D 圆锥截面可用。
- **回归**：`smoke_test.py` **43 → 65 项**（+19 个中学样例逐个双验证，+3 条验证器推断缺口回归）；24 个 K12 样例全部 L1 ok + L2 0 语义错 + 真机导出 `ok=true`。

### v1.8.0（2026-12-09 · 新增中学（K12）创作路由 + 5 个真机样板）
- **动机**：群聊语料与 ggb123.cn 的实际用户都是中小学教师（"初中"出现 10 次、"几何"34 次、"圆"15 次），而技能此前 29 个路由主题**全是高校课程**、全库对「初中/高中/二次函数/勾股/相似」零命中——中学能力是 0，不是弱。
- **新增 `references/k12-routing.md`**：初中 12 + 高中 12 条必做动态（变化 / 核心变量 / 常用指令 / 状态标记），加中学专属四条分水岭（构造依赖、可拖性验收、显隐挂步数、口径优先）与「交付前自检 5 条」。
- **新增 5 个真机样板**（`examples/k12-*.txt` + `.ggb` + `assets/k12-*.png`，全部 `export_ggb.mjs` 导出成功、回读通过）：二次函数三参数、圆的切线（⊥ 半径）、位似与相似、勾股定理拼图、将军饮马（最短路径）。
- **沉淀 4 条中学真机坑**（都是本次实跑撞出来的，不是抄来的）：
  1. `Polygon` 会自动生成 4 条**带标签**的边（画面出现 a2/b3/c1…，且无法按名隐藏，A17）→ 中学场景改用 `Segment` 显式命名 + `ShowLabel(…, false)`；
  2. `rad` 与内置弧度函数同名 → 引擎改名，`SetColor(rad, …)` 真机报失败（L1 已警告，真机确认）→ 改 `radLine`；
  3. `Angle(O, A, B)` 是**有向角**，切线上取错一侧会显示 **270°** 而非 90° → 取 `(y(A-O), -x(A-O))` 这一侧；
  4. `Text` 的 (x, y) 是左上角且在可视区外/贴边会看不见或被截断（两次实跑才发现）→ 留够行高并放在可视区内。
- **定位改口**：description / README 首屏从「高校数学教师」→「中学与高校数学教师」；触发词补二次函数/反比例/勾股/切线/相似/动点最值。
- **回归**：`smoke_test.py` **36 → 43 项**（新增：K12 样例 ≥5 个、5 个样例逐个 L1 ok + L2 0 语义错、`k12-routing.md` 点名的样例文件全部存在）；`test-prompts.json` **69 → 75 例**（+6 条中学：二次函数、圆切线、勾股拼图、将军饮马、位似、圆锥曲线待真机）。

### v1.7.0（2026-12-09 · 新增答疑/排障模式）
- **动机**：GeoGebra 学习一群 1535 条真实语料（机器人 420 条）显示，群里 40% 的问题在"命令语法/报错"、26% 在"属性/界面/显示"、23% 在"导出/分享/PPT"——**用户大多不是要造新图，而是要救一张已有的图**。原技能只有"从零创作"一条路。
- **新增任务分流**：A 造图 / B 答疑 / C 救火 三路，写在「任务分流」一节；B、C 两路走 `references/qa-diagnosis.md`。
- **新增 `references/qa-diagnosis.md`**：7 桶分流（图不对/命令报错/界面属性/脚本交互/环境版本/导出分享/概念口径）+ 六步答法（复述现象→给判断与依据→先给结论→分编号给路径→给可替换片段→标验证状态）+ 五条铁律 + 验证状态制度（已验证/经验/未验证）+ 三种回答模板 + 中学场景四条硬规矩。
- **新增 `data/diagnosis-index.json` + `scripts/diagnose.py`**：38 条「现象 → 根因 → 修法」倒排索引，支持整串包含 / 中文二元组覆盖率 / 最长公共子串三层匹配，口语填充（"按钮**点了**没反应"）也能命中。
- **修**：`scripts/quickstart.py` 在 Windows cp936 控制台因 `✓` 崩溃（`UnicodeEncodeError`，exit=1）——补上与 `validate_*.py` / `smoke_test.py` 一致的 `stdout.reconfigure(encoding="utf-8")` 护栏，exit 0。
- **回归**：`smoke_test.py` 增至 **36 项**（新增诊断索引 schema / 去重 / 三条现象命中 / 无命中兜底 / CLI 退出码）。

### v1.6.2（2026-10-26 · 目录拍平，满足技能平台两级限制）
- **动机**：WorkBuddy 发布技能包要求 `根目录/二级目录/文件` 两级结构，原 `tools/ggb-export/` 属第三层，上传报「目录层级超限」。
- **结构拍平**：`tools/ggb-export/` 下 8 个文件上移到 `tools/`（`readme.md` 改名 `ggb-export-readme.md`），脚本用法不变，仅路径少一层。
- **引用同步**：SKILL.md / README(.en) / examples·assets·references 各文档 / `scripts/quickstart.py` 的 `EXPORT_DIR` 全部改到新路径；README 补「打包发布：两级目录限制」提示（打 zip 需排除 `.git/`、`.github/`）。
- 冒烟仍 **31 项全绿**。

### v1.6.1（2026-10-10 · 新增一键 demo 脚本）
- **新增 `scripts/quickstart.py`**（仅 Python 标准库、跨平台）：`python scripts/quickstart.py` 对自带示例跑 L1+L2 双验证（离线）；`--list` 列示例；加 `--export [--png]` 再真机导出 .ggb（可选，需 Node+Chrome+联网）。只读指令、只写 .ggb/.png，无破坏性操作。
- README「快速开始 / 文件结构」与本节「辅助数据文件」同步。

### v1.6.0（2026-10-10 · 总审整合版）
- **`patterns.md` 整合精简**：v1.5.x 累积的 166 条扁平模式按**数学主题族**重组为 13 族 + 1 张「通用绘图技法」表（每族：共用套路 + 成员表保留原编号/实测标号），文件从 ≈2100 行精简到 ≈500 行，**知识点与真机坑引用零丢失**。
- **更新记录外移**：SKILL.md 内联的 v1.0→v1.5.28 全部条目移入 `CHANGELOG.md`；`SKILL.md` 体积下降、首屏更聚焦。
- **行为不变**：验证器（L1/L2）、真机导出器、冒烟 31 项、测试 prompt 63 例均未改动；`anti-patterns.md`（A1–A34 / B1–B15）保持不变。
- 定位不变：面向高校数学教师的 GeoGebra 动态演示创作助手。
