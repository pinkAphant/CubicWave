"""Wall-mounted wide-angle convex bodega security mirror."""
import sand3d as s3d

MOUNT_DARK = ("painted_metal", "#2A2D32")
CHROME = ("chrome", "#E0E6EC")
RUBBER = ("rubber", "#1B1D20")


def build():
    # Wall mounting flange at +Y (y=+108..+130)
    flange = s3d.at(
        s3d.material(s3d.box("wall_mount_flange", 140, 22, 140), *MOUNT_DARK),
        x=0,
        y=119,
        z=190,
    )
    offset_arm = s3d.at(
        s3d.material(s3d.box("steel_offset_arm", 36, 170, 36), *MOUNT_DARK),
        x=0,
        y=34,
        z=242,
    )
    back_plate = s3d.at(
        s3d.material(s3d.box("mirror_back_hub", 160, 24, 160), *MOUNT_DARK),
        x=0,
        y=-20,
        z=180,
    )

    # Faceted dome chrome reflective mirror dish (d=500, h=110) + chunky rubber bumper gasket (d=520)
    with s3d.facets(16):
        mirror_dish = s3d.at(
            s3d.material(s3d.dome("convex_chrome_mirror", 500, 110), *CHROME),
            x=0,
            y=-20,
            z=260,
            rx=90,
        )
        bumper = s3d.at(
            s3d.material(s3d.tube("rubber_bumper_gasket", 520, 486, 28), *RUBBER),
            x=0,
            y=-16,
            z=260,
            rx=90,
        )

    return s3d.assembly(
        "bodega_convex_security_mirror",
        flange,
        offset_arm,
        back_plate,
        mirror_dish,
        bumper,
    )
