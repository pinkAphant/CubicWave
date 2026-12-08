"""Tavern Ale-Guild standing banner with oak barrel base and amber tankard crest."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
AMBER = ("fabric", "#C87228")
CREAM = ("fabric", "#F2E3C6")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal oak barrel base seated at z=0
        barrel = s3d.at(s3d.material(s3d.cylinder("oak_barrel_base", 420, 480), *OAK), z=0)
        hoop_bot = s3d.at(s3d.material(s3d.cylinder("barrel_hoop_bot", 436, 24), *BRASS), z=60)
        hoop_top = s3d.at(s3d.material(s3d.cylinder("barrel_hoop_top", 436, 24), *BRASS), z=390)
        parts.extend([barrel, hoop_bot, hoop_top])

    # Tall oak post rising to z=2120
    post = s3d.at(s3d.material(s3d.box("banner_oak_post", 56, 56, 1640), *OAK), z=480)
    crossbar = s3d.at(s3d.material(s3d.box("banner_crossbar", 620, 44, 44), *OAK), z=2076)
    parts.extend([post, crossbar])

    # Warm amber fabric banner (620 x 24 x 1220)
    banner = s3d.at(s3d.material(s3d.box("amber_banner_cloth", 620, 24, 1220), *AMBER), z=860)
    parts.append(banner)

    # Embroidered cream tankard crest
    crest_mug = s3d.at(s3d.material(s3d.box("tankard_crest_body", 180, 16, 220), *CREAM), y=-14, z=1420)
    crest_handle = s3d.at(s3d.material(s3d.box("tankard_crest_handle", 70, 16, 130), *CREAM), x=115, y=-14, z=1460)
    parts.extend([crest_mug, crest_handle])

    return s3d.assembly("guild_banner_tavern_crest", *parts)
