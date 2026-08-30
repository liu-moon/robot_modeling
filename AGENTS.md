# Project Instructions

## File version policy

After each completed modeling, rendering, or video-generation change:

- Keep only the newest generated Blender file for each feature.
- Keep only the newest generated video for each feature.
- Remove obsolete intermediate Blender versions, old videos, temporary test renders, and render frame sequences after the final video is verified.
- Preserve original source assets, including `Cybertruck.blend` and `robomaster_ep.blend`, unless the user explicitly requests their removal.
- Do not delete the current output until the replacement has been successfully saved or rendered.
- When multiple outputs remain necessary, use clear names such as `latest.blend` or `latest.mp4` and document their purpose.

## Video validation

For new videos, render and inspect representative keyframes before rendering the full animation. Check the opening frame, each major transition, the midpoint, and the final frame. Only remove previous outputs after the replacement passes these checks.

## Organization

Use feature-based directories:

- `assets/modeling/` for source and current Blender assets
- `modeling/scripts/` for modeling scripts
- `video/shooting/` for camera and animation setup scripts
- `video/rendering/` for render scripts
- `video/finalization/` for encoding and post-processing scripts
- `video/renders/` for the newest reviewed video output
- `.agents/skills/` for project skills

Use plain ASCII text in scripts, names, and documentation.
