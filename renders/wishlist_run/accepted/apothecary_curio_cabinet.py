"""Glass-Door Curio Specimen Cabinet 960x420x1860 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#5E3E28")
GLASS = ("glass", "#D8F2F8")
BRASS = ("brass", "#C99F44")
BONE = ("ceramic", "#EAE2D0")
CRYSTAL = ("glass", "#9B59B6")
HERB = ("glass", "#4CAF50")


def build():
    parts = []
    # Oak vitrine carcass (960 x 420 x 1860)
    parts.append(s3d.at(s3d.material(s3d.box("plinth_base", 960, 420, 80), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_panel", 960, 24, 1780), *OAK), y=198, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("side_l", 24, 420, 1780), *OAK), x=-468, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("side_r", 24, 420, 1780), *OAK), x=468, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("crown_top", 960, 420, 48), *OAK), z=1812))

    # 4 interior shelves
    for sz in (420, 780, 1140, 1500):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{sz}", 912, 380, 20), *OAK), y=10, z=sz))

    # Twin glass doors with oak frames
    for sx in (-228, 228):
        parts.append(s3d.at(s3d.material(s3d.box(f"door_glass_{sx}", 420, 12, 1680), *GLASS), x=sx, y=-198, z=90))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_stile_l_{sx}", 28, 24, 1680), *OAK), x=sx - 210, y=-198, z=90))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_stile_r_{sx}", 28, 24, 1680), *OAK), x=sx + 210, y=-198, z=90))

    # Specimen props inside: skulls, crystals, bottled herbs
    with s3d.facets(8):
        for idx, sz in enumerate((440, 800, 1160, 1520)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"skull_{idx}", 110), *BONE), x=-260, y=20, z=sz))
            parts.append(s3d.at(s3d.material(s3d.cone(f"crystal_{idx}", 90, 180), *CRYSTAL), x=0, y=20, z=sz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"herb_jar_{idx}", 80, 160), *HERB), x=260, y=20, z=sz))

    return s3d.assembly("apothecary_curio_cabinet", *parts)
