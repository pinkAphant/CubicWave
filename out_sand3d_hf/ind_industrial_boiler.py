"""Horizontal cylindrical industrial steam boiler (1360x2400x2240 mm).

Concrete cradles, forest-green riveted pressure vessel along Y with domed end
heads, front burner + ignition box, rear flue stack, glass sight tubes on both
flanks, red spinning steam valve handwheel on top.
"""
import sand3d as s3d

GREEN = ("painted_metal", "#2E5A44")
CONCRETE = ("concrete", "#888C90")
STEEL = ("brushed_steel", "#9AA2AA")
BRASS = ("brass", "#C9A24E")
RED = ("painted_metal", "#B32A24")
IRON = ("painted_metal", "#2A2E33")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_vessel", 1180, 2100), *GREEN), rx=90, y=1050, z=700))
        for i, dy in enumerate((-670, -30, 610)):
            parts.append(s3d.at(s3d.material(s3d.cylinder("rivet_band_%d" % i, 1210, 60), *GREEN), rx=90, y=dy, z=700))
        parts.append(s3d.at(s3d.material(s3d.dome("end_head_pos", 700, 150), *GREEN), rx=90, y=1200, z=700))
        parts.append(s3d.at(s3d.material(s3d.dome("end_head_neg", 700, 150), *GREEN), rx=-90, y=-1200, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_saddle_l", 260, 700, 500), *CONCRETE), x=400, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_saddle_r", 260, 700, 500), *CONCRETE), x=-400, z=0))
    parts.append(s3d.at(s3d.material(s3d.cylinder("flue_stack", 360, 1605), *STEEL), y=-900, z=590))
    parts.append(s3d.at(s3d.material(s3d.cylinder("flue_cap", 460, 50), *STEEL), y=-900, z=2190))
    parts.append(s3d.at(s3d.material(s3d.box("blower_burner", 380, 130, 360), *IRON), y=-1075, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("ignition_control", 200, 160, 260), *IRON), y=-1100, z=830))
    for tag, sx in (("pos", 1), ("neg", -1)):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sight_tube_" + tag, 120, 600), "glass", color="#D8E8DC"),
                            x=sx * 620, y=200, z=400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sight_cap_" + tag, 120, 60), *BRASS), x=sx * 620, y=200, z=970))

    with s3d.facets(8):
        stem = s3d.at(s3d.material(s3d.cylinder("valve_stem", 90, 170), *BRASS), y=300, z=1280)
        wheel = s3d.at(s3d.material(s3d.torus("steam_valve_wheel", 320, 50), *RED), ry=90, y=300, z=1460)
    spoke_a = s3d.at(s3d.material(s3d.box("wheel_spoke_a", 300, 40, 40), *RED), y=300, z=1460)
    spoke_b = s3d.at(s3d.material(s3d.box("wheel_spoke_b", 40, 300, 40), *RED), y=300, z=1460)
    s3d.joint("valve_wheel_spin", wheel, on=s3d.bbox(stem, "+Z"), kind="revolute", axis="X", range=(-360, 360))
    parts += [stem, wheel, spoke_a, spoke_b]

    return s3d.assembly("ind_industrial_boiler", *parts)
