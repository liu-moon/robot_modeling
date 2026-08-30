---
name: premium-vehicle-video
description: Build, validate, and render premium Blender vehicle videos. Use for staged vehicle presentations, exploded views, camera orbits, transparency reveals, lighting, keyframe checks, and final MP4 encoding.
---

# Premium vehicle video workflow

1. Open the latest Blender scene from `assets/modeling`.
2. Remove or disable any camera-obstructing baffles, backdrop panels, or helper geometry before animating.
3. Set up premium studio lighting, a dark floor, and a camera that tracks a target empty. Prefer a tracking constraint for orbit shots to avoid Euler interpolation flips.
4. Build the requested timeline in stages. Keep vehicle links and coordinate-frame helpers separate from decorative video geometry.
5. Render representative keyframes before full rendering. At minimum check the first frame, exploded midpoint, reassembled frame, mid-orbit frame, and final frame.
6. Inspect the keyframe images. If the vehicle is absent, blocked, clipped, or black, fix the scene and repeat the checks.
7. Render the full animation to numbered PNG frames, then encode with ffmpeg to H.264 MP4.
8. Keep preview frames in `video/renders/check/` and final frames in `video/renders/<sequence>/`.
9. Save the final Blender scene in `assets/modeling` and the video in `video/renders`.

## Validation checklist

- Vehicle is visible in every checked frame.
- Camera points at the vehicle throughout the orbit.
- No baffle or backdrop occludes the vehicle.
- Exploded parts return to their exact original transforms.
- Opacity and coordinate-axis reveals occur only in the intended stage.
- Axis helpers are render-visible and use red X, green Y, and blue Z.
- ROS link and joint objects are not modified by presentation animation.

## Typical commands

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b scene.blend -o video/renders/check/frame_ -F PNG -f 1
/Applications/Blender.app/Contents/MacOS/Blender -b scene.blend -a
ffmpeg -y -framerate 24 -i video/renders/sequence/frame_%04d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart video/renders/output.mp4
```
