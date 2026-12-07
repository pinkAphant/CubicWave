"""Shared materials and honest metric-prop metadata for WO-C12-027."""
import sand3d as s3d

STEEL = ("steel", "#46545c")
DARK = ("painted_metal", "#20272c")
YELLOW = ("painted_metal", "#e6b52f")
GREEN = ("painted_metal", "#26835b")
BLUE = ("painted_metal", "#2876a8")
WHITE = ("painted_metal", "#e8e5d8")
RED_LIGHT = ("light", "#ef4444")
AMBER_LIGHT = ("light", "#fbbf24")
GREEN_LIGHT = ("light", "#4ade80")
GLASS = ("glass", "#8eb3c7")
CONCRETE = ("concrete", "#b8b9b2")


def prop_meta(name, mount_type, footprint_mm, clearance_mm, **extra):
    scene = {
        "workOrder": "WO-C12-027",
        "classification": "metric",
        "classificationReason": "true one-off prop; not stretched or forced onto the C12 lattice",
        "units": "mm-authored / m-exported",
        "mounts": [{
            "name": "ground_mount",
            "type": mount_type,
            "originMm": [0, 0, 0],
            "normal": [0, 0, 1],
            "footprintMm": list(footprint_mm),
            "clearanceMm": list(clearance_mm),
        }],
    }
    scene.update(extra)
    return {"scene_extras": scene}


def at_box(name, w, d, h, x=0, y=0, z=0):
    return s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z)


def at_cylinder(name, diameter, height, x=0, y=0, z=0):
    return s3d.at(s3d.cylinder(name, diameter, height), x=x, y=y, z=z)


def group(name, objects, material):
    return s3d.material(s3d.group(name, *objects), *material)


def assembly(name, *parts):
    return s3d.assembly(name, *parts)
