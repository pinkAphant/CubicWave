"""Vice City sidewalk run: 3000 x 6000 x 150 — 150 mm curb, scored 1500 flags.

Authored with the street along X and the curb band on +Y: deck and curb stones
are two profile-extruded concrete prisms, so the curb's 30 mm top chamfer lives
in the section (no post-bevel notches at the deck/band seam). The finished
group turns 90 degrees — street along Y, curb facing +X, matching the queue's
3000 x 6000 exactly. Flag joints (40 x 20 grooves, cut only into the deck) run
on the 1500 mm grid: three transverse joints plus one longitudinal, so the
curb band reads as its own stone course.
"""
import sand3d as s3d

STREET, ACROSS, H = 6000, 3000, 150
BAND = 500                     # curb stone band on the road side
CH = 30                        # curb top chamfer
JW, JD = 40, 20                # score groove width and depth
CONCRETE = "concrete"
CURB = ("concrete", "#8f8d88")


def build():
    deck_p = s3d.poly([(0, -ACROSS / 2), (0, ACROSS / 2 - BAND), (H, ACROSS / 2 - BAND),
                       (H, -(ACROSS / 2 - CH)), (H - CH, -ACROSS / 2)])
    deck = s3d.extrude("pavement_deck", deck_p, STREET)
    s3d.at(deck, ry=-90)
    s3d.at(deck, x=STREET / 2)
    band_p = s3d.poly([(0, ACROSS / 2 - BAND), (0, ACROSS / 2), (H - CH, ACROSS / 2),
                       (H, ACROSS / 2 - CH), (H, ACROSS / 2 - BAND)])
    band = s3d.extrude("curb_band", band_p, STREET)
    s3d.at(band, ry=-90)
    s3d.at(band, x=STREET / 2)
    deck = s3d.material(deck, CONCRETE)
    band = s3d.material(band, *CURB)
    tools = [s3d.at(s3d.box(f"joint_{i + 1}", JW, ACROSS - BAND, JD),
                    x=xc, y=-BAND / 2 - 20, z=H - JD)
             for i, xc in enumerate((-1500, 0, 1500))]
    tools.append(s3d.at(s3d.box("joint_long", STREET + 40, JW, JD), x=0, y=0, z=H - JD))
    deck = s3d.cut(deck, *tools)
    piece = s3d.group("sidewalk_straight", deck, band)
    return s3d.at(piece, rz=-90)   # street along Y, curb facing +X


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/S_Straight_3x6.glb")
