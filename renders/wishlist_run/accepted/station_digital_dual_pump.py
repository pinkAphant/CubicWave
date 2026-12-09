"""station_digital_dual_pump — 940x620x2180 mm modern dual-sided gas dispenser."""
import sand3d as s3d

CREAM = ("painted_metal", "#EAE8E0")
RED = ("painted_metal", "#C82824")
GREEN = ("light", "#48FF88")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D8DEE6")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    parts = []
    # island pedestal with recessed front/back nozzle bays
    parts.append(_b("island_base", 940, 620, 120, CREAM))
    parts.append(_b("island_body", 900, 560, 1560, CREAM, z=120))
    parts.append(_b("nozzle_bay_front", 300, 60, 420, RUBBER, y=-280, z=760))
    parts.append(_b("nozzle_bay_back", 300, 60, 420, RUBBER, y=280, z=760))
    # red canopy valance crown
    parts.append(_b("canopy_valance", 940, 620, 180, RED, z=1680))
    parts.append(_b("valance_trim", 950, 630, 40, CREAM, z=1660))
    # twin LCD price screens on front/back
    for sy, tag in ((-290, "f"), (290, "b")):
        parts.append(_b(f"lcd_screen_{tag}", 420, 24, 260, GREEN, y=sy, z=1300))
        parts.append(_b(f"lcd_bezel_{tag}", 460, 16, 300, RUBBER, y=sy * 0.97, z=1280))
    # twin hanging rubber hoses
    with s3d.facets(8):
        for sx, tag in ((-1, "l"), (1, "r")):
            parts.append(s3d.at(s3d.material(
                s3d.torus(f"fuel_hose_{tag}", 220, 34), *RUBBER),
                x=sx * 470, y=0, z=1000, ry=90))
            parts.append(_b(f"hose_nozzle_{tag}", 60, 60, 200, CHROME,
                            x=sx * 470, z=880))
    return s3d.assembly("station_digital_dual_pump", *parts)
