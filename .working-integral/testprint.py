from pathlib import Path
p=Path('slicing.py')
s=p.read_text()
s=s.replace("140+60*j","109+122*j")
s=s.replace(" d.update({'enable_support':'0'",""" d.update({'enable_support':'1','support_on_build_plate_only':'1','support_threshold_angle':'32','support_type':'normal(auto)','support_style':'snug','support_top_z_distance':'0.20','support_bottom_z_distance':'0.2','support_interface_spacing':'0.35','support_object_xy_distance':'0.38','support_interface_top_layers':'3','support_base_pattern_spacing':'2.3','sparse_infill_density':'18%','sparse_infill_pattern':'gyroid'""")
p=Path('sups.py');p.write_text(s)
