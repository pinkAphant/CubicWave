"""Cordless electric kettle 220x160x250 mm with hinged lid."""
import sand3d as s3d

BLACK = ("plastic", "#25282C")
STEEL = ("brushed_steel", "#C7CCD2")
GLASS = ("glass", "#BEE0E8")
AMBER = ("light", "#FFA630")


def build():
    parts = []
    with s3d.facets(8):
        dock = s3d.at(s3d.material(s3d.cylinder("power_dock_puck", 160, 26), *BLACK), z=0)
        parts.append(dock)
        # tapered pitcher: revolved wall profile (bottom dia 152 -> top dia 124)
        prof = s3d.poly([(62, 26), (76, 26), (66, 230), (62, 230)])
        body = s3d.at(s3d.material(s3d.revolve("tapered_pitcher_body", prof), *STEEL), z=0)
        parts.append(body)
        # lid group: skirt embeds into body top, lid disc, knob
        skirt = s3d.at(s3d.material(s3d.cylinder("lid_skirt", 128, 8), *STEEL), z=227)
        lid = s3d.at(s3d.material(s3d.cylinder("hinged_top_lid", 132, 12), *STEEL), y=-8, z=231)
        knob = s3d.at(s3d.material(s3d.cylinder("lid_knob", 28, 8), *BLACK), y=-8, z=242)
        leaf = s3d.group("lid_leaf", skirt, lid, knob)
        parts.append(leaf)
        # front pouring beak: tapered loft spout reaching +Y
        c1 = s3d.at(s3d.circle(34), y=58, z=196)
        c2 = s3d.at(s3d.circle(16), y=110, z=206)
        beak = s3d.material(s3d.loft("pouring_beak", c1, c2), *STEEL)
        parts.append(beak)
        # vertical glass water-level gauge embedded in the wall
        gauge = s3d.at(s3d.material(s3d.box("water_level_gauge", 10, 16, 150), *GLASS), x=69, z=60)
        parts.append(gauge)
        # rear D-handle: 3D wire path in the YZ plane, rooted inside the body
        handle = s3d.material(
            s3d.wire("rear_d_handle",
                     [(0, -64, 44), (0, -88, 50), (0, -96, 84), (0, -88, 118), (0, -64, 124)], 16, fillet=8),
            *BLACK)
        parts.append(handle)
        switch = s3d.at(s3d.material(s3d.box("amber_power_switch", 22, 14, 30), *AMBER), y=-68, z=70)
        parts.append(switch)
    s3d.joint("lid_hinge", leaf, on=s3d.bbox(body, "-Y+Z"), kind="revolute", axis="Y", range=(0, 80))
    return s3d.assembly("kit_kettle_electric", *parts)
