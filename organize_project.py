#!/usr/bin/env python3
"""Organize the project by feature.

Preview:
    python3 organize_project.py
Apply:
    python3 organize_project.py --apply
"""
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent
MODEL_SCRIPT_NAMES = {
    'add_axis_visuals.py', 'add_base_axes.py', 'add_controls.py',
    'build_cart.py', 'combine_body.py', 'combine_wheels.py',
    'fix_axis_control.py', 'fix_axis_position.py',
    'fix_axis_render_colors.py', 'fix_axis_scaling_consistency.py',
    'fix_front_right.py', 'force_silver_material.py',
    'match_base_axes.py', 'match_base_thickness.py',
    'replace_wheels.py', 'set_property_ranges.py', 'silver_wrap.py',
    'finalize_controls_and_groups.py', 'inspect.py', 'inspect_structure.py',
}


def classify(path):
    suffix = path.suffix.lower()
    name = path.name.lower()
    if suffix in {'.blend', '.fbx', '.obj', '.stl', '.dae', '.glb', '.gltf'}:
        return 'assets/modeling'
    if suffix in {'.blend1', '.blend2'}:
        return 'backups'
    if suffix == '.py':
        if name in MODEL_SCRIPT_NAMES:
            return 'modeling/scripts'
        if any(x in name for x in ('render', 'video')):
            return 'video/rendering'
        if any(x in name for x in ('camera', 'shoot', 'capture')):
            return 'video/shooting'
        if any(x in name for x in ('final', 'compose', 'edit')):
            return 'video/finalization'
        return 'scripts/misc'
    return None


def main():
    apply = '--apply' in sys.argv
    moves = []
    for path in ROOT.iterdir():
        if not path.is_file() or path.name == Path(__file__).name:
            continue
        folder = classify(path)
        if folder:
            target = ROOT / folder / path.name
            moves.append((path, target))

    for source, target in moves:
        print(f'{source.name} -> {target.relative_to(ROOT)}')
    if not moves:
        print('No files need organizing.')
    elif not apply:
        print('Preview only. Re-run with --apply to move files.')
    else:
        for source, target in moves:
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                raise FileExistsError(f'Refusing to overwrite: {target}')
            shutil.move(str(source), str(target))
        print(f'Moved {len(moves)} file(s).')


if __name__ == '__main__':
    main()
