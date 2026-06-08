# 实验七 · 触发器 —— 实验内容① 接线图

**实验内容①：用 74LS00 构成一个 RS 触发器**（对应实验指导书 图 7.1）

将四 2 输入与非门芯片 74LS00 中的两个与非门交叉耦合，构成基本 RS 触发器：
R、S 端接电平开关 K1、K2 的输出，Q、Q̄ 端接电平指示灯 L0、L1。改变 R、S 的
电平，观测并记录 Q、Q̄ 的值。

![RS 触发器接线图](exp7-RS触发器-接线图.png)

## 实际接线（74LS00 引脚对应）

74LS00 为 14 脚 DIP 封装，pin14 = Vcc(+5V)，pin7 = GND。本实验使用其中 2 个门：

| 门 | 输入引脚 | 输出引脚 | 接线 |
|----|----------|----------|------|
| 门1 | pin1, pin2 | pin3 | pin1 ← R(K1)，pin2 ← Q̄(来自 pin6)，pin3 → Q(L0) |
| 门2 | pin4, pin5 | pin6 | pin4 ← S(K2)，pin5 ← Q(来自 pin3)，pin6 → Q̄(L1) |

交叉耦合关系：

```
Q  = NAND(R, Q̄)      ← 门1 (pin1,pin2 → pin3)
Q̄ = NAND(S, Q)       ← 门2 (pin4,pin5 → pin6)
```

接线清单：

- pin1 ─ 电平开关 K1（R）
- pin4 ─ 电平开关 K2（S）
- pin3 ─ 指示灯 L0（Q），并跨接到 pin5
- pin6 ─ 指示灯 L1（Q̄），并跨接到 pin2
- pin14 ─ +5V
- pin7 ─ GND

## 表 7.1 RS 触发器功能表（指导书实测结果）

| R | S | Q | Q̄ | 说明 |
|---|---|---|----|------|
| 1 | 0 | 0 | 1 | 置 0（复位） |
| 0 | 1 | 1 | 0 | 置 1（置位） |
| 1 | 1 | — | — | 保持 |
| 0 | 0 | 1 | 1 | 非法状态（Q 与 Q̄ 不互补） |

> 注：本电路为由与非门构成的基本 RS 触发器，输入低电平有效。R = 0、S = 0 时
> Q 与 Q̄ 同时为 1，违反"Q 与 Q̄ 应互补"的定义，属非法状态。

## 重新生成图片

```bash
pip install python-snappy cairosvg   # 依赖
python3 draw_wiring.py               # 生成 wiring.svg / wiring.png
```

图片由 `draw_wiring.py` 用 cairosvg 渲染（中文字体使用 WenQuanYi Zen Hei）。
