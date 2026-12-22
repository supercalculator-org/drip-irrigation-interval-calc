[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# ¿0,09 días o 8,47 días? El intervalo de riego por goteo varía 92,6× en 4 casos extremos

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Mueve solo la capacidad de campo y la evapotranspiración de referencia y la misma fórmula FAO-56 devuelve de 0,091463 a 8,470588 días, aunque la banda realmente utilizable es de 5,23 a 8,47 días.**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Agriculture & Food / 农业与食品 (`AG`) |
| Subcategoría | Irrigation & Crop Water / 灌溉与需水 (`AG-02`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-00041` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> Una dispersión de 92,6×, pero una banda útil de solo 1,62×: el mínimo de 0,091463 días es una entrada fuera de rango recortada, no un resultado agronómico.

### Preguntas respondidas en el informe completo

- **¿Por qué cuatro conjuntos de parámetros pueden diferir 92,6×?**
- **¿Puedo usar el resultado de 0,091463 días para programar riegos reales?**
- **¿Son fiables los porcentajes del tipo +5620,96 %?**
- **¿Cómo ajustar los parámetros cuando ET0 es muy alto?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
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

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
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

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `ag-02-008--ag-1125` | — |
| `stocking-density--ag-015` | — |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Calculadora de intervalo de riego por goteo](https://www.supercalculator.top/es/calc/ag-02-008--ag-1125)** — `AG-1125` / `ag-02-008--ag-1125`
  - Entradas: et0 (mm/day), kc (empty), p_eff (mm/day), root_depth (m), fc (%), wp (%), mad (empty), efficiency (empty)
  - Salidas: etc (mm/day), net_irrigation (mm/day), taw (mm), raw (mm), interval (day), gross_irrigation (mm/day)
  - Referencia normativa: `AUTH-AG-FAO56` · Código fuente: `src/ag-02-008--ag-1125.js`, `src/ag-02-008--ag-1125.py`
- **[Calculadora de densidad de cultivo y capacidad de carga](https://www.supercalculator.top/es/calc/stocking-density--ag-015)** — `AG-015` / `stocking-density--ag-015`
  - Entradas: area (m2), volume (m3), fish_count (empty), avg_weight (g), survival_rate (%), system_type (empty), do_supply (kg/d), oxygen_consumption_rate (kg/kg/d)
  - Salidas: area_density (尾/m²), biomass_density (kg/m³), effective_count (尾), total_biomass_kg (kg), max_carrying_capacity (kg), area_density_ratio (-), biomass_density_ratio (-)
  - Referencia normativa: `REF-AG-LEGACY` · Código fuente: `src/stocking-density--ag-015.js`, `src/stocking-density--ag-015.py`

## Estructura del repositorio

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

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/drip-irrigation-interval-extreme-stress-test-4-cases](https://www.supercalculator.top/es/insights/drip-irrigation-interval-extreme-stress-test-4-cases)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/ag-02-008--ag-1125.js"); console.log(calculate({"et0":5,"kc":1,"p_eff":0,"root_depth":0.6,"fc":30,"wp":12,"mad":0.5,"efficiency":0.9}, {"et0":"mm/day","root_depth":"m"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/ag-02-008--ag-1125.py'); print(m['calculate']({'et0': 5, 'kc': 1, 'p_eff': 0, 'root_depth': 0.6, 'fc': 30, 'wp': 12, 'mad': 0.5, 'efficiency': 0.9}, {'et0': 'mm/day', 'root_depth': 'm'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
