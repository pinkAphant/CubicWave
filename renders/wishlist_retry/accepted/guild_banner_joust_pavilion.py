"""Tournament Joust Pavilion Flag 720x720x2560 mm: oak striped pole, brass orb tip, quartered heraldic flag."""
import sand3d as s3d

OAK = ("oak", "#704A2C")
BRASS = ("brass", "#D8A84E")
GOLD = ("fabric", "#E8B428")
RED = ("fabric", "#C8242C")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth", 720, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole", 76, 2360), *OAK), z=120))
        for i, sz in enumerate((500, 1000, 1500, 2000)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stripe_{i}", 86, 120), *BRASS), z=sz))
        parts.append(s3d.at(s3d.material(s3d.sphere("orb_tip", 130), *BRASS), z=2430))
    parts.append(s3d.at(s3d.material(s3d.box("cross_v", 64, 64, 480), *OAK), x=32, z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("cross_h", 620, 64, 64), *OAK), x=360, z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("flag_panel_0", 560, 20, 220), *GOLD), x=360, z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("flag_panel_1", 560, 20, 220), *RED), x=360, z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("flag_panel_2", 560, 20, 220), *GOLD), x=360, z=1580))
    parts.append(s3d.at(s3d.material(s3d.box("flag_panel_3", 560, 20, 220), *RED), x=360, z=1360))
    return s3d.assembly("guild_banner_joust_pavilion", *parts)
