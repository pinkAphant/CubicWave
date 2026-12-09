"""Swamp Will-o'-Wisp Lantern Post 440x440x1680 mm seated at z=0: crooked bark bog-wood post with hanging steel hook suspending a glowing marsh wisp jar."""
import sand3d as s3d

BARK = ("bark", "#4E4234")
STEEL = ("steel", "#383E46")
WISP = ("light", "#68FF88")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_base", 220, 120), *BARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_lower", 110, 960), *BARK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_upper", 90, 480), *BARK), x=40, z=1080, ry=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_arm", 70, 320), *BARK), x=20, y=0, z=1560, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wisp_jar", 160, 220), *WISP), x=300, z=1180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wisp_cap", 180, 40), *STEEL), x=300, z=1400))
    parts.append(s3d.at(s3d.material(s3d.box("wisp_chain", 20, 20, 120), *STEEL), x=300, z=1440))
    return s3d.assembly("dungeon_light_wisp_post", *parts)
