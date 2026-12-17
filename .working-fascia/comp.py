from pathlib import Path
import json
for q in Path('.').glob('*/result.json'):
 j=json.loads(q.read_text())
 if j['return_code']!=0:print(q,j['error_string']); continue
 if "sliced_plates" not in j:continue
 k=j['sliced_plates'][0]
 print(q, k['filament_change_times'],round(k['total_predication']/60,1),'min', round(sum(t['total_used_g'] for t in k['filaments']),1),'g',k['warning_message'], k['feature_type_times'].get('Support'))
