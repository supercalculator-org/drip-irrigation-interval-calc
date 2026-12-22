/* eslint-disable */
// Auto-exported from items_workspaces/AG-015.json -> implementation.js_code
// Calculator AG-015 | slug stocking-density--ag-015 | https://www.supercalculator.top/calc/stocking-density--ag-015
// Standard ref: REF-AG-LEGACY
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const steps = [];
  const area = inputs.area || 0;
  const volume = inputs.volume || 0;
  const fish_count = inputs.fish_count || 0;
  const avg_weight = inputs.avg_weight || 0;
  const survival_rate = inputs.survival_rate !== undefined ? inputs.survival_rate : 100;
  const system_type = inputs.system_type || 'pond';
  const do_supply = inputs.do_supply || 0;
  const oxygen_consumption_rate = inputs.oxygen_consumption_rate || 0;

  const area_unit = (units && units.area) || 'm2';
  const volume_unit = (units && units.volume) || 'm3';
  const weight_unit = (units && units.avg_weight) || 'g';
  const do_unit = (units && units.do_supply) || 'kg/d';

  const area_factors = { 'm2': 1.0, 'mu': 666.667, 'ha': 10000.0, 'ft2': 0.092903 };
  const volume_factors = { 'm3': 1.0, 'L': 0.001, 'gal': 0.00378541 };
  const weight_factors = { 'g': 1.0, 'kg': 1000.0 };
  const do_factors = { 'kg/d': 1.0, 'g/d': 0.001 };

  const area_si = area * (area_factors[area_unit] || 1.0);
  const volume_si = volume * (volume_factors[volume_unit] || 1.0);
  const weight_si_g = avg_weight * (weight_factors[weight_unit] || 1.0);
  const do_si = do_supply * (do_factors[do_unit] || 1.0);

  steps.push({ step_no: 1, key: 'unit_normalization', formula: 'SI = raw x factor', substituted: 'area=' + area + area_unit + ', vol=' + volume + volume_unit + ', wt=' + avg_weight + weight_unit, value: 0, unit: '-' });

  if (area_si <= 0 && volume_si <= 0) {
    return { outputs: { area_density: 0, biomass_density: 0, effective_count: 0, total_biomass_kg: 0, max_carrying_capacity: 0, area_density_ratio: 0, biomass_density_ratio: 0 }, steps: steps, status: 'critical', triggered_threshold_index: 2 };
  }

  const effective_count = fish_count * (survival_rate / 100.0);
  steps.push({ step_no: 2, key: 'effective_count', formula: 'N_eff = N x survival_rate / 100', substituted: fish_count + ' x ' + survival_rate + ' / 100', value: effective_count, unit: '尾' });

  const area_density = area_si > 0 ? effective_count / area_si : 0;
  steps.push({ step_no: 3, key: 'area_density', formula: 'D_area = N_eff / A', substituted: effective_count + ' / ' + area_si, value: area_density, unit: '尾/m2' });

  const total_biomass_kg = effective_count * weight_si_g / 1000.0;
  const biomass_density = volume_si > 0 ? total_biomass_kg / volume_si : 0;
  steps.push({ step_no: 4, key: 'biomass_density', formula: 'B = N_eff x W / V', substituted: effective_count + ' x ' + (weight_si_g / 1000) + ' / ' + volume_si, value: biomass_density, unit: 'kg/m3' });

  const system_limits = {
    'pond': { area_density_limit: 30, biomass_density_limit: 5 },
    'cage': { area_density_limit: 100, biomass_density_limit: 20 },
    'ras': { area_density_limit: 200, biomass_density_limit: 50 }
  };
  const limits = system_limits[system_type] || system_limits['pond'];

  let max_carrying_capacity = 0;
  if (do_si > 0 && oxygen_consumption_rate > 0) {
    max_carrying_capacity = do_si / oxygen_consumption_rate;
    steps.push({ step_no: 5, key: 'max_carrying_capacity', formula: 'B_max = DO_supply / OCR', substituted: do_si + ' / ' + oxygen_consumption_rate, value: max_carrying_capacity, unit: 'kg' });
  }

  const area_ratio = limits.area_density_limit > 0 ? area_density / limits.area_density_limit : 0;
  const biomass_ratio = limits.biomass_density_limit > 0 ? biomass_density / limits.biomass_density_limit : 0;
  const max_ratio = Math.max(area_ratio, biomass_ratio);

  steps.push({ step_no: 6, key: 'threshold_check', formula: 'ratio = max(D_area/D_lim, B/B_lim)', substituted: 'max(' + area_ratio.toFixed(3) + ', ' + biomass_ratio.toFixed(3) + ')', value: max_ratio, unit: '-' });

  let status = 'safe';
  let triggered_threshold_index = 0;
  if (max_ratio > 1.0) {
    status = 'critical';
    triggered_threshold_index = 2;
  } else if (max_ratio > 0.8) {
    status = 'warning';
    triggered_threshold_index = 1;
  }

  return {
    outputs: {
      area_density: area_density,
      biomass_density: biomass_density,
      effective_count: effective_count,
      total_biomass_kg: total_biomass_kg,
      max_carrying_capacity: max_carrying_capacity,
      area_density_ratio: area_ratio,
      biomass_density_ratio: biomass_ratio
    },
    steps: steps,
    status: status,
    triggered_threshold_index: triggered_threshold_index
  };
}

module.exports = { calculate };
