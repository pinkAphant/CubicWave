"""sidewalk_storm_drain_3x6 — 3000 x 6000 x 150 sidewalk with curb inlet throat & slotted iron grate."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sand3d as s3d  # noqa: E402
import curb_kit  # noqa: E402

STREET, ACROSS, H = curb_kit.STREET, curb_kit.ACROSS, curb_kit.H
BAND, CH = curb_kit.BAND, curb_kit.CH
CURB = curb_kit.CURB
IRON = ("steel", "#35393e")
VOID = ("concrete", "#15171a")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": [f"grate_bar_{i}" for i in range(9)],
}


def build():
    # Gold Standard pavement deck with CH=30 back chamfer and 4 scored 1500 mm flag joints
    deck = curb_kit.cut_straight_joints(curb_kit.straight_deck())

    # Curb band split around the 1200 mm storm inlet opening (pre-rz=-90: X in [-600, +600])
    curb_s = curb_kit.straight_curb_band("curb_south", length=2400, x_max=3000)
    curb_n = curb_kit.straight_curb_band("curb_north", length=2400, x_max=-600)

    lintel_p = s3d.poly([
        (110, ACROSS / 2 - 140),
        (110, ACROSS / 2),
        (H - CH, ACROSS / 2),
        (H, ACROSS / 2 - CH),
        (H, ACROSS / 2 - 140),
    ])
    curb_lintel = s3d.extrude("curb_lintel", lintel_p, 1200)
    s3d.at(curb_lintel, ry=-90)
    s3d.at(curb_lintel, x=600)
    curb_lintel = s3d.material(curb_lintel, *CURB)

    # Recessed open drain throat (post-rz=-90: X in [1000, 1450], Y in [-600, 600], Z in [0, 50])
    throat = s3d.material(
        s3d.at(s3d.box("drain_throat", 1200, BAND - 50, 50), x=0, y=ACROSS / 2 - BAND / 2 - 25, z=0),
        *VOID,
    )

    # Hollow iron grate frame cleanly behind curb_lintel (post-rz=-90: X in [1000, 1360], Z in [126, 150])
    frame_prof = s3d.rect(1200, 360) - s3d.rect(1120, 280)
    frame = s3d.material(
        s3d.at(s3d.extrude("grate_frame", frame_prof, 24), x=0, y=ACROSS / 2 - 140 - 180, z=126),
        *IRON,
    )

    # 9 slotted grate bars spanning the hollow 280 mm aperture cleanly without overlap
    bars = [
        s3d.material(
            s3d.at(s3d.box(f"grate_bar_{i}", 44, 280, 18),
                   x=-480 + i * 120, y=ACROSS / 2 - 140 - 180, z=132),
            *IRON,
        )
        for i in range(9)
    ]
    piece = s3d.group("sidewalk_storm_drain", deck, curb_s, curb_n, throat, frame, curb_lintel, *bars)
    return s3d.at(piece, rz=-90)   # street along Y, curb and drain inlet facing +X


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/S_StormDrain_3x6.glb")
