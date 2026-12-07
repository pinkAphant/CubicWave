"""Classic green-glass banker's table lamp 270x210x390mm.

Front at -Y, base z=0. Stepped octagonal brass base (d=210/170), brass
neck rising to z=320 with pull-chain nub; emerald-green glass cowl shade
(270x130x90, glass #1E6E43) enclosing a warm tubular bulb (#FFE6AA),
pivoting via joint shade_tilt (revolute X, -35..35 deg).
"""
import sand3d as s3d

BRASS = ("brass", "#CCA03D")
GLASS = ("glass", "#1E6E43")
LIGHT = ("light", "#FFE6AA")


def build():
    parts = []
    with s3d.facets(8):
        # stepped heavy octagonal brass base d=210 z=0..36, d=170 z=36..48
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("base_step_low", 210, 36), z=0), *BRASS))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("base_step_high", 170, 12), z=36), *BRASS))
        # brass neck stem to z=298, elbow sphere, top spigot z=290..320
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("neck_stem", 30, 250), z=48), *BRASS))
        parts.append(s3d.material(
            s3d.at(s3d.sphere("neck_elbow", 44), z=288), *BRASS))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("neck_spigot", 26, 30), z=290), *BRASS))
        # brass pull-chain nub pressed against the stem
        parts.append(s3d.material(
            s3d.at(s3d.sphere("pull_chain_nub", 20), x=22, z=190), *BRASS))
    # emerald cowl shade 270 wide x 130 deep x 90 high, z=300..390
    shade = s3d.extrude(
        "cowl_shade_body",
        s3d.poly([(-135, 0), (135, 0), (108, 90), (-108, 90)]), 130)
    shade = s3d.at(shade, rx=90, y=65, z=300)
    shade = s3d.material(shade, *GLASS)
    # warm tubular bulb poking below the cowl, joined to the spigot
    bulb = s3d.material(
        s3d.at(s3d.cylinder("warm_bulb", 40, 80), y=10, z=292), *LIGHT)
    shade_group = s3d.group("shade_group", shade, bulb)
    s3d.joint("shade_tilt", shade_group, on=s3d.bbox(parts[4], "+Z"),
              kind="revolute", axis="X", range=(-35, 35))
    parts.append(shade_group)
    return s3d.assembly("table_lamp_banker_brass", *parts)
