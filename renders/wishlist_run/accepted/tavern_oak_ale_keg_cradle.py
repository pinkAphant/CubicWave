"""Oak Ale Keg on Timber Cradle 760x620x880 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#704A2C")
BARREL_OAK = ("oak", "#7C5434")
STEEL = ("steel", "#32363E")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Chock stand rails at z=0..60
    for i, sy in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_rail_{i}", 760, 60, 60), *OAK), y=sy * 220, z=0))
    # Angled chock blocks supporting horizontal barrel
    for i, sx in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"chock_block_{i}", 120, 420, 220), *OAK), x=sx * 240, z=60))

    with s3d.facets(12):
        # Horizontal oak ale barrel along X (d=560, len=680)
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_body", 560, 680), *BARREL_OAK), x=-340, z=500, ry=90))
        # Steel hoops
        for i, hx in enumerate((-260, -90, 90, 260)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"barrel_hoop_{i}", 580, 28), *STEEL), x=hx, z=500, ry=90))
        # Front brass tap spigot
        parts.append(s3d.at(s3d.material(s3d.cylinder("tap_spigot", 36, 110), *BRASS), x=340, y=-120, z=420, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tap_handle", 24, 90), *BRASS), x=390, y=-120, z=420))

    return s3d.assembly("tavern_oak_ale_keg_cradle", *parts)
