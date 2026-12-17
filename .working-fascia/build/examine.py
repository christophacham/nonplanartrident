import json, zipfile
f=json.load(open('testbed/result.json'))['sliced_plates'][0]
print(f['total_predication']/3600,f['filament_change_times'],f['filaments'],f['warning_message'])
z=zipfile.ZipFile('testbed/studio.3mf')
d=json.loads(z.read('Metadata/project_settings.config'))
for s in ('printer_model','layer_height','enable_support','support_type','support_on_build_plate_only','prime_tower_width','brim_width','wall_loops','sparse_infill_density'):print(s,d.get(s))
print(z.namelist()[:14])
