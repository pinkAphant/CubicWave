"""Pirate Jolly Roger Mast Stump 620x620x2460 mm seated at z=0: stepped oak timber mast with crow's-nest rim flying a tattered black skull flag."""
import sand3d as s3d

OAK = ("oak", "#684428")
IRON = ("steel", "#3A3F45")
FLAG = ("fabric", "#1E2024")
BONE = ("fabric", "#E8E2D4")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_plinth", 620, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_lower", 240, 1120), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_upper", 160, 1220), *OAK), z=1240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crows_nest", 420, 140), *OAK), z=1820))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crows_rim", 460, 40), *IRON), z=1960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flag_pole", 44, 500), *OAK), z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("jolly_roger_flag", 420, 24, 280), *FLAG), x=210, z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("skull_badge", 90, 12, 90), *BONE), x=210, y=-16, z=2280))
    return s3d.assembly("pirate_jolly_roger_mast", *parts)
