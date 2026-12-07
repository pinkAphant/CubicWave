"""Crimson enameled rambutan kettle grill on tripod steel legs with chrome grate and hinged spiky lid."""
import sand3d as s3d

STEEL = ("brushed_steel", "#8D949B")
CRIMSON = ("painted_metal", "#BA1E3B")
CHROME = ("chrome", "#D8DCE2")
BRASS = ("brass", "#D6AA44")


def build():
    parts = []
    with s3d.facets(12):
        # Lower ash tray ring & tripod legs
        ash_tray = s3d.at(s3d.material(s3d.cylinder("ash_catcher_tray", 360, 22), *STEEL), z=180)
        parts.append(ash_tray)
        for i, (lx, ly) in enumerate([(0, -160), (-140, 110), (140, 110)]):
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 30, 560), *STEEL),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(leg)

        # Lower kettle bowl (hollowed cylinder)
        bowl_raw = s3d.at(s3d.cylinder("kettle_bowl", 520, 200), z=560)
        bowl = s3d.material(s3d.shell(bowl_raw, 18, open="+Z"), *CRIMSON)
        parts.append(bowl)

        # Chrome cooking grate (bars span 450mm into 440mm inner ring, inset in Z)
        grate_ring = s3d.at(s3d.material(s3d.tube("cooking_grate_ring", 470, 440, 20), *CHROME), z=736)
        parts.append(grate_ring)
        for g_idx, gy in enumerate([-150, -75, 0, 75, 150]):
            bar = s3d.at(
                s3d.material(s3d.box(f"grate_bar_{g_idx}", 450, 12, 12), *CHROME),
                x=0,
                y=gy,
                z=740,
            )
            parts.append(bar)

        # Hinged domed crimson lid with brass spiky vent finials
        lid_raw = s3d.at(s3d.cylinder("kettle_lid_shell", 520, 150), z=760)
        lid_shell = s3d.material(s3d.shell(lid_raw, 18, open="-Z"), *CRIMSON)
        lid_handle = s3d.at(s3d.material(s3d.box("lid_handle", 130, 32, 32), *BRASS), x=0, y=-180, z=910)
        lid_parts = [lid_shell, lid_handle]

        for s_idx, (sx, sy) in enumerate([(0, 0), (-110, 0), (110, 0), (0, 110)]):
            spike = s3d.at(
                s3d.material(s3d.cone(f"lid_vent_spike_{s_idx}", 32, 54, d2=12), *BRASS),
                x=sx,
                y=sy,
                z=910,
            )
            lid_parts.append(spike)

    lid_grp = s3d.group("kettle_lid_group", *lid_parts)
    s3d.joint(
        "kettle_lid_hinge",
        lid_grp,
        on=s3d.bbox(bowl, "+Z+Y"),
        kind="revolute",
        axis="-X",
        range=(0, 95),
    )
    parts.append(lid_grp)

    return s3d.assembly("rmb_rambutan_kettle_grill", *parts)
