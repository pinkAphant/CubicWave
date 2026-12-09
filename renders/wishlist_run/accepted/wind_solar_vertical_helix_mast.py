"""Helical Savonius vertical wind turbine mast with three-tier yellow spiral vanes."""
import math
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
POLE = ("brushed_steel", "#92989E")
VANE = ("painted_metal", "#D4A624")

W, D, H = 850, 850, 2850


def build():
    parts = []
    # Bolted steel baseplate at z=0
    baseplate = s3d.at(s3d.material(s3d.box("baseplate", 850, 850, 40), *STEEL), z=0)
    parts.append(baseplate)

    # Slim brushed_steel pole (z=40..2850)
    with s3d.facets(16):
        pole = s3d.at(s3d.material(s3d.cylinder("center_pole", 110, 2810), *POLE), z=40)
        parts.append(pole)

    # Three-tier twisted yellow spiral scoop vanes (d=850)
    for tier in range(3):
        z0 = 420 + tier * 780
        for v_idx in range(3):
            ang0 = v_idx * 120
            pts = []
            for i in range(5):
                t = i / 4.0
                r = 140 + t * 285
                a = math.radians(ang0 + t * 110)
                pts.append((int(r * math.cos(a)), int(r * math.sin(a))))
            for i in range(4, -1, -1):
                t = i / 4.0
                r = 140 + t * 285 - 24
                a = math.radians(ang0 + t * 110 + 14)
                pts.append((int(r * math.cos(a)), int(r * math.sin(a))))
            vane = s3d.at(
                s3d.material(s3d.extrude(f"vane_t{tier}_{v_idx}", s3d.poly(pts), 22), *VANE),
                z=z0,
            )
            parts.append(vane)

    return s3d.assembly("wind_solar_vertical_helix_mast", *parts)
