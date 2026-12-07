"""Render WO-C12-013 source-assembly evidence with Blender Workbench."""
import importlib.util
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "delivery" / "igloo"
sys.path.insert(0, str(ROOT / "sand3d"))
sys.path.insert(0, str(ROOT / "sand3d" / "programs"))
import sand3d as s3d


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "sand3d" / "programs" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def camera(name, location, target, lens=45):
    data = bpy.data.cameras.new(name)
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()
    data.lens = lens
    data.clip_start = 5
    data.clip_end = 100000
    bpy.context.scene.camera = obj
    return obj


def render(name, location, target, lens=45):
    cam = camera(name, location, target, lens)
    scene = bpy.context.scene
    scene.render.filepath = str(OUT / f"{name}.png")
    bpy.ops.render.render(write_still=True)
    data = cam.data
    bpy.data.objects.remove(cam, do_unlink=True)
    bpy.data.cameras.remove(data)
    print(f"rendered {name}.png")


def main():
    s3d.empty_scene()
    assembly = load("c12_igloo_9m")
    obj = assembly.build()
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
    scene.display.shading.background_color = (0.12, 0.17, 0.22)
    scene.render.resolution_x = 1200
    scene.render.resolution_y = 900
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"

    render("exterior", (12500, -15500, 10500), (500, -1800, 2200), 48)
    s3d.pose(obj, 95, joint="inner_door_hinge")
    bpy.context.view_layer.update()
    render("interior", (900, -2600, 1650), (-200, 1000, 1050), 20)
    theta = math.radians(assembly.ENTRY_ANGLE_DEG)
    radial = Vector((math.cos(theta), math.sin(theta), 0))
    target = radial * assembly.DOOR_RADIAL_MM + Vector((0, 0, 1150))
    location = radial * 8500 + Vector((0, 0, 1850))
    render("door_open", location, target, 58)


if __name__ == "__main__":
    main()
