"""Twin-tank festival water-blaster backpack with coiled hose nozzle."""
import sand3d as s3d

FRAME = ("plastic", "#22262C")
PINK = ("plastic", "#E0287A")
CYAN = ("plastic", "#00B4D8")
HOSE = ("rubber", "#1E2228")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Base frame plate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("backpack_base_frame", 340, 220, 24), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("backpack_spine", 120, 48, 480), *FRAME), y=80, z=24))

    # Twin pressurized reservoirs (translucent pink & cyan)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("reservoir_pink", 140, 420), *PINK), x=-95, y=-20, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reservoir_cyan", 140, 420), *CYAN), x=95, y=-20, z=24))
        # Top caps
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap_pink", 148, 36), *FRAME), x=-95, y=-20, z=444))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap_cyan", 148, 36), *FRAME), x=95, y=-20, z=444))

    # Straps connecting tanks to spine
    for sx in (-95, 95):
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_{sx}", 44, 100, 32), *FRAME), x=sx, y=40, z=320))

    # Coiled hose nozzle on side (max X = 190 -> 380 mm total width)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("hose_coil", 110, 24), *HOSE), x=135, y=-20, z=220, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nozzle_wand", 32, 180), *BRASS), x=174, y=-20, z=220, ry=90))

    return s3d.assembly("wf_holi_backpack_twin_blaster", *parts)
