"""Render WO-C12-029 from the serialized composed recipe and shipped GLBs.

Run with Blender --background --python. Each unique GLB is imported once into an
unlinked asset collection, then instanced at its exact recipe pose. Runtime
(x, up, zGround) millimetres map to Blender (x, -zGround, up) metres.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys
import time

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RECIPE = ROOT / "delivery/vertical-city/vertical-city.json"
DEFAULT_ASSETS = ROOT / "out_sand3d"
DEFAULT_OUT = ROOT / "delivery/vertical-city"
VIEWS = {
    "street": {
        "camera": (-85, 75, 105), "target": (-5, 10, 0), "lens": 45, "ortho_scale": 128,
        "filename": "s3d_c12_scene_vertical_city_street.png",
    },
    "lobby": {
        "camera": (18, 1.65, 11.2), "target": (12.5, 1.3, 14.7), "lens": 22,
        "filename": "s3d_c12_scene_vertical_city_lobby.png",
    },
    "guest_room": {
        "camera": (12, 4.85, 26.1), "target": (12, 3.85, 20.7), "lens": 22,
        "filename": "s3d_c12_scene_vertical_city_guest_room.png",
    },
    "elevator": {
        "camera": (-16.5, 3.3, 17.4), "target": (-16.5, 3.2, 13.5), "lens": 24,
        "ortho_scale": 11,
        "filename": "s3d_c12_scene_vertical_city_elevator.png",
    },
    "roof": {
        "camera": (-29, 44, 29), "target": (-18.5, 35.2, 15.5), "lens": 32,
        "filename": "s3d_c12_scene_vertical_city_roof.png",
    },
    "court": {
        "camera": (31, 17, -3), "target": (18, 1.1, -18), "lens": 45,
        "filename": "s3d_c12_scene_vertical_city_court.png",
    },
}


def arguments():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--recipe", default=str(DEFAULT_RECIPE))
    parser.add_argument("--assets", default=str(DEFAULT_ASSETS))
    parser.add_argument("--out-dir", default=str(DEFAULT_OUT))
    parser.add_argument("--views", default=",".join(VIEWS))
    return parser.parse_args(argv)


def exact_float(value):
    return (int(value["a"]) + int(value["b"]) * math.sqrt(3.0)) / (2.0 ** int(value["k"]))


def blender_position(runtime_mm):
    return Vector((
        exact_float(runtime_mm["x"]) / 1000.0,
        -exact_float(runtime_mm["z_ground"]) / 1000.0,
        exact_float(runtime_mm["up"]) / 1000.0,
    ))


def runtime_position(x, up, z_ground):
    return Vector((x, -z_ground, up))


def exact_pose_position(pose):
    values = []
    for component in pose[0]:
        a, b, k = component
        values.append((int(a) + int(b) * math.sqrt(3.0)) / (2.0 ** int(k)))
    return Vector((values[0], -values[2], values[1]))


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def move_to_collection(obj, collection):
    for existing in list(obj.users_collection):
        existing.objects.unlink(obj)
    collection.objects.link(obj)


def import_asset_collections(recipe, asset_root):
    names = sorted({module["glb"] for module in recipe["modules"]} | {f"{lot['assetId']}.glb" for lot in recipe["rciLots"]})
    collections = {}
    records = []
    for filename in names:
        path = asset_root / filename
        if not path.is_file():
            raise FileNotFoundError(path)
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(path), import_pack_images=True)
        imported = set(bpy.data.objects) - before
        collection = bpy.data.collections.new(f"ASSET_{filename[:-4]}")
        collection["sourceGlb"] = str(path)
        for obj in imported:
            move_to_collection(obj, collection)
        collections[filename] = collection
        records.append({
            "glb": filename,
            "importedObjects": len(imported),
            "meshObjects": sum(obj.type == "MESH" for obj in imported),
        })
    return collections, records


def instance_collection(collection, name, location, yaw, parent, metadata):
    obj = bpy.data.objects.new(name, None)
    obj.instance_type = "COLLECTION"
    obj.instance_collection = collection
    obj.location = location
    obj.rotation_mode = "XYZ"
    obj.rotation_euler = (0, 0, int(yaw) * math.pi / 6.0)
    obj.empty_display_size = 0.25
    for key, value in metadata.items():
        obj[key] = value
    parent.objects.link(obj)
    return obj


def assemble_recipe(recipe, collections):
    root = bpy.data.collections.new("VERTICAL_CITY_SERIALIZED_RECIPE")
    bpy.context.scene.collection.children.link(root)
    instances = {}
    for module in recipe["modules"]:
        obj = instance_collection(
            collections[module["glb"]], module["id"], blender_position(module["worldPoseMmExact"]),
            module["worldYaw"], root,
            {"assemblyId": module["assemblyId"], "asset": module["asset"], "role": module["role"], "source": "authored"},
        )
        instances[module["id"]] = obj
    for lot in recipe["rciLots"]:
        filename = f"{lot['assetId']}.glb"
        obj = instance_collection(
            collections[filename], lot["id"], exact_pose_position(lot["pose"]), lot["pose"][1], root,
            {"assemblyId": "rci-infill", "asset": lot["assetId"], "role": "furnished-enterable-rci", "source": "rci"},
        )
        instances[lot["id"]] = obj
    return instances


def material(name, color, roughness=0.8):
    result = bpy.data.materials.new(name)
    result.diffuse_color = (*color, 1)
    result.use_nodes = True
    bsdf = result.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = roughness
    return result


def cube(name, location, dimensions, surface):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dimensions
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(surface)
    obj["presentationOnly"] = True
    return obj


def add_presentation_ground():
    ground = material("PRESENTATION_ground", (0.16, 0.19, 0.18))
    road = material("PRESENTATION_road", (0.055, 0.065, 0.078))
    paving = material("PRESENTATION_paving", (0.34, 0.35, 0.32))
    stripe = material("PRESENTATION_stripe", (0.72, 0.68, 0.48))
    cube("PRESENTATION_ground", (-8, 0, -0.22), (170, 115, 0.35), ground)
    cube("PRESENTATION_main_road", (-12, 0, -0.045), (120, 6, 0.09), road)
    cube("PRESENTATION_north_sidewalk", (-12, -4.5, 0.03), (120, 3, 0.12), paving)
    cube("PRESENTATION_south_sidewalk", (-12, 4.5, 0.03), (120, 3, 0.12), paving)
    for x in range(-69, 48, 9):
        cube(f"PRESENTATION_lane_dash_{x}", (x, 0, 0.008), (4, 0.09, 0.012), stripe)


def add_lighting(scene, view_name, camera_location, target):
    world = bpy.data.worlds.new("Vertical_City_World")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.55, 0.68, 0.84, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.45
    scene.world = world
    sun_data = bpy.data.lights.new("Vertical_City_Sun", "SUN")
    sun_data.energy = 2.2
    sun_data.angle = math.radians(18)
    sun = bpy.data.objects.new("Vertical_City_Sun", sun_data)
    scene.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(25), math.radians(-28), math.radians(-32))
    if view_name in {"lobby", "guest_room", "elevator"}:
        light_data = bpy.data.lights.new(f"{view_name}_interior_area", "AREA")
        light_data.energy = 650 if view_name != "elevator" else 450
        light_data.shape = "DISK"
        light_data.size = 4
        light = bpy.data.objects.new(f"{view_name}_interior_area", light_data)
        scene.collection.objects.link(light)
        light.location = camera_location + Vector((0, 0, 1.2))
        aim(light, target)
        fill_data = bpy.data.lights.new(f"{view_name}_fill", "AREA")
        fill_data.energy = 240
        fill_data.size = 3
        fill = bpy.data.objects.new(f"{view_name}_fill", fill_data)
        scene.collection.objects.link(fill)
        fill.location = target + Vector((0, 0, 2.3))
        aim(fill, target)


def configure_camera(scene, view_name, definition):
    location = runtime_position(*definition["camera"])
    target = runtime_position(*definition["target"])
    camera_data = bpy.data.cameras.new(f"{view_name}_camera")
    camera = bpy.data.objects.new(f"{view_name}_camera", camera_data)
    scene.collection.objects.link(camera)
    camera.location = location
    aim(camera, target)
    camera_data.lens = definition["lens"]
    if "ortho_scale" in definition:
        camera_data.type = "ORTHO"
        camera_data.ortho_scale = definition["ortho_scale"]
    camera_data.clip_start = 0.05
    camera_data.clip_end = 500
    scene.camera = camera
    add_lighting(scene, view_name, location, target)
    return {
        "runtimeCameraM": list(definition["camera"]),
        "runtimeTargetM": list(definition["target"]),
        "blenderLocationM": list(location),
        "blenderTargetM": list(target),
        "lensMm": definition["lens"],
        "rotationEulerRadians": list(camera.rotation_euler),
    }


def main():
    args = arguments()
    recipe_path = Path(args.recipe).resolve()
    asset_root = Path(args.assets).resolve()
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    recipe_bytes = recipe_path.read_bytes()
    recipe = json.loads(recipe_bytes)
    selected = args.views.split(",")
    if any(view not in VIEWS for view in selected):
        raise ValueError(f"Unknown view in {selected}")
    started = time.perf_counter()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    collections, assets = import_asset_collections(recipe, asset_root)
    instances = assemble_recipe(recipe, collections)
    add_presentation_ground()
    scene = bpy.context.scene
    scene.name = "WO_C12_029_Vertical_City"
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1000
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    scene.render.film_transparent = False
    scene.view_settings.view_transform = "AgX"
    scene["workOrder"] = "WO-C12-029"
    scene["recipeSha256"] = hashlib.sha256(recipe_bytes).hexdigest()
    scene["serializedModuleCount"] = len(recipe["modules"])
    scene["rciLotCount"] = len(recipe["rciLots"])
    renders = []
    for view_name in selected:
        definition = VIEWS[view_name]
        # Cameras/lights are per-view; no authored module is hidden or replaced.
        for obj in list(scene.objects):
            if obj.type in {"CAMERA", "LIGHT"}:
                bpy.data.objects.remove(obj, do_unlink=True)
        camera = configure_camera(scene, view_name, definition)
        bpy.context.view_layer.update()
        image_path = out_dir / definition["filename"]
        scene.render.filepath = str(image_path)
        view_started = time.perf_counter()
        bpy.ops.render.render(write_still=True)
        if not image_path.is_file() or image_path.stat().st_size == 0:
            raise RuntimeError(f"Render did not create {image_path}")
        renders.append({
            "view": view_name,
            "status": "rendered",
            "imagePath": str(image_path),
            "imageBytes": image_path.stat().st_size,
            "resolution": [1600, 1000],
            "seconds": time.perf_counter() - view_started,
            "camera": camera,
            "hiddenAuthoredModules": [],
        })
    report = {
        "workOrder": "WO-C12-029",
        "blenderVersion": bpy.app.version_string,
        "recipePath": str(recipe_path),
        "recipeSha256": hashlib.sha256(recipe_bytes).hexdigest(),
        "renderEngine": scene.render.engine,
        "totalSeconds": time.perf_counter() - started,
        "authoredModuleInstances": len(recipe["modules"]),
        "rciLotInstances": len(recipe["rciLots"]),
        "collectionInstances": len(instances),
        "uniqueImportedGlbs": len(assets),
        "assets": assets,
        "renders": renders,
        "presentationOnlyObjects": [obj.name for obj in scene.objects if obj.get("presentationOnly")],
        "geometryPolicy": "Every authored building, interior, mechanism, court element, RCI building, and street prop is a collection instance of its shipped GLB. No proxy buildings or hidden authored modules.",
        "coordinateConversion": "Blender (x, -zGround, up) metres; Blender Z rotation = C12 yaw * 30 degrees",
    }
    report_path = out_dir / "render-report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("VERTICAL_CITY_RENDER_RESULT=" + json.dumps({
        "status": "PASS", "renders": [item["imagePath"] for item in renders],
        "seconds": report["totalSeconds"], "report": str(report_path),
    }))


if __name__ == "__main__":
    main()
