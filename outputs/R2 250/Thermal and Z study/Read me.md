# Y120 thermal visibility and Z feedback

Open **Sightlines.html** for the camera, three-scale inclinometer and belt checks. Open **Scales.html** for the 3D placement study. Both run locally. The first page also explains the sampling, physical assumptions and clearance limits. The second requires a WebGL 2 browser with gzip decompression support.

**Scale locations - level.step** is a 12-solid layout in printer coordinates at zero tilt and zero lift. It includes only the proposed instrumentation. The backing contacts the posts. The small tabs touch the forks. Reader gap, cable exit, mounting hardware, clearances, end zones and bracket stiffness need real-part checks before fabrication. Keep the rear panel and use the right side of its centre post, below the upper brace. Do not install the old rear location behind the panel. This layout supersedes the scale positions in the earlier standalone sensor mockup.

All twelve solids reimported as valid and the level position cleared the local 249-solid lift in a solid intersection check. Vertical envelopes were checked against the local frame, cameras, selected light and cable housing references, and optional frame IMU. The smallest nominal reader-to-fixed clearance was 2 mm to the front-left IMU support. This excludes the head-to-tape working gap. The teal tabs represent occupied space only. The adhesive and fastener stack, reader geometry, practical cable routing and thermal effects are unverified.

**Visibility.csv** contains 3,042 optical cases. XY are sampling locations only. Coordinates are in mm, angles in degrees, percentages are fractions of target area. Original and offset lenses are 205 mm above the frame. Lower 60 and Lower 110 refer to reductions relative to the original height. Front low is 100 mm forward and 60 mm lower. At rail is a hypothetical optical baseline. The 100 mm target is the flat top of a 100 mm cube. There are no measured temperatures or machine commands here.

**Thermal sightlines.png** shows empty first-layer target coverage with the CPAP geometry. The colour key identifies occluding hardware. A nominal 57° horizontal field of view, square pixels and an ideal perspective projection were assumed. The nozzle-point visibility test used a fixed first-layer point directly below the nozzle for each of the 25 head positions. No overhead view cleared it.

No changes to the live Onshape document or machine settings.
