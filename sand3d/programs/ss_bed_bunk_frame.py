"""ss_bed_bunk_frame: 900 x 2000 x 1800 two-deck bunk, 85 kg dynamic prop.

Slate bunk_frame joins four 80 x 80 x 1800 posts (x +-410, y +-960) with two
deck rail pairs 60 x 1840 x 60 butting the post inner faces (x +-420; lower
z 270..330, upper z 1530..1590). Fabric mattresses 780 x 1840 x 120 (8 mm top
chamfer) sit in the cradles (lower z 330..450, upper z 1590..1710). Steel
guards 60 x 1840 x 210 (x +-420, z 1590..1800) continue the upper rails past
the mattress tops to the 1800 datum, butting the post inner faces. No cuts.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")
FABRIC = ("fabric", "#cfd6d2")
STEEL = ("steel", "#a8abb0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bunk_frame",
    "mass_kg": {"bunk_frame": 85.0},
    "root_extras": {"propRole": "bed_bunk_frame", "socketType": "prop", "contactDots": []},
}


def build():
    frame = s3d.material(
        s3d.at(s3d.box("bunk_frame", 80, 80, 1800), x=410, y=960), *SLATE)
    frame = s3d.join(
        frame,
        s3d.material(s3d.at(s3d.box("post_hn", 80, 80, 1800), x=410, y=-960), *SLATE),
        s3d.material(s3d.at(s3d.box("post_fh", 80, 80, 1800), x=-410, y=960), *SLATE),
        s3d.material(s3d.at(s3d.box("post_fn", 80, 80, 1800), x=-410, y=-960), *SLATE),
        s3d.material(s3d.at(s3d.box("rail_lo_head", 60, 1840, 60), x=420, z=270), *SLATE),
        s3d.material(s3d.at(s3d.box("rail_lo_foot", 60, 1840, 60), x=-420, z=270), *SLATE),
        s3d.material(s3d.at(s3d.box("rail_hi_head", 60, 1840, 60), x=420, z=1530), *SLATE),
        s3d.material(s3d.at(s3d.box("rail_hi_foot", 60, 1840, 60), x=-420, z=1530), *SLATE),
    )

    matt_lo = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("bunk_mattress_lo", 780, 1840, 120), z=330), 8, "top"),
        *FABRIC)
    matt_hi = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("bunk_mattress_hi", 780, 1840, 120), z=1590), 8, "top"),
        *FABRIC)

    guard = s3d.material(
        s3d.at(s3d.box("bunk_guard", 60, 1840, 210), x=420, z=1590), *STEEL)
    guard = s3d.join(
        guard,
        s3d.material(s3d.at(s3d.box("guard_foot", 60, 1840, 210), x=-420, z=1590), *STEEL),
    )

    return s3d.assembly("ss_bed_bunk_frame", frame, matt_lo, matt_hi, guard)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_bed_bunk_frame_0.9x2x1.8.glb")
