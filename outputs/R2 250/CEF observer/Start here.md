# Trident cameras · Streaming and read-only observation

Use one Linux capture host on the wired network. C is the upper rear-left view, E the low front-left view and F the front-right overview. The EZON toolhead camera is separate from this frame-camera example. Connect the three USB cameras to the host. Run go2rtc as the only production reader of the three devices. Use its local streams for display, detection and event capture. Keep Klipper on its existing host. The example works without access to the printer.

## 1 / Commission the USB cameras

Install Python 3.10 or newer, FFmpeg, usbutils, v4l-utils and [go2rtc](https://github.com/AlexxIT/go2rtc/releases). Run as an unprivileged user who has access to the video devices. Start in the folder containing these files. Connect one camera at a time and run the listing after each change.

```bash
python3 commission.py list
cp -n ports.example.txt ports.txt
```

Edit ports.txt with the actual capture paths and modes. Prefer /dev/v4l/by-path/...-video-index0 and label the physical ports. If a camera has multiple nodes, verify the node actually supports MJPG. The example USB node numbers and frame rates are placeholders. Start at a supported 720p setting for all three, then try 1080p on C. Do not assume simultaneous 4K. With all other camera readers stopped, run these capture checks.

```bash
python3 commission.py test ports.txt --seconds 60
python3 commission.py test ports.txt --seconds 3600
```

The test uses FFmpeg to copy frames to a null sink. Review the frame counts and warnings, USB resets, temperatures and visual quality during a representative print before relying on the feeds. If there is a bottleneck, lower resolution or FPS, separate cameras across independent USB controllers, or put some on another host. A powered hub can address power limits but shares an uplink. If no usable MJPEG mode exists this example needs adapting.

## 2 / Serve the views

```bash
python3 make_config.py ports.txt --h264 software > go2rtc.yaml
go2rtc -config go2rtc.yaml
```

Use a new file or merge carefully with an existing configuration. The example binds the relay to the local machine only. Omitting --h264 keeps just MJPEG for the simplest bench setup. The optional --h264 vaapi profile requires working Linux video acceleration and render-device permissions. Check CPU and GPU load while all desired clients are connected. Web streams start on demand. The relay pulls each compressed camera source once, then uses FFmpeg to produce the optional H.264 streams.

| Viewer | Example for C |
|---|---|
| Local browser | http://127.0.0.1:1984/ and select cam_c_web with MSE, or cam_c with MJPEG |
| MJPEG dashboard | http://127.0.0.1:1984/api/stream.mjpeg?src=cam_c |
| JPEG still | http://127.0.0.1:1984/api/frame.jpeg?src=cam_c |
| H.264 for a detector, NVR or VLC | rtsp://127.0.0.1:8554/cam_c_web |

Substitute cam_e or cam_f as appropriate. The _web suffix applies only to H.264. When an NVR runs in a different container, its own loopback is not the camera host. Use a private network with appropriate access controls. Avoid a second go2rtc instance trying to open the same USB device.

A trusted operator can view the local interface over LAN or a VPN by forwarding the loopback port from a workstation using SSH. Replace the user and machine name.

```bash
ssh -N -L 1984:127.0.0.1:1984 user@camera-host
```

Open the local browser URLs above on that workstation. MSE and MJPEG can use this HTTP tunnel. A simple HTTP tunnel does not carry WebRTC media. For a low-latency web application, provide authenticated signalling and reachable WebRTC ICE candidates, or use MSE over an authenticated HTTPS gateway. For viewers who should not have admin rights, expose only specific read-only streams through that gateway. Never publish the raw go2rtc control API, Moonraker, SSH forwards or unauthenticated RTSP directly to the internet. Give the vision process images and selected telemetry only.

## 3 / Collect an observation

Run locally alongside go2rtc. Capture once for a quick test, then try a sequence.

```bash
python3 observe.py --count 1
python3 observe.py --count 3 --interval 2
```

To add telemetry from a separate printer host, use a private tunnel in another terminal on the camera host. If Moonraker is local, use its actual local port instead.

```bash
ssh -N -L 17125:127.0.0.1:7125 user@klipper-host
```

```bash
python3 observe.py --moonraker-port 17125 --count 3 --interval 2
```

When required, supply MOONRAKER_API_KEY via a local secret manager. The collector only issues GET requests to loopback. It never forwards the key to the cameras, follows redirects or writes the key to the report. It has no printer-control actions.

Each run creates a new events directory entry with one JPEG per available station per sample and a manifest.json written last. With all three stations available, the default gives nine images across roughly four seconds. It timestamps HTTP requests and responses. These are not synchronized exposure timestamps. The optional telemetry includes print state, layer information when provided, requested motion, extrusion velocity, temperatures and progress. Klipper's motion_report is a command estimate. Real positions and tilt require calibrated measurements. Files remain local until separately shared. Use a retention policy if collecting many events.

Check complete and per-view errors. Exit code 1 means a requested capture or telemetry query failed. A repeated hash can indicate either an unchanged scene or a frozen feed. The script only checks JPEG framing, so consumers should decode images and check age and quality. Missing or blocked views should result in an uncertain observation.

## 4 / Add detection and a vision model

A first detector can read one persistent stream per view and sample about 2–5 frames/s. Start by detecting camera problems, then collect examples of good and bad printing, including tilts, travel, purge and tool changes. Use print-level splits when evaluating a learned model. Train custom classes for spaghetti, a detached part and nozzle buildup. Consider segmentation for edge lift. Compare predicted versus observed print silhouettes only after camera and bed-pose calibration. The three low cameras cannot verify the entire top.

For a suspected event, keep a short rolling buffer of pre-event images in the detector. Invoke observe.py for the frames after the trigger. This starter captures only when invoked. It does not run a trained model or maintain the rolling buffer. Use the manifest to assemble a time-ordered request for an image-capable model. Add one earlier known-good reference if available. Send a nozzle crop and the other perspectives for context. An example instruction is below.

> Compare the labelled views in time order. Identify only visible changes. Separate likely print failure from normal travel, occlusion and bed tilt. Report the issue, affected camera and timestamp, supporting evidence, uncertainty and the most useful next check. If the view is inadequate, say unknown. Do not issue printer commands.

Begin with alerts for human review. Log false positives per print hour, missed failures and alert delay. Do not use a language model as a safety interlock. No remote service, model or printer was connected by this package.

## Validation and references

The three-camera example uses placeholder paths. Test each physical device and check all three together before relying on the feeds. No current printer, host or firmware settings have been changed.

[go2rtc V4L2](https://go2rtc.org/internal/v4l2/) · [FFmpeg restreams](https://go2rtc.org/internal/ffmpeg/) · [JPEG API](https://go2rtc.org/internal/mjpeg/) · [API access](https://go2rtc.org/internal/api/) · [Moonraker status queries](https://moonraker.readthedocs.io/en/latest/external_api/printer/) · [Klipper status](https://www.klipper3d.org/Status_Reference.html#motion_report)
