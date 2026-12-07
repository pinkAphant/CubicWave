"""sidewalk_driveway_3x6 — 3000 x 6000 x 150 Wide Vehicle Driveway Apron (S_Driveway_3x6.glb).

Matches S_Straight_3x6 and S_AccessibleRamp_3x6 (street along Y = 6000, curb
facing +X across = 3000, height = 150), with a wide 3600 mm vehicle driveway
apron cut across the curb and 1800 mm across the sidewalk deck (8.3% smooth grade
from street level z = 0 up to sidewalk level z = 150) plus splayed wing flares so
cars enter C12 garage bays and skate plazas without catching a curb edge.
"""
import sand3d as s3d

STREET, ACROSS, H = 6000, 3000, 150
BAND, CH = 500, 30
JW, JD = 40, 20
DRIVE_W, DRIVE_RUN = 3600, 1800

CONCRETE = "concrete"
CURB = ("concrete", "#8f8d88")

PIECE_META = {
    "colliderMode": "trimesh",
}


def driveway_tool(tag):
    """Volume above the wide vehicle driveway slope plane."""
    region = s3d.at(s3d.box(f"drive_region_{tag}", DRIVE_W, DRIVE_RUN + 200, 400),
                    x=0, y=ACROSS / 2 - DRIVE_RUN / 2 + 100, z=-50)
    tent = s3d.at(
        s3d.wedge(f"drive_tent_{tag}", 2 * DRIVE_RUN, DRIVE_W, H, 0),
        rz=90, y=ACROSS / 2 - DRIVE_RUN)
    return s3d.cut(region, tent)


def build():
    deck_p = s3d.poly([(0, -ACROSS / 2), (0, ACROSS / 2 - BAND), (H, ACROSS / 2 - BAND),
                       (H, -(ACROSS / 2 - CH)), (H - CH, -ACROSS / 2)])
    deck = s3d.at(s3d.extrude("pavement_deck", deck_p, STREET), ry=-90, x=STREET / 2)
    band_p = s3d.poly([(0, ACROSS / 2 - BAND), (0, ACROSS / 2), (H - CH, ACROSS / 2),
                       (H, ACROSS / 2 - CH), (H, ACROSS / 2 - BAND)])
    band = s3d.at(s3d.extrude("curb_band", band_p, STREET), ry=-90, x=STREET / 2)
    deck = s3d.material(deck, CONCRETE)
    band = s3d.material(band, *CURB)
    deck = s3d.cut(deck, driveway_tool("deck"))
    band = s3d.cut(band, driveway_tool("band"))
    deck = s3d.cut(deck, *[s3d.at(s3d.box(f"joint_{i + 1}", JW, ACROSS - BAND, JD),
                                  x=xc, y=-BAND / 2 - 20, z=H - JD)
                           for i, xc in enumerate((-2100, 2100))])
    piece = s3d.group("sidewalk_driveway", deck, band)
    return s3d.at(piece, rz=-90)   # street along Y, curb and driveway facing +X


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/S_Driveway_3x6.glb")
