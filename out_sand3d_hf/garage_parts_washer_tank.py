"""Red recirculating garage solvent parts-washer tank with hinged safety lid."""
import sand3d as s3d

RED = ("painted_metal", "#C62B24")
STEEL = ("brushed_steel", "#AEB6BE")
BLACK = ("plastic", "#24282C")
CHROME = ("chrome", "#D4DCE2")

WIDTH = 780
DEPTH = 560
HEIGHT = 940


def build():
    parts = []
    # Four angle-steel red legs at z=0..640
    for lx in (-350, 350):
        for ly in (-230, 230):
            leg = s3d.at(
                s3d.material(s3d.box(f"washer_leg_{lx}_{ly}", 44, 44, 640), *RED),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(leg)

    # Lower drip shelf (z=180..204)
    drip_shelf = s3d.at(
        s3d.material(s3d.box("washer_drip_shelf", 740, 500, 24), *RED),
        z=180,
    )
    parts.append(drip_shelf)

    # Deeply hollowed red steel wash tub (760 x 520 x 280 mm) at z=640..920
    tub_outer = s3d.at(
        s3d.material(s3d.box("washer_wash_tub", 760, 520, 280), *RED),
        z=640,
    )
    tub_cav = s3d.at(
        s3d.box("washer_tub_cavity", 710, 470, 250),
        z=670,
    )
    wash_tub = s3d.cut(tub_outer, tub_cav)
    parts.append(wash_tub)

    # Perforated brushed_steel work grate inside tub
    grate = s3d.at(
        s3d.material(s3d.box("washer_work_grate", 690, 450, 14), *STEEL),
        z=760,
    )
    # Side solvent pump housing on -X (reaching total width 780 mm)
    pump = s3d.at(
        s3d.material(s3d.box("washer_solvent_pump", 60, 160, 140), *BLACK),
        x=-370,
        z=500,
    )
    parts.extend([grate, pump])

    # Curved chrome flexible rinse nozzle
    with s3d.facets(8):
        nozzle_v = s3d.at(
            s3d.material(s3d.cylinder("washer_nozzle_stem", 18, 160), *CHROME),
            x=-280,
            y=160,
            z=774,
        )
        nozzle_tip = s3d.at(
            s3d.material(s3d.cylinder("washer_nozzle_tip", 18, 110), *CHROME),
            x=-280,
            y=160,
            z=920,
            rx=115,
        )
        parts.extend([nozzle_v, nozzle_tip])

    # Safety lid hinged along the back edge (+Y) via washer_lid_hinge
    lid_panel = s3d.at(
        s3d.material(s3d.box("washer_safety_lid", 760, 520, 20), *RED),
        z=920,
    )
    lid_lip = s3d.at(
        s3d.material(s3d.box("washer_lid_handle", 160, 56, 16), *BLACK),
        y=-272,
        z=922,
    )
    lid_group = s3d.group("washer_lid_group", lid_panel, lid_lip)
    lid_joint = s3d.joint(
        "washer_lid_hinge",
        lid_group,
        on=s3d.bbox(wash_tub, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 88),
    )
    parts.append(lid_joint)

    return s3d.assembly("garage_parts_washer_tank", *parts)
