"""Felt bunny-ear Easter egg-hunt basket with two tall floppy pink-lined ears."""
import sand3d as s3d

FELT = ("fabric", "#EAE4D8")
PINK = ("fabric", "#F4A8C0")
EGG_GREEN = ("plastic", "#A8E68C")
EGG_BLUE = ("plastic", "#8CC8E6")
EGG_YELLOW = ("plastic", "#F5D76E")
EGG_CORAL = ("plastic", "#F08A7A")

WIDTH = 300
DEPTH = 280
HEIGHT = 420


def build():
    parts = []
    with s3d.facets(12):
        # Cylindrical felt bucket (d=220, h=180) at z=0..180
        bucket_outer = s3d.at(
            s3d.material(s3d.cylinder("felt_bucket_outer", 220, 180), *FELT),
            z=0,
        )
        bucket_cav = s3d.at(
            s3d.cylinder("felt_bucket_cav", 196, 164),
            z=16,
        )
        bucket = s3d.cut(bucket_outer, bucket_cav)
        parts.append(bucket)

        # Two tall floppy pink-lined ears rising to z=420
        for side, sx in [("left", -1), ("right", 1)]:
            ear_outer = s3d.at(
                s3d.material(s3d.cylinder(f"bunny_ear_outer_{side}", 64, 260), *FELT),
                x=sx * 68,
                y=20,
                z=160,
            )
            ear_inner = s3d.at(
                s3d.material(s3d.cylinder(f"bunny_ear_pink_{side}", 36, 240), *PINK),
                x=sx * 68,
                y=20,
                z=180,
            )
            parts.extend([ear_outer, ear_inner])

        # Overflowing colored eggs (top at z=240)
        egg_specs = [
            ("egg_green", 0, -40, 160, EGG_GREEN),
            ("egg_blue", -48, 10, 160, EGG_BLUE),
            ("egg_yellow", 48, 10, 160, EGG_YELLOW),
            ("egg_coral", 0, 48, 160, EGG_CORAL),
        ]
        for name, ex, ey, ez, mat in egg_specs:
            with s3d.facets(8):
                egg = s3d.at(
                    s3d.material(s3d.sphere(name, 64), *mat),
                    x=ex,
                    y=ey,
                    z=ez,
                )
                parts.append(egg)

    return s3d.assembly("sd_easter_basket_bunny_ear_felt_tote", *parts)
