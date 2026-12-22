[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# 0,09 jour ou 8,47 jours ? L'intervalle d'irrigation goutte-à-goutte varie de 92,6× sur 4 cas extrêmes

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Ne faites bouger que la capacité au champ et l'évapotranspiration de référence : la même formule FAO-56 renvoie de 0,091463 à 8,470588 jour, alors que la plage réellement utilisable n'est que de 5,23 à 8,47 jours.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Agriculture & Food / 农业与食品 (`AG`) |
| Sous-catégorie | Irrigation & Crop Water / 灌溉与需水 (`AG-02`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-00041` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> Un écart de 92,6×, mais une plage utile de 1,62× seulement : le plancher de 0,091463 jour est une entrée hors plage écrêtée, pas un résultat agronomique.

### Questions traitées dans le rapport complet

- **Pourquoi quatre jeux de paramètres peuvent-ils différer de 92,6× ?**
- **Peut-on utiliser le résultat de 0,091463 jour pour planifier l'irrigation ?**
- **Les pourcentages du type +5620,96 % sont-ils fiables ?**
- **Comment ajuster les paramètres quand ET0 est très élevé ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `ag-02-008--ag-1125` | — |
| `stocking-density--ag-015` | — |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Calculateur d'intervalle d'irrigation goutte-à-goutte](https://www.supercalculator.top/fr/calc/ag-02-008--ag-1125)** — `AG-1125` / `ag-02-008--ag-1125`
  - Entrées: et0 (mm/day), kc (empty), p_eff (mm/day), root_depth (m), fc (%), wp (%), mad (empty), efficiency (empty)
  - Sorties: etc (mm/day), net_irrigation (mm/day), taw (mm), raw (mm), interval (day), gross_irrigation (mm/day)
  - Référence normative: `AUTH-AG-FAO56` · Source: `src/ag-02-008--ag-1125.js`, `src/ag-02-008--ag-1125.py`
- **[Calculateur de densité d'élevage et de capacité de charge](https://www.supercalculator.top/fr/calc/stocking-density--ag-015)** — `AG-015` / `stocking-density--ag-015`
  - Entrées: area (m2), volume (m3), fish_count (empty), avg_weight (g), survival_rate (%), system_type (empty), do_supply (kg/d), oxygen_consumption_rate (kg/kg/d)
  - Sorties: area_density (尾/m²), biomass_density (kg/m³), effective_count (尾), total_biomass_kg (kg), max_carrying_capacity (kg), area_density_ratio (-), biomass_density_ratio (-)
  - Référence normative: `REF-AG-LEGACY` · Source: `src/stocking-density--ag-015.js`, `src/stocking-density--ag-015.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/drip-irrigation-interval-extreme-stress-test-4-cases](https://www.supercalculator.top/fr/insights/drip-irrigation-interval-extreme-stress-test-4-cases)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/ag-02-008--ag-1125.js"); console.log(calculate({"et0":5,"kc":1,"p_eff":0,"root_depth":0.6,"fc":30,"wp":12,"mad":0.5,"efficiency":0.9}, {"et0":"mm/day","root_depth":"m"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/ag-02-008--ag-1125.py'); print(m['calculate']({'et0': 5, 'kc': 1, 'p_eff': 0, 'root_depth': 0.6, 'fc': 30, 'wp': 12, 'mad': 0.5, 'efficiency': 0.9}, {'et0': 'mm/day', 'root_depth': 'm'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
