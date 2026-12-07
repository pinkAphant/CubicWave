"""Render WO-C12-015 source-assembly evidence with Blender Workbench."""
import importlib.util
from pathlib import Path
import sys

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "delivery" / "beach-stairs"
sys.path.insert(0, str(ROOT / "sand3d"))
sys.path.insert(0, str(ROOT / "sand3d" / "programs"))
import sand3d as s3d


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "sand3d" / "programs" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def render(name, location, target, lens):
    data = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(cam)
    cam.location = location
    cam.rotation_euler = (Vector(target) - cam.location).to_track_quat("-Z", "Y").to_euler()
    data.lens = lens
    data.clip_start = 5
    data.clip_end = 100000
    scene = bpy.context.scene
    scene.camera = cam
    scene.render.filepath = str(OUT / f"{name}.png")
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam, do_unlink=True)
    bpy.data.cameras.remove(data)
    print(f"rendered {name}.png")


def main():
    s3d.empty_scene()
    load("c12_stone_stair_hill_assembly").build()
    bpy.context.view_layer.update()
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "MATERIAL"
    scene.display.shading.show_shadows = True
    scene.display.shading.show_cavity = True
    scene.display.shading.cavity_type = "BOTH"
    scene.display.shading.show_object_outline = False
    scene.display.shading.background_type = "VIEWPORT"
    scene.display.shading.background_color = (0.15, 0.20, 0.24)
    scene.render.resolution_x = 1200
    scene.render.resolution_y = 900
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"

    render("switchback", (13500, -16500, 12500), (1500, 1400, 2900), 48)
    render("rail_closeup", (-6500, -3000, 4200), (-500, 500, 2200), 55)
    render("footing_closeup", (7800, 9300, 4800), (1500, 4500, 2200), 58)


if __name__ == "__main__":
    main()
