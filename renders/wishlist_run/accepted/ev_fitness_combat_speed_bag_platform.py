"""Wall-style H-frame post supporting circular oak rebound drum and hanging leather speed bag."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
OAK = ("oak", "#8A5E36")
LEATHER = ("leather", "#A83228")


def build():
    parts = []
    # Wall-style H-frame post seated at z=0
    base_plate = s3d.at(s3d.material(s3d.box("h_frame_base_plate", 420, 220, 24), *STEEL), y=320, z=0)
    post = s3d.at(s3d.material(s3d.box("h_frame_post", 90, 90, 1926), *STEEL), y=320, z=24)
    arm = s3d.at(s3d.material(s3d.box("h_frame_arm", 80, 360, 80), *STEEL), y=100, z=1870)
    parts.extend([base_plate, post, arm])

    with s3d.facets(12):
        # Circular oak rebound drum mounted on arm
        drum = s3d.at(s3d.material(s3d.cylinder("oak_rebound_drum", 260, 110), *OAK), y=-80, z=1620, rx=90)
        # Hanging leather speed bag
        cord = s3d.at(s3d.material(s3d.cylinder("speed_bag_cord", 16, 220), *STEEL), y=-80, z=1400)
        bag = s3d.at(s3d.material(s3d.cylinder("leather_speed_bag", 150, 180), *LEATHER), y=-80, z=1220)
        parts.extend([drum, cord, bag])

    return s3d.assembly("ev_fitness_combat_speed_bag_platform", *parts)
