"""Horizontal wall-mounted flying broomstick with twin steel cradles."""
import sand3d as s3d

STEEL = ("steel", "#2D3138")
WALNUT = ("walnut", "#5C3A22")
BRASS = ("brass", "#D4A23E")
PINE = ("pine", "#C29B4E")


def build():
    parts = []
    with s3d.facets(10):
        # Two steel cradle brackets seated at z=0
        for side, cx in [("left", -320), ("right", 320)]:
            base = s3d.at(
                s3d.material(s3d.box(f"cradle_base_{side}", 110, 180, 16), *STEEL),
                x=cx,
                y=0,
                z=0,
            )
            arm = s3d.at(
                s3d.material(s3d.box(f"cradle_arm_{side}", 44, 44, 110), *STEEL),
                x=cx,
                y=0,
                z=16,
            )
            parts.extend([base, arm])

        # Curved walnut broom handle along X (x=-625..+125)
        handle = s3d.at(
            s3d.material(s3d.cylinder("broom_handle", 34, 750), *WALNUT),
            x=-625,
            y=0,
            z=145,
            ry=90,
        )
        # Brass collar band
        collar = s3d.at(
            s3d.material(s3d.cylinder("brass_collar", 56, 48), *BRASS),
            x=125,
            y=0,
            z=145,
            ry=90,
        )
        # Sweeping pine straw tail (x=173..+625)
        straw = s3d.at(
            s3d.material(s3d.cone("straw_tail", 48, 452, d2=150), *PINE),
            x=173,
            y=0,
            z=145,
            ry=90,
        )
        parts.extend([handle, collar, straw])

    return s3d.assembly("sd_witch_broom_wall_rack_mounted", *parts)
