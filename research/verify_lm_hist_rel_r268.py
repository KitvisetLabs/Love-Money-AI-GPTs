import json,pathlib,math
p=pathlib.Path(__file__).parent; d=json.loads((p/'datasets/LM-HIST-REL-R268.json').read_text());t=d['table'];r=t['rows'];t2=t['table2_nongrant']['rows'];c=t['coverage'];x=t['derived']
assert all(math.isclose(a[1],sum(a[2:]),abs_tol=.000001) for a in r+t2)
assert [round(a[1]-r[i+1][2]-r[i+1][3],2) for i,a in enumerate(t2)]==[-.01,0,69.99]
assert [round(a-b,2) for a,b in zip(r[2][1:],t['target_2551'])]==[43335.42,24294.98,19040.44,0]
assert round(r[2][1]-r[1][1],2)==62651.27 and round(r[3][2]+r[3][3]+c['sample_grant'],2)==149302 and round(c['national_grant']-c['sample_grant'],2)==120984.95
assert r[3][4]-r[2][4]==15217 and r[2][4]-r[1][4]==8466
assert math.isclose(c['sample']/c['population'],x['sample_population_fraction']) and math.isclose(c['sample_grant']/c['national_grant'],x['sample_grant_fraction'])
assert sum(c['municipal_subtypes_2550'])-c['municipal_total_2550_printed']==116 and sum(c['fy2551_sample_subtypes'])-c['fy2551_sample_municipal_printed']==137
assert all(v is None for v in t['limits'].values())
a=json.loads((p.parent/'datasets/chatgpt-context-summary/coverage-audit-r191.json').read_text());assert a['releases']==25 and a['combined_records']==74 and a['new_records']==0 and not a['complete_account_export']
print('R268 historical sample scope, target vs report components and printed residuals; no national actual claim')
