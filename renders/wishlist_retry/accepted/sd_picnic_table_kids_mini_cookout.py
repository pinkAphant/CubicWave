"""Kid-sized backyard picnic table with miniature pinwheel."""
import sand3d as s3d

BLUE = ("painted_metal", "#2452B8")
WHITE = ("painted_metal", "#F4F0EA")
RED = ("painted_metal", "#D82228")
YELLOW = ("plastic", "#FFE048")

W, D, H = 960, 880, 520


def build():
    parts = []
    # Four splayed A-frame legs seated at z=0
    for sx in (-420, 420):
        for sy in (-360, 360):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 420), *BLUE), x=sx, y=sy, z=0))

    # Cross beams connecting legs
    parts.append(s3d.at(s3d.material(s3d.box("cross_beam_l", 48, 760, 48), *BLUE), x=-420, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("cross_beam_r", 48, 760, 48), *BLUE), x=420, z=360))

    # 5 white painted plank tabletop slats (960 x 440 x 40 at z=400..440)
    for i in range(5):
        sy = -176 + i * 88
        parts.append(s3d.at(s3d.material(s3d.box(f"table_plank_{i}", 960, 78, 40), *WHITE), y=sy, z=400))

    # 2 red painted plank bench seats (960 x 220 x 40 at z=240..280)
    for sy in (-330, 330):
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_seat_{sy}", 960, 220, 40), *RED), y=sy, z=240))

    # Miniature yellow pinwheel on tabletop
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pinwheel_stem", 16, 60), *BLUE), x=280, y=0, z=440))
        parts.append(s3d.at(s3d.material(s3d.cone("pinwheel_blades", 72, 24), *YELLOW), x=280, y=0, z=500))

    return s3d.assembly("sd_picnic_table_kids_mini_cookout", *parts)
