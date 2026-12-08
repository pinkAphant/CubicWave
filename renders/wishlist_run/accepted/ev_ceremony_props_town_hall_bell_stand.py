"""Stylized low-poly town hall liberty bell on a timber A-frame yoke."""
import sand3d as s3d

OAK = ("oak", "#7E502C")
BRASS = ("brass", "#C89832")
ROPE = ("fabric", "#C8B492")
IRON = ("steel", "#3A3E44")


def build():
    parts = []
    # Heavy oak timber A-frame yoke (980 x 920 x 1750)
    for sx in (-1, 1):
        foot = s3d.at(s3d.box(f"yoke_foot_{sx}", 120, 920, 80), x=sx * 430, z=0)
        post = s3d.at(s3d.box(f"yoke_post_{sx}", 110, 110, 1670), x=sx * 430, z=80)
        parts.extend([s3d.material(foot, *OAK), s3d.material(post, *OAK)])

    crossbeam = s3d.at(s3d.box("yoke_crossbeam", 980, 120, 110), z=1640)
    parts.append(s3d.material(crossbeam, *OAK))

    # Cast brass liberty bell (480 mm dia, facets(14)) suspended from crossbeam
    with s3d.facets(14):
        yoke_strap = s3d.at(s3d.box("bell_yoke_strap", 60, 60, 120), z=1530)
        crown = s3d.at(s3d.cone("bell_crown", 120, 80, d2=220), z=1420)
        bell = s3d.at(s3d.cone("liberty_bell", 480, 420, d2=220), z=1000)
        lip = s3d.at(s3d.cylinder("bell_lip", 500, 40), z=970)
        parts.extend([
            s3d.material(yoke_strap, *IRON),
            s3d.material(crown, *BRASS),
            s3d.material(bell, *BRASS),
            s3d.material(lip, *BRASS),
        ])

    # Pull rope hanging from bell clapper
    rope = s3d.at(s3d.cylinder("pull_rope", 24, 960), z=40)
    parts.append(s3d.material(rope, *ROPE))

    return s3d.assembly("ev_ceremony_props_town_hall_bell_stand", *parts)
