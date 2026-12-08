"""Sealed cylindrical steel savings tin with slotted lid hasp and hanging mini padlock."""
import sand3d as s3d

STEEL_BLUE = ("painted_metal", "#2D5A9E")
BRASS = ("brass", "#D6B04A")
DARK_STEEL = ("steel", "#363B42")


def build():
    parts = []
    with s3d.facets(22):
        # Main cylindrical tin body (z=0..128)
        tin_body = s3d.at(
            s3d.material(s3d.cylinder("savings_tin_body", 98, 128), *STEEL_BLUE),
            z=0,
        )
        # Top lid rim (z=128..140)
        lid_rim = s3d.at(
            s3d.material(s3d.cylinder("savings_tin_lid", 98, 12), *STEEL_BLUE),
            z=128,
        )
        parts.extend([tin_body, lid_rim])

    # Slotted lid hasp on top (z=140..148)
    hasp = s3d.at(
        s3d.material(s3d.box("lid_hasp_slot", 48, 14, 8), *DARK_STEEL),
        x=0,
        y=0,
        z=140,
    )
    parts.append(hasp)

    # Hanging brass mini padlock on front (-Y)
    lock_body = s3d.at(
        s3d.material(s3d.box("mini_padlock_body", 26, 12, 28), *BRASS),
        x=0,
        y=-43,
        z=68,
    )
    with s3d.facets(8):
        lock_shackle = s3d.at(
            s3d.material(s3d.torus("mini_padlock_shackle", 20, 6), *BRASS),
            x=0,
            y=-43,
            z=92,
            rx=90,
        )
    parts.extend([lock_body, lock_shackle])

    return s3d.assembly("bank_cylinder_padlock", *parts)
