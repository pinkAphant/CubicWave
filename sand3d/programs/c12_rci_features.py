"""Zone-reading roof, frontage, dock, and service features for RCI assemblies."""
from __future__ import annotations

import sand3d as s3d

STEEL = ("painted_metal", "#4c585d")
YELLOW = ("painted_metal", "#d4a72c")
CONCRETE = ("concrete", "#777a78")
DARK = ("painted_metal", "#283238")
SIGN = ("ceramic", "#d8d1b8")


def _mat(obj, mat):
    return s3d.material(obj, mat[0], color=mat[1])


def _box(name, w, d, h, x, y, z, mat):
    return _mat(s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z), mat)


def build_feature(feature, recipe, namespace, index=0):
    kind = feature["kind"]
    w, d = recipe["size_mm"]
    base = recipe["foundation_height_mm"]
    wall_h = recipe["wall_height_mm"]
    roof_z = recipe["roof_interface"]["z_mm"]
    name = f"{namespace}_{kind}_{index}"
    parts = []
    if kind == "awning":
        depth, height = feature["depth_mm"], feature["height_mm"]
        parts.append(_box("awning", feature["width_mm"], depth, height, 0,
                          -d / 2 - depth / 2, base + min(2300, wall_h - 400), STEEL))
        for x in (-feature["width_mm"] / 2 + 100, feature["width_mm"] / 2 - 100):
            parts.append(_box("awning_bracket", 60, 60, 500, x, -d / 2 - 80,
                              base + min(1800, wall_h - 900), DARK))
    elif kind == "sign":
        height = feature["height_mm"]
        parts.append(_box("sign_box", feature["width_mm"], 180, height, 0,
                          -d / 2 - 90, base + wall_h - height - 150, DARK))
        parts.append(_box("sign_face", feature["width_mm"] - 100, 20, height - 100, 0,
                          -d / 2 - 190, base + wall_h - height - 100, SIGN))
    elif kind == "hvac":
        x, y = feature["at_mm"]
        sw, sd, sh = feature["size_mm"]
        parts.append(_box("hvac_curb", sw + 150, sd + 150, 180, x, y, roof_z + 200, CONCRETE))
        parts.append(_box("hvac_body", sw, sd, sh, x, y, roof_z + 380, STEEL))
        for dx in (-sw / 4, sw / 4):
            parts.append(_box("hvac_vent", sw / 3, sd - 160, 45, x + dx, y,
                              roof_z + 380 + sh, DARK))
    elif kind == "stack":
        x, y = feature["at_mm"]
        diameter, height = feature["diameter_mm"], feature["height_mm"]
        parts.append(_mat(s3d.at(s3d.cylinder("stack", diameter, height), x=x, y=y, z=base), STEEL))
        parts.append(_mat(s3d.at(s3d.cone("stack_cap", diameter + 180, 220), x=x, y=y,
                                 z=base + height), DARK))
    elif kind == "silo":
        x, y = feature["at_mm"]
        diameter, height = feature["diameter_mm"], feature["height_mm"]
        parts.append(_mat(s3d.at(s3d.cylinder("silo_barrel", diameter, height), x=x, y=y,
                                 z=base), STEEL))
        parts.append(_mat(s3d.at(s3d.cone("silo_cap", diameter + 100, 600), x=x, y=y,
                                 z=base + height), DARK))
        for z in (base + 500, base + height - 500):
            parts.append(_mat(s3d.at(s3d.cylinder("silo_band", diameter + 45, 70), x=x, y=y, z=z), YELLOW))
    elif kind == "transformer":
        x, y = feature["at_mm"]
        sw, sd, sh = feature["size_mm"]
        parts.append(_box("transformer_pad", sw + 250, sd + 250, 150, x, y, 0, CONCRETE))
        parts.append(_box("transformer_body", sw, sd, sh, x, y, 150, STEEL))
        for dx in (-sw / 3, 0, sw / 3):
            parts.append(_mat(s3d.at(s3d.cylinder("insulator", 130, 350), x=x + dx, y=y,
                                     z=sh + 150), DARK))
    elif kind == "dock_bumpers":
        for x in (-w / 4, w / 4):
            parts.append(_box("dock_bumper", 350, 180, 500, x, -d / 2 - 90,
                              max(0, base - 500), DARK))
    elif kind == "dock_ramp":
        x, y = feature["at_mm"]
        ramp = _mat(s3d.wedge("dock_ramp", feature["width_mm"], feature["run_mm"],
                              feature["height_mm"], top=0), CONCRETE)
        parts.append(s3d.at(ramp, x=x, y=y, z=0))
    elif kind == "bollards":
        for x in (-w / 2 + 300, w / 2 - 300):
            for y in (-d / 2 - 400, d / 2 + 400):
                parts.append(_mat(s3d.at(s3d.cylinder("bollard", 160, 900), x=x, y=y, z=0), YELLOW))
    else:
        raise ValueError(f"Unknown RCI feature {kind}")
    return s3d.group(name, *parts)
