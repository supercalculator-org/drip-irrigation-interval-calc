# 0.09 Days or 8.47 Days? Drip Irrigation Interval Swings 92.6× Across 4 Extreme Cases

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/drip-irrigation-interval-extreme-stress-test-4-cases](https://www.supercalculator.top/insights/drip-irrigation-interval-extreme-stress-test-4-cases)

## English

**Move only field capacity and reference evapotranspiration, and the same FAO-56 formula returns 0.091463 to 8.470588 days — yet the agronomically usable band is just 5.23 to 8.47 days.**

> **Key takeaway**: A 92.6× spread, but only a 1.62× usable band: the 0.091463-day floor is a clamped out-of-range input, not an agronomic result.

## The one-line finding

One FAO-56 drip irrigation interval formula, only two inputs moved — field capacity (fc) and reference evapotranspiration (ET0). Four reproducible parameter sets returned **0.091463 to 8.470588 days**, a **92.6× spread**. The agronomically usable band, however, is only **5.23 to 8.47 days (1.62×)**: the 0.09-day floor is a clamped artifact of an out-of-range input.

## Test design

Anchor calculator: [Drip Irrigation Interval](https://www.supercalculator.top/calc/ag-02-008--ag-1125), standard reference AUTH-AG-FAO56. Held constant: kc=1, p_eff=0, root depth 0.6 m, MAD=0.5, efficiency 0.9. Only fc and ET0 were swept along the operating-intensity axis.

| Case | fc (%) | ET0 (mm/day) | Interval (day) | vs baseline | Status |
|---|---|---|---|---|---|
| Lower bound | 6.1 | 3.28 | 0.091463 | 0% | critical |
| Standard baseline | 27 | 8.6 | 5.232558 | +5620.96% | safe |
| Upper bound | 51.8 | 14.9 | 8.013423 | +8661.38% | safe |
| Out-of-range stress | 60 | 17 | 8.470588 | +9161.22% | safe |

## What the runner actually computes

The measured values match the closed form exactly: **interval (day) = (fc − wp) × MAD × Zr × 10 / ET0**. Plugging in the baseline: (27 − 12) × 0.5 × 0.6 × 10 / 8.6 = 5.2326 days, identical to the run output to four decimals. Interval is directly proportional to available water storage (fc − wp) and inversely proportional to ET0 — both elasticities equal 1.

## Reading the 92.6× spread honestly

**First, a near-zero denominator inflates the percentages.** The reported +5620.96% / +8661.38% / +9161.22% are all measured against the clamped lower-bound case. When the baseline is 0.09 days, any normal result becomes a four-digit percentage. That is statistical amplification, not an agronomic conclusion.

**Second, the lower bound is an invalid input.** fc=6.1% sits below the wilting point wp=12%, a soil state that cannot physically exist. The runner clamps available water storage to a near-zero value, which is where 0.091463 days comes from. This case is explicitly labelled an **extreme operating-boundary reference** and must not be used for scheduling.

**Third, the out-of-range case needs the same label.** fc=60% exceeds typical field capacity ceilings (sands ~10–15%, loams ~25–35%, clays ~40–50%), and ET0=17 mm/day sits near arid-region peaks. It is likewise an **extreme operating-boundary reference**.

## Practical takeaway

Across the normal-to-dry band of fc 27–52% and ET0 8.6–14.9 mm/day, the interval holds between **5.23 and 8.47 days** — a 1.62× swing, and the only range worth writing into a schedule. If your field runs above 15 mm/day of ET0, drop MAD from 0.5 to 0.35–0.4 to shorten the cycle and keep the root zone out of stress.

Reproduce all four cases in the [drip irrigation interval calculator](https://www.supercalculator.top/calc/ag-02-008--ag-1125). If you also manage aquaculture water bodies, pair it with the [stocking density calculator](https://www.supercalculator.top/calc/stocking-density--ag-015) for cross-system water accounting.

## FAQ

### Why can four parameter sets differ by 92.6×?

Interval scales with available water storage (fc − wp) and inversely with ET0. The lower-bound case has fc=6.1% below the 12% wilting point, so storage is clamped near zero while ET0 is only 3.28 mm/day — a tiny numerator over a small denominator yields 0.091463 days. The out-of-range case has fc=60% and ET0=17 mm/day, giving 8.470588 days. The two effects compound into the 92.6× spread.

### Can I use the 0.091463-day result for real irrigation scheduling?

No. That case feeds fc=6.1% against a wilting point of 12%, which is physically impossible soil. The runner clamps available water storage to produce 0.091463 days. It is flagged as an extreme operating-boundary reference only. The schedulable band is 5.23 to 8.47 days.

### Are the +5620.96% style percentages trustworthy?

The numbers reproduce, but the interpretation needs care. They are measured against the clamped lower bound of 0.091463 days, so a near-zero denominator turns ordinary results into four-digit percentages. Communicate absolute days or multiples of the standard baseline (1.00× / 1.53× / 1.62×) instead.

### How should I adjust parameters when ET0 is very high?

Lower the management allowed depletion. At MAD=0.5 and ET0=14.9 mm/day the interval stretches to 8.01 days, which risks late-cycle stress in the root zone. Reducing MAD to 0.35–0.4 pulls the cycle back to roughly 5–6 days under high evaporative demand while keeping water use efficient.

---

## 简体中文

**只改「田间持水量」和「参考蒸散」两个输入，同一套 FAO-56 公式给出 0.091463 ~ 8.470588 day 的结果——但真正能下地的区间只有 5.23 ~ 8.47 天。**

> **核心结论**：极差 92.6 倍，可用区间只有 1.62 倍：0.091463 day 的下限是输入越界后被钳制的产物，不是农艺结论。

## 一句话结论

同一套 FAO-56 滴灌灌水周期公式，只动「田间持水量 fc」与「参考蒸散 ET0」两个输入，4 组可复现参数跑出 **0.091463 ~ 8.470588 day**，极差 **92.6 倍**。但真正可用的农艺区间只有 **5.23 ~ 8.47 day（1.62 倍）**——那个 0.09 天的「下限边界」是输入越界后被钳制的产物。

## 测试设计

锚点算子：[滴灌系统 · 灌水周期](https://www.supercalculator.top/zh-cn/calc/ag-02-008--ag-1125)，标准参照 AUTH-AG-FAO56。固定 kc=1、p_eff=0、根深 0.6 m、MAD=0.5、效率 0.9，仅沿「工况强度」轴扫描 fc 与 ET0。

| 组别 | fc (%) | ET0 (mm/day) | 灌水周期 (day) | 相对基准 | 状态 |
|---|---|---|---|---|---|
| 下限边界 | 6.1 | 3.28 | 0.091463 | 0% | critical |
| 常规基准 | 27 | 8.6 | 5.232558 | +5620.96% | safe |
| 上限边界 | 51.8 | 14.9 | 8.013423 | +8661.38% | safe |
| 越界压力测试 | 60 | 17 | 8.470588 | +9161.22% | safe |

## 跑出来的规律

实跑结果与公式完全吻合：**灌水周期(day) = (fc − wp) × MAD × Zr × 10 / ET0**。代入常规基准：(27 − 12) × 0.5 × 0.6 × 10 / 8.6 = 5.2326 day，与实测值一致到小数点后四位。也就是说，周期对「有效水储量 (fc − wp)」成正比、对 ET0 成反比，两个弹性系数都等于 1。

## 92.6 倍该怎么读

**第一，分母趋零放大了百分比。** 报告中的 +5620.96% / +8661.38% / +9161.22% 都是以被钳制的下限组为基准算出来的。当基准值只有 0.09 天时，任何正常结果都会被放大成四位数百分比，这是统计放大，不是农艺结论。

**第二，下限组是无效输入。** fc=6.1% 低于凋萎点 wp=12%，物理上不存在这种土壤状态。运行器把有效水储量钳制到极小值，才得到 0.091463 day。该组如实标注为**极端工况边界参考**，仅用于验证边界行为，不可用于灌溉排程。

**第三，越界组同样要打标。** fc=60% 已超出常见土壤田间持水量上限（砂土约 10–15%、壤土 25–35%、黏土 40–50%），ET0=17 mm/day 也接近极端干旱区峰值。该组同样属**极端工况边界参考**。

## 实操建议

在 fc 27–52%、ET0 8.6–14.9 mm/day 的常规到偏干区间内，灌水周期稳定落在 **5.23 ~ 8.47 天**，波动幅度 1.62 倍，这才是可以写进灌溉排程的数字。若你的地块 ET0 超过 15 mm/day，建议把 MAD 从 0.5 下调到 0.35–0.4，用更短的周期换取根区不出现胁迫。

需要复现全部 4 组参数，可直接打开 [滴灌系统 · 灌水周期计算器](https://www.supercalculator.top/zh-cn/calc/ag-02-008--ag-1125)；若同时管理水产养殖水体，可配合 [养殖密度与水体载鱼量](https://www.supercalculator.top/zh-cn/calc/stocking-density--ag-015) 做跨系统用水核算。

## 常见问题

### 为什么 4 组参数的灌水周期能差 92.6 倍？

因为灌水周期与有效水储量 (fc − wp) 成正比、与参考蒸散 ET0 成反比。下限组 fc=6.1% 低于凋萎点 12%，有效水储量被钳制到接近零，同时 ET0 只有 3.28 mm/day，分子极小、分母也小，最终得到 0.091463 day；越界组 fc=60%、ET0=17 mm/day，分子大、分母也大，得到 8.470588 day。两端相乘效应叠加，才出现 92.6 倍极差。

### 0.091463 day 这个结果可以直接用于灌溉排程吗？

不可以。该组输入 fc=6.1% 低于凋萎点 wp=12%，物理上不存在这种土壤状态，运行器对有效水储量做了钳制才输出 0.091463 day。它被标注为极端工况边界参考，只用于验证边界行为。可用的排程区间是 5.23 ~ 8.47 天。

### 报告里的 +5620.96% 这类百分比可信吗？

数值本身可复现，但解读要谨慎。这些百分比以被钳制的下限组（0.091463 day）为基准，分母趋零会把正常结果放大成四位数百分比，属于统计放大效应。建议改用绝对天数或相对常规基准的倍数（1.00× / 1.53× / 1.62×）来沟通。

### ET0 很高时应该怎么调整参数？

优先下调允许消耗量 MAD。常规基准用 MAD=0.5 得到 5.23 天，若 ET0 升到 14.9 mm/day 而 MAD 仍为 0.5，周期会拉到 8.01 天，根区在后期容易进入胁迫。把 MAD 降到 0.35–0.4，可在高蒸散条件下把周期压回 5–6 天，兼顾节水与不减产。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/drip-irrigation-interval-extreme-stress-test-4-cases](https://www.supercalculator.top/insights/drip-irrigation-interval-extreme-stress-test-4-cases)
