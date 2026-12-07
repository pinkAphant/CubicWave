"""Retractable striped fabric patio awning with articulated aluminium arms."""
import sand3d as s3d

W, D, H = 3000, 1850, 460
ALUMINIUM = ("aluminium", "#e6e8ea")
TERRACOTTA = ("fabric", "#b8563c")
CREAM = ("fabric", "#f1eadb")


def build():
    housing = s3d.material(s3d.at(s3d.box("wall_cassette_housing", 3000, 150, 160),
        y=850, z=300), *ALUMINIUM)
    parts = [housing]
    parts.append(s3d.material(s3d.at(s3d.box("cassette_mounting_back", 2880, 40, 240),
        y=885, z=200), *ALUMINIUM))
    with s3d.facets(16):
        parts.append(s3d.material(s3d.at(s3d.cylinder("roller_barrel", 110, 2860),
            x=-1430, y=790, z=340, ry=90), *ALUMINIUM))

    moving = [s3d.material(s3d.at(s3d.box("moving_wall_tube", 2880, 30, 40),
        y=775, z=400), *ALUMINIUM)]
    for i in range(10):
        x0 = -1500 + i * 300
        profile = s3d.poly([(760, 420), (-850, 170), (-850, 190), (760, 440)])
        stripe = s3d.extrude(f"canopy_stripe_{i}", profile, 300)
        moving.append(s3d.material(s3d.at(stripe, rx=90, rz=90, x=x0),
            *(TERRACOTTA if i % 2 == 0 else CREAM)))
        moving.append(s3d.material(s3d.at(s3d.box(f"valance_stripe_{i}", 300, 50, 150),
            x=x0 + 150, y=-900, z=20), *(TERRACOTTA if i % 2 == 0 else CREAM)))
    moving.append(s3d.material(s3d.at(s3d.box("front_valance_bar", 3000, 50, 50),
        y=-875, z=170), *ALUMINIUM))
    moving.append(s3d.material(s3d.at(s3d.box("canopy_front_hem", 3000, 50, 20),
        y=-900, z=0), *CREAM))
    for sx in (-1, 1):
        x = sx * 1320
        moving.append(s3d.material(s3d.wire(f"folding_projection_arm_{sx}",
            [(x, 770, 320), (x, 20, 180), (x, -850, 160)], 36), *ALUMINIUM))
        moving.append(s3d.material(s3d.wire(f"articulated_arm_strut_{sx}",
            [(x, 740, 250), (x, 20, 180), (x, -620, 210)], 24), *ALUMINIUM))
        with s3d.facets(12):
            moving.append(s3d.material(s3d.at(s3d.cylinder(f"elbow_pivot_{sx}", 70, 50),
                x=x, y=20, z=145), *ALUMINIUM))
    canopy_bar = s3d.group("canopy_bar", *moving)
    parts.append(canopy_bar)
    s3d.joint("awning_extend_slide", canopy_bar, on=s3d.bbox(housing, "+Y-Z"),
        kind="prismatic", axis="Y", range=(-1400, 0))
    return s3d.assembly("c12_awning_fabric_retract_3000", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_awning_fabric_retract_3000.glb")
