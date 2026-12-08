"""Blue expedition waterproof HDPE dry barrel with galvanized lever-lock rim and grab handles."""
import sand3d as s3d

PLASTIC = ("plastic", "#245C96")
STEEL = ("steel", "#8C9298")


def build():
    parts = []
    with s3d.facets(18):
        # Tapered HDPE drum (d=380, h=600)
        drum = s3d.at(
            s3d.material(s3d.cone("hdpe_dry_drum", 360, 600, d2=380), *PLASTIC),
            z=0,
        )
        # Galvanized lever-lock rim ring at z=600..640
        rim = s3d.at(
            s3d.material(s3d.tube("lever_lock_rim", 410, 364, 40), *STEEL),
            z=600,
        )
        parts.extend([drum, rim])

    # Twin side grab handles (x=+/-205 -> total width 410 mm)
    for side, hx in [("left", -205), ("right", 205)]:
        handle = s3d.at(
            s3d.material(s3d.box(f"grab_handle_{side}", 16, 120, 24), *STEEL),
            x=hx,
            z=420,
        )
        parts.append(handle)

    return s3d.assembly("wasteland_waterproof_dry_barrel", *parts)
