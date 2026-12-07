"""Vice City accessible-ramp sidewalk: 3000 x 6000 x 150, curb cut for crossings.

Same section as the straight run — deck plus 500 mm curb-stone band, authored
street-along-X and turned 90 at the end (street along Y, curb facing +X). The
curb cut is real boolean work: a wedge tool (the volume above a 1500 mm run
descending the full 150 mm — a 10 % ramp) is subtracted from a 1500 mm strip at
the street's centre, leaving two full-height curb returns. The cut only removes
material, so the ramp surface stays inside the 3000 x 6000 x 150 bbox. Flag
joints sit at the quarter stations, clear of the ramp.
"""
import sand3d as s3d

STREET, ACROSS, H = 6000, 3000, 150
BAND, CH = 500, 30
JW, JD = 40, 20
RAMP_W, RAMP_RUN = 1500, 1500  # strip width along the street, descent run across
CONCRETE = "concrete"
CURB = ("concrete", "#8f8d88")


def ramp_tool(tag):
    """The volume above the ramp plane: region box minus the wedge under it."""
    region = s3d.at(s3d.box(f"ramp_region_{tag}", RAMP_W, RAMP_RUN + 200, 400),
                    x=0, y=RAMP_RUN / 2 + 100, z=-50)
    tent = s3d.at(s3d.wedge(f"ramp_tent_{tag}", 2 * RAMP_RUN, RAMP_W, H, 0), rz=90)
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
    deck = s3d.cut(deck, ramp_tool("deck"))
    band = s3d.cut(band, ramp_tool("band"))
    deck = s3d.cut(deck, *[s3d.at(s3d.box(f"joint_{i + 1}", JW, ACROSS - BAND, JD),
                                  x=xc, y=-BAND / 2 - 20, z=H - JD)
                           for i, xc in enumerate((-1500, 1500))])
    piece = s3d.group("sidewalk_ramp", deck, band)
    return s3d.at(piece, rz=-90)   # street along Y, curb and ramp facing +X


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/S_AccessibleRamp_3x6.glb")
