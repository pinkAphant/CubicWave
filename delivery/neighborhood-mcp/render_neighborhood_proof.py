"""Render WO-C12-028 recipes with shipped GLBs. Run with Blender --background --python."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector


def arguments():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--before", required=True)
    parser.add_argument("--after", required=True)
    parser.add_argument("--asset-root", required=True)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--report", required=True)
    return parser.parse_args(argv)


def recipe_hash(recipe):
    # Matches neighborhoodGenerator.serializeNeighborhoodRecipe byte-for-byte.
    serialized = json.dumps(recipe, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def exact_float(value):
    a, b, k = value
    return (int(a) + int(b) * math.sqrt(3.0)) / (2.0 ** int(k))


def c12_position(pose):
    return [exact_float(component) for component in pose[0]]


def blender_position(position):
    x, y, z = position
    return Vector((x, -z, y))


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for camera in list(bpy.data.cameras):
        if camera.users == 0:
            bpy.data.cameras.remove(camera)


def aim(object, target):
    object.rotation_euler = (Vector(target) - object.location).to_track_quat("-Z", "Y").to_euler()


def add_presentation(scene):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -48, -0.16))
    ground = bpy.context.object
    ground.name = "Presentation_Ground"
    ground.dimensions = (76, 132, 0.2)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    material = bpy.data.materials.new("Presentation_Ground_Material")
    material.diffuse_color = (0.18, 0.22, 0.20, 1)
    ground.data.materials.append(material)

    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -48, -0.035))
    road = bpy.context.object
    road.name = "Presentation_Main_Street_6m"
    road.dimensions = (6, 96, 0.07)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    material = bpy.data.materials.new("Presentation_Road_Material")
    material.diffuse_color = (0.075, 0.085, 0.095, 1)
    road.data.materials.append(material)

    for x in (-3.25, 3.25):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, -48, 0.005))
        curb = bpy.context.object
        curb.name = "Presentation_Curb_L" if x < 0 else "Presentation_Curb_R"
        curb.dimensions = (0.18, 96, 0.08)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        curb.data.materials.append(bpy.data.materials["Presentation_Ground_Material"])

    world = bpy.data.worlds.new("Neighborhood_Proof_World")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.56, 0.68, 0.82, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.45
    scene.world = world

    sun_data = bpy.data.lights.new("Proof_Sun", "SUN")
    sun_data.energy = 2.0
    sun_data.angle = math.radians(20)
    sun = bpy.data.objects.new("Proof_Sun", sun_data)
    scene.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(28), math.radians(-22), math.radians(-28))

    area_data = bpy.data.lights.new("Proof_Area", "AREA")
    area_data.energy = 2600
    area_data.shape = "DISK"
    area_data.size = 55
    area = bpy.data.objects.new("Proof_Area", area_data)
    scene.collection.objects.link(area)
    area.location = (15, -30, 60)
    aim(area, (0, -45, 0))

    camera_data = bpy.data.cameras.new("Proof_Camera")
    camera = bpy.data.objects.new("Proof_Camera", camera_data)
    scene.collection.objects.link(camera)
    camera.location = (72, -132, 88)
    aim(camera, (0, -48, 0))
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = 124
    camera_data.lens = 45
    camera_data.clip_start = 0.1
    camera_data.clip_end = 500
    scene.camera = camera
    return {
        "type": "ORTHO",
        "location": list(camera.location),
        "target": [0, -48, 0],
        "rotationEulerRadians": list(camera.rotation_euler),
        "orthoScale": camera_data.ortho_scale,
        "lensMm": camera_data.lens,
        "clipStart": camera_data.clip_start,
        "clipEnd": camera_data.clip_end,
    }


def import_lot(lot, asset_root):
    path = asset_root / f"{lot['assetId']}.glb"
    if not path.is_file():
        raise FileNotFoundError(path)
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path), import_pack_images=True)
    imported = set(bpy.data.objects) - before
    top_level = [obj for obj in imported if obj.parent is None or obj.parent not in imported]
    root = bpy.data.objects.new(lot["id"], None)
    root.empty_display_type = "PLAIN_AXES"
    root.empty_display_size = 0.5
    bpy.context.scene.collection.objects.link(root)
    root["neighborhoodLotId"] = lot["id"]
    root["assetId"] = lot["assetId"]
    root["sourceGlb"] = str(path)
    root["c12YawSteps"] = lot["pose"][1]
    for obj in top_level:
        matrix = obj.matrix_world.copy()
        obj.parent = root
        obj.matrix_world = matrix
    position = c12_position(lot["pose"])
    root.location = blender_position(position)
    root.rotation_mode = "XYZ"
    root.rotation_euler = (0, 0, int(lot["pose"][1]) * math.pi / 6.0)
    return {
        "lotId": lot["id"],
        "assetId": lot["assetId"],
        "sourceGlb": str(path),
        "c12PositionMetres": position,
        "blenderLocationMetres": list(root.location),
        "c12YawSteps": lot["pose"][1],
        "blenderYawRadians": root.rotation_euler.z,
        "importedObjectCount": len(imported),
        "importedTopLevelCount": len(top_level),
    }


def render_view(recipe_path, asset_root, out_dir, image_name):
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    clear_scene()
    scene = bpy.context.scene
    scene.name = f"Neighborhood_{image_name}"
    camera = add_presentation(scene)
    lots = [import_lot(lot, asset_root) for lot in recipe["instances"]]
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1100
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.film_transparent = False
    scene.render.filepath = str(out_dir / image_name)
    scene.render.image_settings.color_depth = "8"
    scene.view_settings.view_transform = "AgX"
    bpy.context.view_layer.update()
    bpy.ops.render.render(write_still=True)
    image_path = out_dir / image_name
    if not image_path.is_file() or image_path.stat().st_size == 0:
        raise RuntimeError(f"Render did not create {image_path}")
    return {
        "recipePath": str(recipe_path),
        "recipeSha256": recipe_hash(recipe),
        "imagePath": str(image_path),
        "imageBytes": image_path.stat().st_size,
        "resolution": [1600, 1100],
        "lotCount": len(lots),
        "uniqueAssetIds": sorted({lot["assetId"] for lot in recipe["instances"]}),
        "lots": lots,
        "meshObjectCount": sum(obj.type == "MESH" for obj in scene.objects),
        "sceneObjectCount": len(scene.objects),
        "camera": camera,
    }


def main():
    args = arguments()
    before_path = Path(args.before).resolve()
    after_path = Path(args.after).resolve()
    asset_root = Path(args.asset_root).resolve()
    out_dir = Path(args.out_dir).resolve()
    report_path = Path(args.report).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    command = [bpy.app.binary_path, "--background", "--python", str(Path(__file__).resolve()), "--", *sys.argv[sys.argv.index("--") + 1:]]
    before = render_view(before_path, asset_root, out_dir, "before-edit.png")
    after = render_view(after_path, asset_root, out_dir, "after-edit.png")
    before_recipe = json.loads(before_path.read_text(encoding="utf-8"))
    after_recipe = json.loads(after_path.read_text(encoding="utf-8"))
    changes = []
    before_by_id = {lot["id"]: lot for lot in before_recipe["instances"]}
    for lot in after_recipe["instances"]:
        previous = before_by_id[lot["id"]]
        if previous != lot:
            changes.append({
                "lotId": lot["id"],
                "previousAssetId": previous["assetId"],
                "afterAssetId": lot["assetId"],
                "previousPalette": previous["palette"],
                "afterPalette": lot["palette"],
                "poseUnchanged": previous["pose"] == lot["pose"],
            })
    report = {
        "workOrder": "WO-C12-028",
        "provenance": "Blender from exact recipes and shipped GLBs",
        "blenderVersion": bpy.app.version_string,
        "blenderBuildHash": bpy.app.build_hash.decode("ascii") if isinstance(bpy.app.build_hash, bytes) else str(bpy.app.build_hash),
        "command": command,
        "renderEngine": "BLENDER_EEVEE",
        "before": before,
        "after": after,
        "changedLots": changes,
        "sameCamera": before["camera"] == after["camera"],
        "blendFileSaved": False,
        "physicsJointSweepProven": False,
        "playerTraversalProven": False,
        "protectedEcsIntegrationProven": False,
        "presentationOnlyObjects": ["Presentation_Ground", "Presentation_Main_Street_6m", "Presentation_Curb_L", "Presentation_Curb_R"],
    }
    if len(changes) != 1 or not report["sameCamera"]:
        raise RuntimeError(f"Unexpected render proof changes {changes}")
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("KIMI_BLENDER_RESULT=" + json.dumps({
        "status": "PASS",
        "before": before["imagePath"],
        "after": after["imagePath"],
        "beforeRecipeSha256": before["recipeSha256"],
        "afterRecipeSha256": after["recipeSha256"],
        "changedLots": changes,
        "sameCamera": report["sameCamera"],
        "report": str(report_path),
    }))


if __name__ == "__main__":
    main()
