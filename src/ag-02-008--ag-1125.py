# Auto-exported from items_workspaces/AG-1125.json -> implementation.python_code
# Calculator AG-1125 | slug ag-02-008--ag-1125 | https://www.supercalculator.top/calc/ag-02-008--ag-1125
# Standard ref: AUTH-AG-FAO56
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    u = units or {}
    def get(k, d):
        v = inputs.get(k, d) if inputs else d
        if v is None or v == '':
            return d
        try:
            return float(v)
        except (TypeError, ValueError):
            return d
    def get_unit(k, d):
        return u.get(k, d) if u else d
    mm_per_inch = 25.4
    m_per_ft = 0.3048
    et0 = get('et0', 5.0)
    et0_unit = get_unit('et0', 'mm/day')
    if et0_unit == 'in/day':
        et0 = et0 * mm_per_inch
    elif et0_unit == 'mm/month':
        et0 = et0 / 30.0
    kc = get('kc', 1.0)
    p_eff = get('p_eff', 0.0)
    p_eff_unit = get_unit('p_eff', 'mm/day')
    if p_eff_unit == 'in/day':
        p_eff = p_eff * mm_per_inch
    root_depth = get('root_depth', 0.6)
    rd_unit = get_unit('root_depth', 'm')
    if rd_unit == 'cm':
        root_depth = root_depth / 100.0
    elif rd_unit == 'mm':
        root_depth = root_depth / 1000.0
    elif rd_unit == 'ft':
        root_depth = root_depth * m_per_ft
    fc = get('fc', 30.0)
    wp = get('wp', 12.0)
    mad = get('mad', 0.5)
    eff = get('efficiency', 0.9)
    if et0 < 0: et0 = 0.0
    if kc < 0: kc = 0.0
    if p_eff < 0: p_eff = 0.0
    if root_depth <= 0: root_depth = 0.001
    if fc <= wp: fc = wp + 0.1
    if mad <= 0: mad = 0.01
    if mad > 1: mad = 1.0
    if eff <= 0: eff = 0.01
    if eff > 1: eff = 1.0
    steps = []
    step_no = 1
    etc = kc * et0
    steps.append({'step_no': step_no, 'key': 'etc', 'formula': 'ET_c = K_c × ET_0', 'substituted': 'ET_c = ' + format(kc, '.4f') + ' × ' + format(et0, '.4f'), 'value': etc, 'unit': 'mm/day'})
    step_no += 1
    net_irr = max(0.0, etc - p_eff)
    steps.append({'step_no': step_no, 'key': 'net_irrigation', 'formula': 'I_net = max(0, ET_c - P_eff)', 'substituted': 'I_net = max(0, ' + format(etc, '.4f') + ' - ' + format(p_eff, '.4f') + ')', 'value': net_irr, 'unit': 'mm/day'})
    step_no += 1
    taw = (fc - wp) / 100.0 * root_depth * 1000.0
    steps.append({'step_no': step_no, 'key': 'taw', 'formula': 'TAW = (θ_FC - θ_WP) × Z_r × 1000', 'substituted': 'TAW = (' + format(fc, '.2f') + ' - ' + format(wp, '.2f') + ')/100 × ' + format(root_depth, '.4f') + ' × 1000', 'value': taw, 'unit': 'mm'})
    step_no += 1
    raw = mad * taw
    steps.append({'step_no': step_no, 'key': 'raw', 'formula': 'RAW = MAD × TAW', 'substituted': 'RAW = ' + format(mad, '.4f') + ' × ' + format(taw, '.4f'), 'value': raw, 'unit': 'mm'})
    step_no += 1
    if net_irr > 1e-9:
        interval = raw / net_irr
    else:
        interval = 999.0
    steps.append({'step_no': step_no, 'key': 'interval', 'formula': 'T = RAW / I_net', 'substituted': 'T = ' + format(raw, '.4f') + ' / ' + format(net_irr, '.4f'), 'value': interval, 'unit': 'day'})
    step_no += 1
    gross_irr = net_irr / eff
    steps.append({'step_no': step_no, 'key': 'gross_irrigation', 'formula': 'I_gross = I_net / η', 'substituted': 'I_gross = ' + format(net_irr, '.4f') + ' / ' + format(eff, '.4f'), 'value': gross_irr, 'unit': 'mm/day'})
    if interval < 0.5 or interval > 30:
        status = 'critical'
        triggered = 2
    elif interval < 1.0 or interval > 15:
        status = 'warning'
        triggered = 1
    else:
        status = 'safe'
        triggered = 0
    return {'outputs': {'etc': etc, 'net_irrigation': net_irr, 'taw': taw, 'raw': raw, 'interval': interval, 'gross_irrigation': gross_irr}, 'steps': steps, 'status': status, 'triggered_threshold_index': triggered}


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'et0': 5, 'kc': 1, 'p_eff': 0, 'root_depth': 0.6, 'fc': 30, 'wp': 12, 'mad': 0.5, 'efficiency': 0.9}, {'et0': 'mm/day', 'root_depth': 'm'}), ensure_ascii=False, indent=2))
