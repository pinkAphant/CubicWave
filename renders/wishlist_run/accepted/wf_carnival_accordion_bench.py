"""Wooden street-musician bench with resting concertina accordion."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
RED_METAL = ("painted_metal", "#C92020")
PEARL = ("plastic", "#F4F2EC")
IRON = ("steel", "#2A2E34")


def build():
    parts = []
    # Wooden street-musician bench (920 x 440 x 440)
    for sx in (-420, 420):
        for sy in (-180, 180):
            parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{sx}_{sy}", 48, 48, 400), *OAK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat", 920, 440, 44), *OAK), z=400))

    # Pleated concertina accordion resting on bench seat (z=444..760)
    parts.append(s3d.at(s3d.material(s3d.box("accordion_bass_box", 160, 180, 280), *RED_METAL), x=-160, y=0, z=444))
    parts.append(s3d.at(s3d.material(s3d.box("accordion_treble_box", 120, 160, 280), *RED_METAL), x=160, y=0, z=444))
    with s3d.facets(8):
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"accordion_pleat_{i}", 140, 24), *RED_METAL), x=-40 + i * 16, y=0, z=584, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("accordion_keys", 24, 120, 200), *PEARL), x=224, y=0, z=484))

    return s3d.assembly("wf_carnival_accordion_bench", *parts)
