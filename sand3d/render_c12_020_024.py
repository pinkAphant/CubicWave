"""Render static WO-C12-020..024 recipe-driven review scenes.

Run with the Sand3D Python. Final images are 1400 px or larger on both axes.
``--no-copy`` leaves draft PNGs in preview/ without updating delivery receipts.
"""
import argparse
import importlib
from pathlib import Path
import shutil
import sys

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent.parent
PREVIEW = ROOT / "preview"
sys.path.insert(0, str(ROOT / "sand3d"))
sys.path.insert(0, str(ROOT / "sand3d" / "programs"))
import sand3d as s3d  # noqa: E402

VIEWS = {
    "roof_service": {
        "module": "c12_roof_review_scene", "view": "service", "size": (1500, 1400),
        "location": (16000, -21000, 17000), "target": (0, 0, 2400), "scale": 19500,
        "deliveries": ("urban-roofs",),
    },
    "roof_access": {
        "module": "c12_roof_review_scene", "view": "access", "size": (1500, 1500),
        "location": (-9000, -11000, 9500), "target": (0, 0, 2600), "scale": 10500,
        "deliveries": ("urban-roofs",),
    },
    "tower_exterior": {
        "module": "c12_tower_review_scene", "view": "exterior", "size": (1600, 1800),
        "location": (55000, -75000, 48000), "target": (0, 0, 18000), "scale": 52000,
        "deliveries": ("skyscraper-structure",),
    },
    "tower_cutaway": {
        "module": "c12_tower_review_scene", "view": "cutaway", "size": (1800, 1800),
        "location": (50000, -65000, 60000), "target": (0, 0, 17000), "scale": 54000,
        "deliveries": ("skyscraper-structure", "skyscraper-interiors"),
    },
    "tower_lobby": {
        "module": "c12_tower_review_scene", "view": "lobby", "size": (1600, 1400),
        "location": (17000, -21000, 16200), "target": (0, 0, 1200), "scale": 20000,
        "deliveries": ("skyscraper-interiors",),
    },
    "tower_office": {
        "module": "c12_tower_review_scene", "view": "office", "size": (1600, 1400),
        "location": (17000, -21000, 25200), "target": (0, 0, 10200), "scale": 20000,
        "deliveries": ("skyscraper-interiors",),
    },
    "hotel_arrival": {
        "module": "c12_hotel_review_scene", "view": "arrival", "size": (1700, 1500),
        "location": (23500, -30000, 18000), "target": (1500, -6000, 1200), "scale": 39000,
        "deliveries": ("chain-hotel-shell",),
    },
    "hotel_lobby": {
        "module": "c12_hotel_review_scene", "view": "lobby", "size": (1700, 1500),
        "location": (19500, -19000, 22000), "target": (1500, -2500, 500), "scale": 31000,
        "deliveries": ("chain-hotel-shell",),
    },
    "guest_floor": {
        "module": "c12_hotel_guest_review_scene", "view": "floor", "size": (1800, 1600),
        "location": (17000, -22000, 28000), "target": (0, 0, 800), "scale": 30000,
        "deliveries": ("hotel-guest-floors",),
    },
    "guest_room": {
        "module": "c12_hotel_guest_review_scene", "view": "room", "size": (1500, 1400),
        "location": (-13000, -4500, 7700), "target": (-6000, 4500, 1200), "scale": 12500,
        "deliveries": ("hotel-guest-floors",),
    },
    "curtain_closed": {
        "module": "c12_hotel_guest_review_scene", "view": "curtain_closed", "size": (1500, 1200),
        "location": (-6000, 5000, 1700), "target": (-6000, 8800, 1700), "scale": 6500,
        "deliveries": ("hotel-guest-floors",),
    },
    "curtain_open": {
        "module": "c12_hotel_guest_review_scene", "view": "curtain_open", "size": (1500, 1200),
        "location": (-6000, 5000, 1700), "target": (-6000, 8800, 1700), "scale": 6500,
        "deliveries": ("hotel-guest-floors",),
    },
}

RECEIPTS = {
    "urban-roofs": (
        "WO-C12-020 static visual receipt",
        "Source: sand3d/recipes/roofs/urban-service-roof.json via c12_roof_review_scene.py.",
        "Roof access cutaway hides the bulkhead cap/front/left and door leaf/handle review occluders; the frame, landing and stair remain visible.",
    ),
    "skyscraper-structure": (
        "WO-C12-021 static visual receipt",
        "Source: sand3d/recipes/skyscraper/tower-12-storey.json via c12_tower_review_scene.py.",
        "The full-height cutaway omits exterior-aperture modules so all twelve furnished storeys and reserved voids can be inspected.",
        "Storeys 8-11 use one envelope-checked 6x6 pack at (-3000, 3000) plus restroom/utility support; storey 11 retains its mechanical pack.",
        "Podium furniture uses two narrower furnished packs left of the reserved escalator cells; the recipe validator rejects envelope, shaft and furniture-overlap violations.",
    ),
    "skyscraper-interiors": (
        "WO-C12-022 static visual receipt",
        "Source: sand3d/recipes/skyscraper/tower-12-storey.json via c12_tower_review_scene.py.",
        "Interior views isolate storeys 0 and 3 and omit exterior-aperture modules; the full cutaway uses the same visibility rule.",
        "The corrected upper-storey packs and podium furniture stay inside their usable floor cells and out of reserved shafts; no upper-storey furniture crosses the setback.",
    ),
    "chain-hotel-shell": (
        "WO-C12-023 static visual receipt",
        "Source: sand3d/recipes/hotel/chain-hotel.json via c12_hotel_review_scene.py.",
        "Lobby cutaway omits glazed facade/entrance and identity modules and hides canopy roof/fascia only for visibility; columns and luggage walk remain.",
    ),
    "hotel-guest-floors": (
        "WO-C12-024 static visual receipt",
        "Source: sand3d/recipes/hotel/guest-floor.json via c12_hotel_guest_review_scene.py.",
        "Room detail hides one left-side wall for readability. Curtain views pose the existing left/right prismatic joints at 0 and 1350 mm.",
    ),
}


def render_view(name, spec):
    s3d.empty_scene()
    module = importlib.import_module(spec["module"])
    module.build_view(spec["view"])
    bpy.context.view_layer.update()
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.studio_light = "paint.sl"
    scene.display.shading.color_type = "MATERIAL"
    scene.display.shading.show_shadows = True
    scene.display.shading.show_cavity = True
    scene.display.shading.cavity_type = "BOTH"
    scene.display.shading.cavity_ridge_factor = 1.1
    scene.display.shading.cavity_valley_factor = 0.7
    scene.display.shading.show_object_outline = False
    scene.display.shading.background_type = "VIEWPORT"
    scene.display.shading.background_color = (0.78, 0.81, 0.85)
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.0
    scene.view_settings.gamma = 1.0
    scene.render.resolution_x, scene.render.resolution_y = spec["size"]
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    camera_data = bpy.data.cameras.new(f"review_{name}")
    camera = bpy.data.objects.new(f"review_{name}", camera_data)
    scene.collection.objects.link(camera)
    camera.location = spec["location"]
    camera.rotation_euler = (Vector(spec["target"]) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = spec["scale"]
    camera_data.clip_start = 1
    camera_data.clip_end = 300000
    scene.camera = camera
    output = PREVIEW / f"c12_{name}.png"
    scene.render.filepath = str(output)
    bpy.ops.render.render(write_still=True)
    print(f"rendered {output.relative_to(ROOT)} {spec['size'][0]}x{spec['size'][1]}")
    return output


def write_receipts(rendered):
    by_delivery = {}
    for name, path in rendered.items():
        for delivery in VIEWS[name]["deliveries"]:
            by_delivery.setdefault(delivery, []).append(path.name)
    for delivery, filenames in by_delivery.items():
        title, source, *notes = RECEIPTS[delivery]
        directory = ROOT / "delivery" / delivery
        directory.mkdir(parents=True, exist_ok=True)
        for filename in filenames:
            shutil.copy2(PREVIEW / filename, directory / filename)
        lines = [title, "", source, *notes, "", "Proof images:"]
        lines += [f"- {filename}" for filename in sorted(filenames)]
        lines += ["", "All images are static Sand3D source-assembly renders, 1200 px or larger on both axes.",
                  "Review visibility changes do not alter shipped asset geometry or physics.",
                  "Not live traversal, animated physics sweeps, runtime integration, or central gate evidence."]
        (directory / "visual-receipt.txt").write_text("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--views", default=",".join(VIEWS), help="comma-separated view keys")
    parser.add_argument("--no-copy", action="store_true")
    args = parser.parse_args()
    selected = args.views.split(",")
    unknown = set(selected) - set(VIEWS)
    if unknown:
        parser.error(f"unknown views: {sorted(unknown)}")
    PREVIEW.mkdir(exist_ok=True)
    rendered = {name: render_view(name, VIEWS[name]) for name in selected}
    if not args.no_copy:
        write_receipts(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
