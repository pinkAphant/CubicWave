"""Bench-and-rail radiation calibration jig with shielded source and sliding probe cradle."""
import sand3d as s3d

ALU = ("aluminium", "#9EA4AA")
STEEL = ("steel", "#4A4E54")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    # Tripod legs seated at z=0
    for lx, ly in ((-300, -200), (300, -200), (0, 200)):
        parts.append(s3d.at(s3d.material(s3d.box(f"tripod_leg_{lx}_{ly}", 44, 44, 760), *ALU), x=lx, y=ly, z=0))

    # Optical rail track at z=760..800
    parts.append(s3d.at(s3d.material(s3d.box("optical_rail_track", 720, 120, 40), *ALU), x=0, y=0, z=760))

    # Shielded steel source collimator block at one end
    parts.append(s3d.at(s3d.material(s3d.box("source_collimator_block", 180, 160, 220), *STEEL), x=-240, y=0, z=800))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("source_aperture", 48, 60), *DARK), x=-150, y=0, z=910, ry=90))

    # Sliding probe cradle at other end
    parts.append(s3d.at(s3d.material(s3d.box("probe_cradle_base", 140, 140, 60), *DARK), x=240, y=0, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("probe_cradle_arm", 40, 40, 240), *ALU), x=240, y=0, z=860))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("probe_detector_tube", 64, 160), *STEEL), x=240, y=-80, z=1080, rx=90))

    return s3d.assembly("hazmat_geiger_calibration_stand", *parts)
