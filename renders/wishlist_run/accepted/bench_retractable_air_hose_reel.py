"""Spring-retractable shop air-hose reel seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#C83428")
HOSE = ("rubber", "#D89A24")
BRASS = ("brass", "#D4A83C")


def build():
    parts = []
    # U-bracket base plate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("reel_base_plate", 240, 420, 24), *RED), z=0))
    # Twin side cheek plates
    for sx in (-108, 108):
        parts.append(s3d.at(s3d.material(s3d.box(f"reel_cheek_{sx}", 24, 380, 416), *RED), x=sx, z=24))
    # Spooled pneumatic hose drum
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_spool_drum", 260, 190), *HOSE), x=-95, z=220, ry=90))
        # Brass quick-coupler + hanging hose nozzle
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_coupler", 34, 64), *BRASS), x=120, y=-120, z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_nozzle", 22, 90), *BRASS), x=120, y=-120, z=54))
    return s3d.assembly("bench_retractable_air_hose_reel", *parts)
