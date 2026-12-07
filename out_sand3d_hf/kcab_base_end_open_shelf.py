"""300mm open-aperture kitchen base end-cap cookbook shelf 300x600x900mm."""
import sand3d as s3d

W, D, H = 300, 600, 900
T = 16
OAK = ("oak", "#A67948")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    p = []
    # open toward -Y front and -X end; right side panel and back only
    p.append(_b("back_panel", 284, T, 760, OAK, x=8, y=292, z=100))
    p.append(_b("side_panel_r", T, D - 2 * T, 746, OAK, x=W / 2 - T / 2,
                z=104))
    p.append(_b("bottom_panel", 276, 560, 24, OAK, x=4, z=100))
    p.append(_b("top_panel", 276, 560, 20, OAK, x=4, z=840))
    p.append(_b("toe_kick", 180, 508, 100, OAK, x=30, y=26))
    for i, z in enumerate((120, 380, 640)):
        deck = _b(f"open_shelf_deck_{i}", 276, 560, 20, OAK, x=4, z=z)
        s3d.chamfer(deck, 8, edges="all")
        p.append(deck)
    counter = _b("countertop", W - 4, D - 20, 40, OAK, y=-10, z=860)
    s3d.chamfer(counter, 8, edges="all")
    p.append(counter)
    return s3d.assembly("kcab_base_end_open_shelf", *p)
