"""Aluminum liquid-nitrogen bio-sample dry shipper with rubber bumpers and side handles."""
import sand3d as s3d

ALU = ("aluminium", "#ADB3B9")
RUBBER = ("rubber", "#222426")
PLUG = ("plastic", "#2A68B8")


def build():
    parts = []
    with s3d.facets(18):
        # Protective rubber bumper base ring seated at z=0
        bumper_base = s3d.at(
            s3d.material(s3d.cylinder("bumper_base_ring", 480, 48), *RUBBER),
            z=0,
        )
        # Ribbed aluminum outer shell
        shell = s3d.at(
            s3d.material(s3d.cylinder("shipper_outer_shell", 420, 520), *ALU),
            z=48,
        )
        # Upper rubber bumper ring
        bumper_top = s3d.at(
            s3d.material(s3d.cylinder("bumper_top_ring", 460, 44), *RUBBER),
            z=568,
        )
        # Lockable neck collar and hinged plug cap (reaches z=680)
        neck_collar = s3d.at(
            s3d.material(s3d.cylinder("neck_collar", 220, 48), *ALU),
            z=612,
        )
        plug_cap = s3d.at(
            s3d.material(s3d.cylinder("neck_plug_cap", 160, 20), *PLUG),
            z=660,
        )
        parts.extend([bumper_base, shell, bumper_top, neck_collar, plug_cap])

    # Twin side bail handles (spanning exact 480 mm width)
    for side, hx in [("left", -224), ("right", 224)]:
        handle = s3d.at(
            s3d.material(s3d.box(f"bail_handle_{side}", 32, 140, 240), *RUBBER),
            x=hx,
            z=240,
        )
        parts.append(handle)

    return s3d.assembly("hazmat_bio_cryo_shipper", *parts)
