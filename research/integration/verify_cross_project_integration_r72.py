import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r72.json').read_text());p=d['pins']
assert len(p)==26 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=207,full=207,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert len(d['license_document_readbacks'])==4 and all(re.fullmatch('[0-9a-f]{64}',x['document']['sha256']) for x in d['license_document_readbacks'])
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(489,491,1476,1453,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==18
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_24h_window'] is None and w[1]['actual_thermal_input'] is None and w[2]['actual_intrinsic_molecular_diffusion'] is None and w[3]['actual_TOC_numeric'] is None and w[4]['actual_accepted_LCOW'] is None
v=d['full_vector'];assert [x['cap5000_admitted'] for x in v['rows']]==[True,True,False,False] and v['physical_memory_peak'] is None and not v['strict_inverse_gate_relaxed']
g=d['gte'];assert sum(x['orders'] for x in g['rows'])==18 and g['near_reverse_same_pins'] and g['fixture_pins_not_external_authority'] and g['model_inference']==0
assert not d['range_receipt']['cases'][1]['expect']['fixture_match'] and d['kc']['actual_site'] is None and d['kc']['peace_efficacy'] is None
s=d['owner_site_designation'];assert s['site_name_th']=='สวนสาระธรรมวาสนาบารมี' and s['map_url']=='https://maps.app.goo.gl/uof8z2L8Yu5VcW9c8' and s['role']=='owner_designated_first_terrestrial_construction_research_site'
assert all(s[k] is None for k in ('latitude','longitude','parcel_id','land_rights','build_permission','supernatural_or_peace_efficacy')) and s['measured_m2_indicators']==0 and not s['actual_construction_authorized']
assert d['scriptural_site_crosswalk']['canon']==dict(books=5,chapters=94,changed=False) and d['scriptural_site_crosswalk']['owner_site_name']==s['site_name_th']
q=d['participation'];assert F(q['public_source']['conditional_complete_intervention_attendance'])==F(70,92) and q['synthetic']['actual_KC_capacity'] is None
print('R72 26 exact scope checks passed')
