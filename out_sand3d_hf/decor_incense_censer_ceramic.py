"""Tripod glazed teal ceramic incense censer with pierced brass lid on lid_lift."""
import math
import sand3d as s3d

TEAL = ("ceramic", "#347B7E")
BRASS = ("brass", "#D8AB4E")


def build():
    parts = []
    # 3 stubby ceramic tripod feet at z=0
    with s3d.facets(6):
        for i in range(3):
            ang = math.radians(i * 120 + 30)
            fx = int(round(36 * math.cos(ang)))
            fy = int(round(36 * math.sin(ang)))
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"censer_foot_{i + 1}", 26, 26), *TEAL),
                x=fx,
                y=fy,
                z=0,
            )
            parts.append(foot)

    # Hollowed bulbous ceramic cauldron (134 mm dia)
    with s3d.facets(12):
        r0 = s3d.at(s3d.circle(78), z=22)
        r1 = s3d.at(s3d.circle(134), z=62)
        r2 = s3d.at(s3d.circle(102), z=104)
        cauldron_outer = s3d.material(s3d.loft("censer_cauldron", r0, r1, r2), *TEAL)
    with s3d.facets(6):
        cavity = s3d.at(s3d.cylinder("cauldron_cavity_cutter", 76, 62), z=42)
    cauldron = s3d.cut(cauldron_outer, cavity)
    parts.append(cauldron)

    # Twin side ear handles (total width 134 mm)
    for side, sx in [("left", -58), ("right", 58)]:
        handle = s3d.at(
            s3d.material(s3d.box(f"censer_ear_handle_{side}", 18, 20, 32), *TEAL),
            x=sx,
            z=64,
        )
        parts.append(handle)

    # Pierced domed brass smoke lid with finial knob
    with s3d.facets(8):
        lid_dome = s3d.at(
            s3d.material(s3d.dome("censer_brass_lid", 102, 34), *BRASS),
            z=104,
        )
        for vx, vy in [(24, 0), (-24, 0)]:
            lid_dome = s3d.hole(lid_dome, 10, on=(vx, vy), depth=20)
    with s3d.facets(6):
        lid_knob = s3d.at(
            s3d.material(s3d.sphere("censer_lid_finial", 20), *BRASS),
            z=134,
        )

    lid_group = s3d.group("censer_lid_group", lid_dome, lid_knob)
    lid_joint = s3d.joint(
        "lid_lift",
        lid_group,
        on=s3d.bbox(cauldron, "Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 80),
    )
    parts.append(lid_joint)

    return s3d.assembly("decor_incense_censer_ceramic", *parts)
