"""Two-tier open floating oak kitchen wall shelves on black steel brackets 900x260x620mm."""
import sand3d as s3d

W, D, H = 900, 260, 620
OAK = ("oak", "#A67948")
STEEL = ("painted_metal", "#2B2F34")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    p = []
    for i, z in enumerate((200, 584)):
        shelf = _b(f"oak_shelf_{i}", W, D, 36, OAK, z=z)
        s3d.chamfer(shelf, 5, edges="all")
        p.append(shelf)
    for sx, tag in ((-1, "l"), (1, "r")):
        x = sx * (W / 2 - 90)
        # one tall vertical flat-bar leg against the wall (+Y), arms reach forward
        p.append(_b(f"bracket_{tag}_vertical", 30, 10, H - 36, STEEL,
                    x=x, y=D / 2 - 15, z=0))
        for i, z in enumerate((190, 574)):
            p.append(_b(f"bracket_{tag}_arm_{i}", 30, D - 50, 10, STEEL,
                        x=x, y=5, z=z))
    return s3d.assembly("kcab_upper_open_wall_shelves", *p)
