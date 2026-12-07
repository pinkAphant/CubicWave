"""Heavy loose roll of silver duct tape lying flat at z=0 (124x124x52mm)."""
import sand3d as s3d

SILVER = ("glossy_plastic", "#B5BCC4")
BIRCH = ("birch", "#A88156")


def build():
    with s3d.facets(8):
        tape_ring = s3d.at(
            s3d.material(s3d.tube("duct_tape_ring", 124, 90, 52), *SILVER),
            x=0,
            y=0,
            z=0,
        )
        core_ring = s3d.at(
            s3d.material(s3d.tube("birch_core_ring", 90, 76, 50), *BIRCH),
            x=0,
            y=0,
            z=1,
        )

    # Tiny 10mm thick peeled start tab tucked flush on the side
    peel_tab = s3d.at(
        s3d.material(s3d.box("peeled_start_tab", 10, 26, 46), *SILVER),
        x=57,
        y=16,
        z=3,
        rz=-12,
    )

    return s3d.assembly("desk_tape_roll_duct", tape_ring, core_ring, peel_tab)
