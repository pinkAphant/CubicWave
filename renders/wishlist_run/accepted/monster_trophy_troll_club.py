"""Giant Troll Club Trophy Stand 560x480x1340 mm seated at z=0."""
import sand3d as s3d

ROCK = ("rock", "#686C70")
BARK = ("bark", "#64482C")
STEEL = ("steel", "#4A5058")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("club_base", 420, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("club_handle", 64, 760), *BARK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("club_head", 260, 460), *BARK), z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("club_band_1", 276, 36), *STEEL), z=960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("club_band_2", 276, 36), *STEEL), z=1220))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cone(f"club_spike_{i}", 64, 140, d2=12), *STEEL), x=130, z=940 + i * 90, ry=-90))
    return s3d.assembly("monster_trophy_troll_club", *parts)
