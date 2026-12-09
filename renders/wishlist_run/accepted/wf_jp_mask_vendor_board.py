"""Matsuri kitsune and oni mask display board."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
DARK = ("walnut", "#4A2E1B")
WHITE = ("plastic", "#F2EBE0")
RED = ("painted_metal", "#C93228")
GOLD = ("brass", "#D6AA42")


def build():
    parts = []
    # A-frame pine pegboard (1300 x 560 x 1850)
    parts.append(s3d.at(s3d.material(s3d.box("board_back", 1300, 44, 1850), *PINE), y=240, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_l", 80, 560, 60), *DARK), x=-580, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_r", 80, 560, 60), *DARK), x=580, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1340, 120, 50), *DARK), y=200, z=1800))

    # 9 painted masks (3x3 grid)
    with s3d.facets(8):
        for r in range(3):
            for c in range(3):
                mx = -420 + c * 420
                mz = 420 + r * 460
                parts.append(s3d.at(s3d.material(s3d.sphere(f"mask_{r}_{c}", 240), *WHITE), x=mx, y=180, z=mz))
                parts.append(s3d.at(s3d.material(s3d.box(f"mask_mark_{r}_{c}", 140, 20, 40), *(RED if (r+c)%2==0 else GOLD)), x=mx, y=60, z=mz + 40))

    return s3d.assembly("wf_jp_mask_vendor_board", *parts)
