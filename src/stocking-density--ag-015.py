# Auto-exported from items_workspaces/AG-015.json -> implementation.python_code
# Calculator AG-015 | slug stocking-density--ag-015 | https://www.supercalculator.top/calc/stocking-density--ag-015
# Standard ref: REF-AG-LEGACY
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    steps = []
    area = inputs.get('area', 0)
    volume = inputs.get('volume', 0)
    fish_count = inputs.get('fish_count', 0)
    avg_weight = inputs.get('avg_weight', 0)
    survival_rate = inputs.get('survival_rate', 100)
    system_type = inputs.get('system_type', 'pond')
    do_supply = inputs.get('do_supply', 0)
    oxygen_consumption_rate = inputs.get('oxygen_consumption_rate', 0)

    units = units if units else {}
    area_unit = units.get('area', 'm2')
    volume_unit = units.get('volume', 'm3')
    weight_unit = units.get('avg_weight', 'g')
    do_unit = units.get('do_supply', 'kg/d')

    area_factors = {'m2': 1.0, 'mu': 666.667, 'ha': 10000.0, 'ft2': 0.092903}
    volume_factors = {'m3': 1.0, 'L': 0.001, 'gal': 0.00378541}
    weight_factors = {'g': 1.0, 'kg': 1000.0}
    do_factors = {'kg/d': 1.0, 'g/d': 0.001}

    area_si = area * area_factors.get(area_unit, 1.0)
    volume_si = volume * volume_factors.get(volume_unit, 1.0)
    weight_si_g = avg_weight * weight_factors.get(weight_unit, 1.0)
    do_si = do_supply * do_factors.get(do_unit, 1.0)

    steps.append({'step_no': 1, 'key': 'unit_normalization', 'formula': 'SI = raw x factor', 'substituted': 'area=' + str(area) + area_unit + ', vol=' + str(volume) + volume_unit + ', wt=' + str(avg_weight) + weight_unit, 'value': 0, 'unit': '-'})

    if area_si <= 0 and volume_si <= 0:
        return {'outputs': {'area_density': 0, 'biomass_density': 0, 'effective_count': 0, 'total_biomass_kg': 0, 'max_carrying_capacity': 0, 'area_density_ratio': 0, 'biomass_density_ratio': 0}, 'steps': steps, 'status': 'critical', 'triggered_threshold_index': 2}

    effective_count = fish_count * (survival_rate / 100.0)
    steps.append({'step_no': 2, 'key': 'effective_count', 'formula': 'N_eff = N x survival_rate / 100', 'substituted': str(fish_count) + ' x ' + str(survival_rate) + ' / 100', 'value': effective_count, 'unit': '尾'})

    area_density = effective_count / area_si if area_si > 0 else 0
    steps.append({'step_no': 3, 'key': 'area_density', 'formula': 'D_area = N_eff / A', 'substituted': str(effective_count) + ' / ' + str(area_si), 'value': area_density, 'unit': '尾/m2'})

    total_biomass_kg = effective_count * weight_si_g / 1000.0
    biomass_density = total_biomass_kg / volume_si if volume_si > 0 else 0
    steps.append({'step_no': 4, 'key': 'biomass_density', 'formula': 'B = N_eff x W / V', 'substituted': str(effective_count) + ' x ' + str(weight_si_g / 1000) + ' / ' + str(volume_si), 'value': biomass_density, 'unit': 'kg/m3'})

    system_limits = {
        'pond': {'area_density_limit': 30, 'biomass_density_limit': 5},
        'cage': {'area_density_limit': 100, 'biomass_density_limit': 20},
        'ras': {'area_density_limit': 200, 'biomass_density_limit': 50}
    }
    limits = system_limits.get(system_type, system_limits['pond'])

    max_carrying_capacity = 0
    if do_si > 0 and oxygen_consumption_rate > 0:
        max_carrying_capacity = do_si / oxygen_consumption_rate
        steps.append({'step_no': 5, 'key': 'max_carrying_capacity', 'formula': 'B_max = DO_supply / OCR', 'substituted': str(do_si) + ' / ' + str(oxygen_consumption_rate), 'value': max_carrying_capacity, 'unit': 'kg'})

    area_ratio = area_density / limits['area_density_limit'] if limits['area_density_limit'] > 0 else 0
    biomass_ratio = biomass_density / limits['biomass_density_limit'] if limits['biomass_density_limit'] > 0 else 0
    max_ratio = max(area_ratio, biomass_ratio)

    steps.append({'step_no': 6, 'key': 'threshold_check', 'formula': 'ratio = max(D_area/D_lim, B/B_lim)', 'substituted': 'max(' + str(round(area_ratio, 3)) + ', ' + str(round(biomass_ratio, 3)) + ')', 'value': max_ratio, 'unit': '-'})

    status = 'safe'
    triggered_threshold_index = 0
    if max_ratio > 1.0:
        status = 'critical'
        triggered_threshold_index = 2
    elif max_ratio > 0.8:
        status = 'warning'
        triggered_threshold_index = 1

    return {
        'outputs': {
            'area_density': area_density,
            'biomass_density': biomass_density,
            'effective_count': effective_count,
            'total_biomass_kg': total_biomass_kg,
            'max_carrying_capacity': max_carrying_capacity,
            'area_density_ratio': area_ratio,
            'biomass_density_ratio': biomass_ratio
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': triggered_threshold_index
    }

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'area': 1000, 'volume': 1500, 'fish_count': 15000, 'avg_weight': 250, 'survival_rate': 90, 'system_type': 'pond', 'do_supply': 0, 'oxygen_consumption_rate': 0}, {'area': 'm2', 'volume': 'm3', 'avg_weight': 'g', 'survival_rate': '%', 'do_supply': 'kg/d'}), ensure_ascii=False, indent=2))
