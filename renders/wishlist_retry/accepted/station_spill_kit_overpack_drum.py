"""620x620x960 mm yellow hazmat fuel-spill kit drum with hinged lid."""
import sand3d as s3d

DRUM_YELLOW = ("plastic", "#E4B424")
LID_BLACK = ("plastic", "#242628")
SORBENT = ("foam", "#F2EFE8")

WIDTH = 620
DEPTH = 620
HEIGHT = 960


def build():
    parts = []
    # Ribbed 65-gallon salvage drum (600 dia x 880 mm)
    with s3d.facets(12):
        drum_body = s3d.at(
            s3d.material(s3d.cylinder("spill_drum_body", 600, 880), *DRUM_YELLOW),
            x=0,
            y=0,
            z=0,
        )
        parts.append(drum_body)

        # 4 reinforcing horizontal ribs (stepped 8 mm in Z to avoid coplanar z-fighting)
        for i, rz in enumerate((120, 340, 560, 780)):
            rib = s3d.at(
                s3d.material(s3d.cylinder(f"spill_drum_rib_{i}", 612, 24), *DRUM_YELLOW),
                x=0,
                y=0,
                z=rz,
            )
            parts.append(rib)

        # Sorbent pad stack inside
        sorbent = s3d.at(
            s3d.material(s3d.box("sorbent_pads", 420, 420, 120), *SORBENT),
            x=0,
            y=0,
            z=820,
        )
        parts.append(sorbent)

    # Black screw-on lid (z=880..960) on revolute hinge
    with s3d.facets(12):
        lid = s3d.at(
            s3d.material(s3d.cylinder("spill_drum_lid", 620, 80), *LID_BLACK),
            x=0,
            y=0,
            z=880,
        )
    parts.append(s3d.joint("lid_hinge", lid, on=s3d.bbox(drum_body, "+Y+Z"), kind="revolute", axis="X", range=(0, 105)))

    return s3d.assembly("station_spill_kit_overpack_drum", *parts)
