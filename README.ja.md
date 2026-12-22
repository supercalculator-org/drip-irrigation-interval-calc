[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0.09日か8.47日か——点滴灌漑の灌水間隔が4つの極端条件で92.6倍に開いた

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**現場容水量と基準蒸発散量の2入力だけを動かすと、同じFAO-56式が0.091463〜8.470588 dayを返す。ただし実際に使える帯域は5.23〜8.47日のみ。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Agriculture & Food / 农业与食品 (`AG`) |
| サブカテゴリ | Irrigation & Crop Water / 灌溉与需水 (`AG-02`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-00041` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 極差92.6倍、使える幅は1.62倍。0.091463 dayの下限は入力が範囲外となりクランプされた結果で、農学的な結論ではありません。

### 本レポートで回答するよくある質問

- **なぜ4組のパラメータで92.6倍も差が出るのですか？**
- **0.091463 day をそのまま灌水計画に使えますか？**
- **+5620.96% のような百分率は信頼できますか？**
- **ET0が非常に高いときはどう調整すべきですか？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `ag-02-008--ag-1125` | — |
| `stocking-density--ag-015` | — |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[点滴灌漑システム・灌水間隔計算機](https://www.supercalculator.top/ja/calc/ag-02-008--ag-1125)** — `AG-1125` / `ag-02-008--ag-1125`
  - 入力パラメータ: et0 (mm/day), kc (empty), p_eff (mm/day), root_depth (m), fc (%), wp (%), mad (empty), efficiency (empty)
  - 出力結果: etc (mm/day), net_irrigation (mm/day), taw (mm), raw (mm), interval (day), gross_irrigation (mm/day)
  - 準拠規格: `AUTH-AG-FAO56` · ソース: `src/ag-02-008--ag-1125.js`, `src/ag-02-008--ag-1125.py`
- **[養殖密度・水体収容限界計算機](https://www.supercalculator.top/ja/calc/stocking-density--ag-015)** — `AG-015` / `stocking-density--ag-015`
  - 入力パラメータ: area (m2), volume (m3), fish_count (empty), avg_weight (g), survival_rate (%), system_type (empty), do_supply (kg/d), oxygen_consumption_rate (kg/kg/d)
  - 出力結果: area_density (尾/m²), biomass_density (kg/m³), effective_count (尾), total_biomass_kg (kg), max_carrying_capacity (kg), area_density_ratio (-), biomass_density_ratio (-)
  - 準拠規格: `REF-AG-LEGACY` · ソース: `src/stocking-density--ag-015.js`, `src/stocking-density--ag-015.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/drip-irrigation-interval-extreme-stress-test-4-cases](https://www.supercalculator.top/ja/insights/drip-irrigation-interval-extreme-stress-test-4-cases)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/ag-02-008--ag-1125.js"); console.log(calculate({"et0":5,"kc":1,"p_eff":0,"root_depth":0.6,"fc":30,"wp":12,"mad":0.5,"efficiency":0.9}, {"et0":"mm/day","root_depth":"m"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/ag-02-008--ag-1125.py'); print(m['calculate']({'et0': 5, 'kc': 1, 'p_eff': 0, 'root_depth': 0.6, 'fc': 30, 'wp': 12, 'mad': 0.5, 'efficiency': 0.9}, {'et0': 'mm/day', 'root_depth': 'm'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
