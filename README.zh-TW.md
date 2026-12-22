[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0.09 天還是 8.47 天？滴灌灌水週期 4 組極端工況跑出 92.6 倍反差

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**只改「田間持水量」和「參考蒸散」兩個輸入，同一套 FAO-56 公式給出 0.091463 ~ 8.470588 day 的結果——但真正能下地的區間只有 5.23 ~ 8.47 天。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Agriculture & Food / 农业与食品 (`AG`) |
| 二級子類 | Irrigation & Crop Water / 灌溉与需水 (`AG-02`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-00041` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 極差 92.6 倍，可用區間只有 1.62 倍：0.091463 day 的下限是輸入越界後被鉗制的產物，不是農藝結論。

### 完整報告中的高頻問題

- **為什麼 4 組引數的灌水週期能差 92.6 倍？**
- **0.091463 day 這個結果可以直接用於灌溉排程嗎？**
- **報告裡的 +5620.96% 這類百分比可信嗎？**
- **ET0 很高時應該怎麼調整引數？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
| --- | --- | --- | ---: | --- | --- |
| `ag-02-008--ag-1125` | `et0` | number | 5 | mm/day | mm/day, in/day, mm/month |
| `ag-02-008--ag-1125` | `kc` | number | 1 | empty | empty |
| `ag-02-008--ag-1125` | `p_eff` | number | 0 | mm/day | mm/day, in/day |
| `ag-02-008--ag-1125` | `root_depth` | number | 0.6 | m | m, cm, mm, ft |
| `ag-02-008--ag-1125` | `fc` | number | 30 | % | % |
| `ag-02-008--ag-1125` | `wp` | number | 12 | % | % |
| `ag-02-008--ag-1125` | `mad` | number | 0.5 | empty | empty |
| `ag-02-008--ag-1125` | `efficiency` | number | 0.9 | empty | empty |
| `stocking-density--ag-015` | `area` | number | 1000 | m2 | m2, mu, ha, ft2 |
| `stocking-density--ag-015` | `volume` | number | 1500 | m3 | m3, L, gal |
| `stocking-density--ag-015` | `fish_count` | number | 15000 | empty | empty |
| `stocking-density--ag-015` | `avg_weight` | number | 250 | g | g, kg |
| `stocking-density--ag-015` | `survival_rate` | number | 90 | % | % |
| `stocking-density--ag-015` | `system_type` | select | pond | empty | empty |
| `stocking-density--ag-015` | `do_supply` | number | 0 | kg/d | kg/d, g/d |
| `stocking-density--ag-015` | `oxygen_consumption_rate` | number | 0 | kg/kg/d | kg/kg/d |

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
| --- | --- | --- | ---: | :---: |
| `ag-02-008--ag-1125` | `etc` | mm/day | 3 |  |
| `ag-02-008--ag-1125` | `net_irrigation` | mm/day | 3 |  |
| `ag-02-008--ag-1125` | `taw` | mm | 2 |  |
| `ag-02-008--ag-1125` | `raw` | mm | 2 |  |
| `ag-02-008--ag-1125` | `interval` | day | 2 | ✓ |
| `ag-02-008--ag-1125` | `gross_irrigation` | mm/day | 3 |  |
| `stocking-density--ag-015` | `area_density` | 尾/m² | 2 | ✓ |
| `stocking-density--ag-015` | `biomass_density` | kg/m³ | 3 | ✓ |
| `stocking-density--ag-015` | `effective_count` | 尾 | 0 |  |
| `stocking-density--ag-015` | `total_biomass_kg` | kg | 2 |  |
| `stocking-density--ag-015` | `max_carrying_capacity` | kg | 2 |  |
| `stocking-density--ag-015` | `area_density_ratio` | - | 3 |  |
| `stocking-density--ag-015` | `biomass_density_ratio` | - | 3 |  |

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `ag-02-008--ag-1125` | — |
| `stocking-density--ag-015` | — |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[滴灌系統 · 灌水週期計算器](https://www.supercalculator.top/zh-tw/calc/ag-02-008--ag-1125)** — `AG-1125` / `ag-02-008--ag-1125`
  - 輸入參數: et0 (mm/day), kc (empty), p_eff (mm/day), root_depth (m), fc (%), wp (%), mad (empty), efficiency (empty)
  - 輸出結果: etc (mm/day), net_irrigation (mm/day), taw (mm), raw (mm), interval (day), gross_irrigation (mm/day)
  - 標準依據: `AUTH-AG-FAO56` · 原始碼: `src/ag-02-008--ag-1125.js`, `src/ag-02-008--ag-1125.py`
- **[養殖密度與水體載魚量計算器](https://www.supercalculator.top/zh-tw/calc/stocking-density--ag-015)** — `AG-015` / `stocking-density--ag-015`
  - 輸入參數: area (m2), volume (m3), fish_count (empty), avg_weight (g), survival_rate (%), system_type (empty), do_supply (kg/d), oxygen_consumption_rate (kg/kg/d)
  - 輸出結果: area_density (尾/m²), biomass_density (kg/m³), effective_count (尾), total_biomass_kg (kg), max_carrying_capacity (kg), area_density_ratio (-), biomass_density_ratio (-)
  - 標準依據: `REF-AG-LEGACY` · 原始碼: `src/stocking-density--ag-015.js`, `src/stocking-density--ag-015.py`

## 儲存庫結構

```text
0-09-days-or-8-47-drip-irrigation-interval-swings-92-6-across-4-extreme-cases/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/drip-irrigation-interval-extreme-stress-test-4-cases](https://www.supercalculator.top/zh-tw/insights/drip-irrigation-interval-extreme-stress-test-4-cases)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/ag-02-008--ag-1125.js"); console.log(calculate({"et0":5,"kc":1,"p_eff":0,"root_depth":0.6,"fc":30,"wp":12,"mad":0.5,"efficiency":0.9}, {"et0":"mm/day","root_depth":"m"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/ag-02-008--ag-1125.py'); print(m['calculate']({'et0': 5, 'kc': 1, 'p_eff': 0, 'root_depth': 0.6, 'fc': 30, 'wp': 12, 'mad': 0.5, 'efficiency': 0.9}, {'et0': 'mm/day', 'root_depth': 'm'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
