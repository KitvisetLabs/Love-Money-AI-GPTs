import json,pathlib,re
root=pathlib.Path(__file__).parent
d=json.loads((root/'cross_project_integration_r204.json').read_text()); A=json.loads((root/'core_research_round_r204.json').read_text()); B=json.loads((root/'special_research_round_r204.json').read_text())
assert d['round']=='R204' and A==d['core_queue'] and B==d['special_queue'] and len(A['tracks'])==11 and len(B['tracks'])==5 and A['all_primary'] and B['all_primary']
assert len(d['pins'])==120 and len({x['repo'] for x in d['pins']})==11 and all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
def keys(q): return {(p['repo'],p['path'],p['blob']) for x in q['tracks'] for p in x['source_pins']}
assert not (keys(A)&keys(B)) and all(x['accepted_endpoint'] is None for x in A['tracks']+B['tracks'])
assert len(d['independent_arithmetic'])==12 and all(x['actual']==x['expected'] for x in d['independent_arithmetic'])
s=d['scm']; r=s['actual_host']['rows']; assert len(r)==1120 and sum(x['result']=='accepted' for x in r)==64 and s['objective']['independentMeasurementCount']==0 and not s['actual_host']['actual_sensing'] and not s['actual_host']['actual_communication']
assert s['additional_counter_skew']['independent']['observations']==5440 and s['historical_extra_target_record']['pin']['blob']=='7b6766ddf36e3634f045858b7f1e2fd12f4c3046'
assert d['navigation']['actual_ci_tests']==3596 and d['navigation']['packets']==1203 and [x['partition'] for x in d['water']['packets']]==['original_machine']*4+['special_applied_agriculture']*2 and all(x['accepted'] is None for x in d['water']['packets'])
assert d['model']['observed']['models']==364 and not d['model']['authorization'] and d['dataset']['screened']==74 and d['dataset']['prior_release_blobs_preserved']==25 and not d['dataset']['raw_publication']
p=d['lmh_peace_finance'];assert p['actual'] is None and p['empirical_peace_effect'] is None and p['synthetic_outcomes']['actual_approval'] is None and p['recipient_access']['actual_finance'] is None and p['recipient_access']['actual_peace_effect'] is None and len(A['tracks'][-1]['sublanes'])==3
assert d['original_uq_host']['accepted']==525 and not d['original_uq_host']['comparison_validated']
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
assert d['kit_initial_failed_r173']['job']==164083589535 and d['kit_initial_failed_r173']['corrected_job']==164084180893 and d['kit_initial_failed_r173']['provenance']['blob']=='cc20d524d967cba59e4cadb687c6b1f519fe26e4'
assert d['r180_lkl_inflection_correction']['failed_run']==53005007965 and d['r180_lkl_inflection_correction']['corrected']['blob']=='b371144568ae55fe6c50a9d5d0a5fd834ecd09cf'
assert d['r181_lmh_helper_correction']['failed_job']==164123878896 and d['r181_lmh_helper_correction']['corrected']['blob']=='d5554e78981603c590dccb216ce56b2e6b407ad7'
assert d['scm']['prior_R180_full_scope']['rows']==1056
assert d['scm']['prior_R199_focused_scope']['rows']==800 and d['scm']['prior_R199_focused_scope']['pin']['blob']=='491f7601f07ff0f3ecc84268ce36b5f673560598'
assert d['scm']['prior_R198_focused_scope']['rows']==736 and d['scm']['prior_R198_focused_scope']['pin']['blob']=='c228d11441cc98d7f6fe8fb64e0cdff508091ad3'
assert d['scm']['prior_R197_focused_scope']['rows']==672 and d['scm']['prior_R197_focused_scope']['pin']['blob']=='65c676b67067d5f0a816aaefe87dae10ac1082cc'
assert d['concurrent_preserved_r198']['pin']['blob']=='24c42f1505022075a555b460d6e94666247bd14a'
assert d['scm']['prior_R196_focused_scope']['rows']==608 and d['scm']['prior_R196_focused_scope']['pin']['blob']=='b68d615f98a7594f87b7654960e1927fe7e24574'
assert d['scm']['prior_R195_focused_scope']['rows']==1056 and d['scm']['prior_R195_focused_scope']['pin']['blob']=='071b679cb0087b5ac17d7420154d6d3fc9b7a069'
assert d['scm']['prior_R194_focused_scope']['rows']==992 and d['scm']['prior_R194_focused_scope']['pin']['blob']=='beb2153e3ec7eaf51a132c8a5569db76e3020d80'
assert d['scm']['prior_R193_focused_scope']['rows']==928 and d['scm']['prior_R193_focused_scope']['pin']['blob']=='ae9436b06ce8f43c3d2a6805a6617e7274bc0ea2'
assert d['scm']['prior_R192_focused_scope']['rows']==864 and d['scm']['prior_R192_focused_scope']['pin']['blob']=='5f9676936cc617def211d0d47382176d8466a642'
assert d['concurrent_preserved_r193']['pin']['blob']=='cf06a5bd273780ada4eb7949f05c9b08fc2316bd'
assert d['scm']['prior_R191_focused_scope']['rows']==800 and d['scm']['prior_R191_focused_scope']['pin']['blob']=='9ffa1101b5f310dc093ae4bd092394879ba0eb75'
assert d['r192_kirasamutranon_rights_correction']['license']=='CC BY-NC-ND 4.0' and d['r192_kirasamutranon_rights_correction']['old']['blob']=='d026d171569ac8037ff9973e5fed08d65c73804e'
assert d['scm']['prior_R190_focused_scope']['rows']==736 and d['scm']['prior_R190_focused_scope']['pin']['blob']=='c5ec183caabf462019e476859a5ae71b1380ec51'
assert d['r191_uq_checkout_correction']['failed_run']==53020372483 and d['r191_uq_checkout_correction']['corrected_run']==53020476800 and not d['r191_uq_checkout_correction']['initial_experiments_ran'] and all(d['r191_uq_checkout_correction']['raw_logs_exact'])
assert d['r191_uq_checkout_correction']['old_scm']['blob']==d['r191_uq_checkout_correction']['corrected_scm']['blob'] and d['r191_uq_checkout_correction']['old_w41']['blob']==d['r191_uq_checkout_correction']['corrected_w41']['blob']
assert d['scm']['prior_R189_focused_scope']['rows']==672 and d['scm']['prior_R189_focused_scope']['pin']['blob']=='8e3caffb7bf07cb95d12e2ae04f3e73c7c0e6a0b'
assert d['scm']['prior_R187_focused_scope']['rows']==1056 and d['scm']['prior_R187_focused_scope']['pin']['blob']=='346ce4894e0eb19275cad2a7b222346d4414187b'
assert d['r188_okamoto_rights_correction']['license']=='CC BY-NC-ND 4.0' and d['r188_okamoto_rights_correction']['old']['blob']=='84d649c81a4f4edba73fd6e55a550f51ed7cb4ca'
assert d['concurrent_preserved_r186']['pin']['blob']=='dbf491d486318d706646231475745eb687c34694'
assert d['r184_lmh_filename_correction']['failed_job']==164139098317 and d['r184_lmh_filename_correction']['old_code']['blob']==d['r184_lmh_filename_correction']['corrected_code']['blob']=='861d2c655bfb516be6b11e3a9c367ffc32879240' and d['r184_lmh_filename_correction']['old_test']['blob']=='80701dfc7d5ab4a9b44f6ad4fffa79d43502ac14' and d['r184_lmh_filename_correction']['corrected_test']['blob']=='2a7e065edf253807c2ad994965e72731aa30800f'
assert d['r169_public_poi_correction']['source_ledger_preserved'] and d['r169_public_poi_correction']['failed_runs']==[52988897121,52988936662]
assert d['r196_lm_decimal_correction']['initial_run']==53027298568 and d['r196_lm_decimal_correction']['initial_job']==164194872509 and d['r196_lm_decimal_correction']['guard_preserved'] and d['r196_lm_decimal_correction']['old']['blob']=='e48daf99153b828156c6218e627ff625f7589ddc' and d['r196_lm_decimal_correction']['corrected']['blob']=='2c520723a9d6539eb9788b77936d8eff7696faaf' and d['r196_lm_decimal_correction']['unchanged_source']['blob']=='e6ada32bf5ba7999843cb7f5015c7952ccae9169'
assert d['scm']['prior_R200_focused_scope']['rows']==864 and d['scm']['prior_R200_focused_scope']['pin']['blob']=='a7788e5e279fabda03f43a61e70b88a99b481806'
assert all(x['exact'] and x['previous']==x['restored'] for x in d['r201_source_archive_corrections']['restored_exact'])
assert d['r201_source_archive_corrections']['old_archive_selected_historical_rows']==33 and d['r201_source_archive_corrections']['new_dedicated_rows']==49
assert d['scm']['prior_R201_focused_scope']['rows']==928 and d['scm']['prior_R201_focused_scope']['pin']['blob']=='d7472bbed4cf5e5101c18d0609eba81c4dbc0603'
c=d['r202_lmh_parent_blob_correction']; assert c['failed_run']==53036524678 and c['failed_job']==164225416677 and c['corrected_run']==53036848455 and c['corrected_success'] and c['guard_preserved'] and c['source_pin_only']
assert c['old_fixture']['blob']=='7a1c0ef35211b7029016c1f6ee5707dbd9b2baa1' and c['corrected_fixture']['blob']=='34e83d9a41cf490a0ecc6584c256e772845638d1' and c['verified_parent']['blob']=='37b1c0f7d6b27ab63bbf8b9f9dece73848c8c253' and c['unchanged_verifier']['blob']=='706c982bd8126e3650ff1565fe8512d0ed5020f4'
assert d['r202_kit_provenance']['unique_classes'] and all(d['r202_kit_provenance']['actual_body_exact'])
assert d['scm']['prior_R202_focused_scope']['rows']==992 and d['scm']['prior_R202_focused_scope']['pin']['blob']=='18a3470052af0b88bb679416739861a5b4bff694'
assert d['r203_kit_provenance']['unique_classes'] and all(d['r203_kit_provenance']['actual_body_exact'])
assert d['concurrent_preserved_r203']['pin']['blob']=='0dbd732ea61817ab78e800047abab0ef01a56cba'
assert d['scm']['prior_R203_focused_scope']['rows']==1056 and d['scm']['prior_R203_focused_scope']['pin']['blob']=='51f4c9c62869f57f75e3a927777b84c861ce5d47'
assert d['r204_kit_provenance']['unique_classes'] and all(d['r204_kit_provenance']['actual_body_exact'])
print('R204 A/B independent, finite identity controls, Thai annual/Q4 vintage and visual numeral controls, focused count lineage, independent conflict review and corrections; no empirical claim')
