"""Port Sarim wooden fishing-net drying reel frame (1120x620x1240mm)."""
import sand3d as s3d

FRAME_MAT = ('oak', '#785330')
ROPE_MAT = ('fabric', '#C9B48A')
ACCENT_MAT = ('steel', '#464B52')


def build():
    parts = []
    for i, sx in enumerate((-1, 1)):
        foot = s3d.at(s3d.box("reel_foot_%d" % i, 86, 620, 64), x=sx * 480, z=0)
        post = s3d.at(s3d.box("reel_post_%d" % i, 78, 78, 1080), x=sx * 480, z=64)
        parts.extend([s3d.material(foot, *FRAME_MAT), s3d.material(post, *FRAME_MAT)])
    with s3d.facets(16):
        axle = s3d.at(s3d.cylinder("reel_axle", 54, 1120), x=-560, z=860, ry=90)
        drum = s3d.at(s3d.cylinder("net_roll", 280, 820), x=-410, z=860, ry=90)
        parts.extend([s3d.material(axle, *ACCENT_MAT), s3d.material(drum, *ROPE_MAT)])
    drape = s3d.at(s3d.box("hanging_net", 800, 26, 680), y=-120, z=180)
    parts.append(s3d.material(drape, *ROPE_MAT))
    return s3d.assembly("fishing_net_reel", *parts)
