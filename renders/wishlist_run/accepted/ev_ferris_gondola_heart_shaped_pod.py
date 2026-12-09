"""Romantic heart-shaped ferris gondola with twin bucket seats and steel yoke."""
import sand3d as s3d

HEART = ("painted_metal", "#E0467A")
STEEL = ("steel", "#D4DAE2")
SEAT = ("leather", "#2A2D34")
TRIM = ("chrome", "#CFD6DF")

W, D, H = 1500, 1250, 1880


def build():
    parts = []
    # Faceted heart-profile tub seated at z=0 (1500 x 1250 x 1080)
    with s3d.facets(12):
        tub_outer = s3d.at(
            s3d.material(s3d.extrude("heart_tub_outer", s3d.ellipse(1500, 1250), 1080), *HEART),
            z=0,
        )
        tub_cav = s3d.at(
            s3d.extrude("heart_tub_cavity", s3d.ellipse(1320, 1070), 960),
            z=120,
        )
        tub = s3d.cut(tub_outer, tub_cav)
        parts.append(tub)

        # Twin bucket seats inside tub
        for side, sx in [("left", -320), ("right", 320)]:
            seat_base = s3d.at(
                s3d.material(s3d.box(f"bucket_seat_{side}", 420, 420, 120), *SEAT),
                x=sx,
                y=60,
                z=120,
            )
            seat_back = s3d.at(
                s3d.material(s3d.box(f"bucket_back_{side}", 420, 120, 560), *SEAT),
                x=sx,
                y=240,
                z=240,
            )
            parts.extend([seat_base, seat_back])

        # Overhead steel suspension yoke (z=1080..1880)
        for side, sx in [("left", -620), ("right", 620)]:
            strut = s3d.at(
                s3d.material(s3d.box(f"yoke_strut_{side}", 60, 60, 800), *STEEL),
                x=sx,
                y=0,
                z=1080,
            )
            parts.append(strut)

        crossbar = s3d.at(
            s3d.material(s3d.box("yoke_crossbar", 1300, 70, 70), *STEEL),
            x=0,
            y=0,
            z=1810,
        )
        hanger = s3d.at(
            s3d.material(s3d.box("yoke_hanger", 80, 80, 120), *TRIM),
            x=0,
            y=0,
            z=1760,
        )
        parts.extend([crossbar, hanger])

    return s3d.assembly("ev_ferris_gondola_heart_shaped_pod", *parts)
