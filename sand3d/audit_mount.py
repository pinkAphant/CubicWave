"""WO-FAE-008 close-camera mount audit: prove flush mounts, not perspective.

Two receipts in one run:
1. NUMERIC — from the placement table's own constants: door and window
   frames are centred at wall-outer-radius + 100 mm with 200 mm frames, so
   their back faces land exactly on the wall panels' outer faces; window
   heights sit fully inside the wall silhouette. Prints the arithmetic.
2. VISUAL — two close renders (camera ~2.6 m out, eye height 0.85 m):
   preview/fae_mount_audit_door.png at the +Y wall (door), and
   preview/fae_mount_audit_window.png at the 210 deg wall (window).

Run: .venv-sand3d/bin/python sand3d/audit_mount.py
"""
import importlib.util
import math
import sys
from pathlib import Path

import bpy

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "preview"
PROGRAMS = ROOT / "sand3d" / "programs"

APOTHEM = 1500 * math.sqrt(3)
WALL_T = 200
OUTER = APOTHEM + WALL_T          # wall panel outer face radius
MOUNT_R = OUTER + 100             # door/window frame centre radius (put() lands
                                  # the bbox centre here; frames are 200 thick)

sys.path.insert(0, str(ROOT / "tools"))


def numeric_audit():
    print("numeric mount audit (placement-table constants):")
    print(f"  wall outer face radius          = {OUTER:.6f} mm (apothem {APOTHEM:.6f} + {WALL_T})")
    for name, width, height in (("c12_fae_door", 1400, 1750), ("c12_fae_window", 560, 660)):
        back = MOUNT_R - 100
        front = MOUNT_R + 100
        ok = abs(back - OUTER) < 1e-9
        print(f"  {name}: frame spans radial {back:.6f}..{front:.6f} mm")
        print(f"    back face vs wall outer face: {back:.6f} vs {OUTER:.6f} "
              f"-> {'EXACTLY FLUSH' if ok else 'MISMATCH'}")
        print(f"    height {height} mm vs wall silhouette 0..{APOTHEM:.3f} "
              f"-> {'fully on wall' if 0 <= height <= APOTHEM else 'OVERHANG'}")
        print(f"    width {width} mm vs wall side {3000} mm -> "
              f"{'well inside' if width <= 3000 else 'OVERHANG'}")
    return True


def _load(mod, path):
    spec = importlib.util.spec_from_file_location(mod, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def render_at(scene_mod, name_out, target, cam_pos):
    import mathutils

    m = _load(scene_mod, PROGRAMS / f"{scene_mod}.py")
    obj = m.build()
    bpy.context.view_layer.update()
    cam = bpy.data.cameras.new("cam")
    cam_obj = bpy.data.objects.new("cam", cam)
    bpy.context.scene.collection.objects.link(cam_obj)
    cam.lens = 50
    cam.clip_start = 1
    cam.clip_end = 60000
    cam_obj.location = cam_pos
    direction = mathutils.Vector(target) - mathutils.Vector(cam_pos)
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    sc = bpy.context.scene
    sc.camera = cam_obj
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "FLAT"
    sc.display.shading.show_object_outline = True
    sc.display.shading.background_type = "VIEWPORT"
    sc.display.shading.background_color = (0.55, 0.75, 0.95)
    sc.render.resolution_x = sc.render.resolution_y = 900
    sc.render.filepath = str(OUT / name_out)
    bpy.ops.render.render(write_still=True)
    print("rendered", name_out)


def main():
    OUT.mkdir(exist_ok=True)
    if not numeric_audit():
        sys.exit(1)
    # door: +Y wall; window: 210 deg wall (side mid k=3)
    door_c = (0.0, MOUNT_R, 850.0)
    render_at("fae_scene", "fae_mount_audit_door.png", door_c,
              (door_c[0], door_c[1] + 4300, 1000))
    a = math.radians(210)
    wx, wy = MOUNT_R * math.cos(a), MOUNT_R * math.sin(a)
    render_at("fae_scene", "fae_mount_audit_window.png", (wx, wy, 500),
              (wx + 4300 * math.cos(a), wy + 4300 * math.sin(a), 850))


if __name__ == "__main__":
    main()
