/* eslint-disable */
// Auto-exported from items_workspaces/AG-1125.json -> implementation.js_code
// Calculator AG-1125 | slug ag-02-008--ag-1125 | https://www.supercalculator.top/calc/ag-02-008--ag-1125
// Standard ref: AUTH-AG-FAO56
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const u = units || {};
  const get = (k, d) => {
    const v = inputs ? inputs[k] : undefined;
    if (v === undefined || v === null || v === '') return d;
    const n = Number(v);
    return isNaN(n) ? d : n;
  };
  const getUnit = (k, d) => (u && u[k]) ? u[k] : d;
  const mmPerInch = 25.4;
  const mPerFt = 0.3048;
  let et0 = get('et0', 5.0);
  const et0Unit = getUnit('et0', 'mm/day');
  if (et0Unit === 'in/day') et0 = et0 * mmPerInch;
  else if (et0Unit === 'mm/month') et0 = et0 / 30.0;
  let kc = get('kc', 1.0);
  let pEff = get('p_eff', 0.0);
  const pEffUnit = getUnit('p_eff', 'mm/day');
  if (pEffUnit === 'in/day') pEff = pEff * mmPerInch;
  let rootDepth = get('root_depth', 0.6);
  const rdUnit = getUnit('root_depth', 'm');
  if (rdUnit === 'cm') rootDepth = rootDepth / 100.0;
  else if (rdUnit === 'mm') rootDepth = rootDepth / 1000.0;
  else if (rdUnit === 'ft') rootDepth = rootDepth * mPerFt;
  let fc = get('fc', 30.0);
  let wp = get('wp', 12.0);
  let mad = get('mad', 0.5);
  let eff = get('efficiency', 0.9);
  if (et0 < 0) et0 = 0;
  if (kc < 0) kc = 0;
  if (pEff < 0) pEff = 0;
  if (rootDepth <= 0) rootDepth = 0.001;
  if (fc <= wp) fc = wp + 0.1;
  if (mad <= 0) mad = 0.01;
  if (mad > 1) mad = 1;
  if (eff <= 0) eff = 0.01;
  if (eff > 1) eff = 1;
  const steps = [];
  let stepNo = 1;
  const etc = kc * et0;
  steps.push({ step_no: stepNo++, key: 'etc', formula: 'ET_c = K_c × ET_0', substituted: 'ET_c = ' + kc.toFixed(4) + ' × ' + et0.toFixed(4), value: etc, unit: 'mm/day' });
  const netIrr = Math.max(0, etc - pEff);
  steps.push({ step_no: stepNo++, key: 'net_irrigation', formula: 'I_net = max(0, ET_c - P_eff)', substituted: 'I_net = max(0, ' + etc.toFixed(4) + ' - ' + pEff.toFixed(4) + ')', value: netIrr, unit: 'mm/day' });
  const taw = (fc - wp) / 100.0 * rootDepth * 1000.0;
  steps.push({ step_no: stepNo++, key: 'taw', formula: 'TAW = (θ_FC - θ_WP) × Z_r × 1000', substituted: 'TAW = (' + fc.toFixed(2) + ' - ' + wp.toFixed(2) + ')/100 × ' + rootDepth.toFixed(4) + ' × 1000', value: taw, unit: 'mm' });
  const raw = mad * taw;
  steps.push({ step_no: stepNo++, key: 'raw', formula: 'RAW = MAD × TAW', substituted: 'RAW = ' + mad.toFixed(4) + ' × ' + taw.toFixed(4), value: raw, unit: 'mm' });
  let interval;
  if (netIrr > 1e-9) interval = raw / netIrr;
  else interval = 999.0;
  steps.push({ step_no: stepNo++, key: 'interval', formula: 'T = RAW / I_net', substituted: 'T = ' + raw.toFixed(4) + ' / ' + netIrr.toFixed(4), value: interval, unit: 'day' });
  const grossIrr = netIrr / eff;
  steps.push({ step_no: stepNo++, key: 'gross_irrigation', formula: 'I_gross = I_net / η', substituted: 'I_gross = ' + netIrr.toFixed(4) + ' / ' + eff.toFixed(4), value: grossIrr, unit: 'mm/day' });
  let status = 'safe';
  let triggered = -1;
  if (interval < 0.5 || interval > 30) { status = 'critical'; triggered = 2; }
  else if (interval < 1.0 || interval > 15) { status = 'warning'; triggered = 1; }
  else { status = 'safe'; triggered = 0; }
  return { outputs: { etc: etc, net_irrigation: netIrr, taw: taw, raw: raw, interval: interval, gross_irrigation: grossIrr }, steps: steps, status: status, triggered_threshold_index: triggered };
}

module.exports = { calculate };
