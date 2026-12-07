"""Render preview PNGs from the programs themselves (bpy workbench, no DCC).

Run:  .venv-sand3d/bin/python sand3d/render_previews.py [module ...]
Camera frames the true world-space bbox of every mesh in the scene (bpy's own
units — no mm/m guessing); flat workbench light keeps the PS2 read.
"""
import importlib.util
import math
import sys
from pathlib import Path

import bpy
import sand3d as s3d

ROOT = Path(__file__).resolve().parent.parent
PROGRAMS = ROOT / "sand3d" / "programs"
if str(PROGRAMS) not in sys.path:
    sys.path.insert(0, str(PROGRAMS))
OUT = ROOT / "preview"
OUT.mkdir(exist_ok=True)

HEROES = ["facade_deco", "facade_shopfront", "tower_corner", "wall_battlement",
          "window_casement", "skirt_stone", "door_hinged_single", "gate_portcullis"]


def world_bounds():
    pts = []
    for ob in bpy.data.objects:
        if ob.type != "MESH":
            continue
        for c in ob.bound_box:
            pts.append(ob.matrix_world @ mathutils.Vector(c))
    lo = mathutils.Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = mathutils.Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi


def render(mod, name_out, az=35, el=18):
    spec = importlib.util.spec_from_file_location(
        mod, ROOT / "sand3d" / "programs" / f"{mod}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    s3d.at(m.build(), z=0)
    bpy.context.view_layer.update()
    lo, hi = world_bounds()
    c = (lo + hi) / 2
    d = max(hi - lo)
    # Keep wide multi-building assemblies inside the square proof frame.
    r = d * 2.4
    cam = bpy.data.cameras.new("cam")
    cam_obj = bpy.data.objects.new("cam", cam)
    bpy.context.scene.collection.objects.link(cam_obj)
    cam.lens = 50
    cam.clip_start = d / 1000
    cam.clip_end = d * 10  # defaults clip at 1000 units; the kit lives at mm scale
    cam_obj.location = (
        c.x + r * math.cos(math.radians(el)) * math.sin(math.radians(az)),
        c.y - r * math.cos(math.radians(el)) * math.cos(math.radians(az)),
        c.z + r * math.sin(math.radians(el)))
    direction = c - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    sc = bpy.context.scene
    sc.camera = cam_obj
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "FLAT"
    sc.display.shading.show_object_outline = True
    sc.render.resolution_x = sc.render.resolution_y = 900
    sc.display.shading.background_type = "VIEWPORT"
    if globals().get("DAYLIGHT"):
        sc.display.shading.background_color = (0.55, 0.75, 0.95)  # flat clear sky
    else:
        sc.display.shading.background_color = (0.09, 0.09, 0.11)
    sc.render.filepath = str(OUT / name_out)
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam_obj, do_unlink=True)
    bpy.data.cameras.remove(cam)
    print("rendered", name_out)


def main():
    import mathutils  # noqa: F401  (bpy ships it; global for helpers)
    globals()["mathutils"] = mathutils
    args = list(sys.argv[1:])
    globals()["DAYLIGHT"] = "--day" in args
    args = [a for a in args if a != "--day"]
    az, el = 35, 18
    if "--cam" in args:
        i = args.index("--cam")
        az, el = float(args[i + 1]), float(args[i + 2])
        args = args[:i] + args[i + 3:]
    mods = args or HEROES
    for i, mod in enumerate(mods):
        s3d.empty_scene()
        render(mod, f"s3d_{mod}.png", az=az + 10 * (i % 3), el=el + 8 * (i % 2))


if __name__ == "__main__":
    main()
