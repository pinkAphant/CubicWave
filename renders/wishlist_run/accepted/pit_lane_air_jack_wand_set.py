"""pit_lane_air_jack_wand_set — 280x960x240 mm race-car pneumatic air-jack lance and skates seated at z=0.

Chrome quick-connect air lance beside two aluminium roller wheel skates.
"""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
ALU = ("aluminium", "#2E5896")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Chrome quick-connect air lance (960 long, along Y)
    with s3d.facets(10):
        lance = s3d.at(s3d.material(s3d.cylinder("air_lance_tube", 44, 960), *CHROME), y=480, z=22, rx=90)
        parts.append(lance)
        for sy in (-480, 480):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lance_collar_{sy}", 60, 40), *CHROME), y=sy, z=22, rx=90))
        # Air chuck head at -Y end
        parts.append(s3d.at(s3d.material(s3d.box("air_chuck_head", 90, 120, 90), *CHROME), y=-420, z=0))
        # Quick-connect coupler at +Y end
        parts.append(s3d.at(s3d.material(s3d.cylinder("quick_coupler", 56, 80), *CHROME), y=440, z=22, rx=90))
        # Two aluminium roller wheel skates
        for i, sx in enumerate((-90, 90)):
            skate = s3d.at(s3d.material(s3d.box(f"skate_base_{i}", 80, 320, 24), *ALU), x=sx, y=-40, z=0)
            parts.append(skate)
            for j, wy in enumerate((-120, 40)):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"skate_roller_{i}_{j}", 48, 60), *RUBBER), x=sx - 30, y=wy, z=24, ry=90))
    return s3d.assembly("pit_lane_air_jack_wand_set", *parts)
