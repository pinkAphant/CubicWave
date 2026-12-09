"""station_ev_fast_charger_pedestal — 560x420x1860 mm DC fast-charging EV pedestal.

Sleek painted_metal (#eae8e0) column with a dark painted_metal (#242628) head,
a glowing cyan status halo, touch screen, and a heavy liquid-cooled rubber cable
coiled on its side holster.
"""
import sand3d as s3d

CREAM = ("painted_metal", "#eae8e0")
DARK = ("painted_metal", "#242628")
CYAN = ("light", "#42e8ff")
RUBBER = ("rubber", "#1e2024")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("base_plinth", 420, 60), *DARK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("status_halo", 300, 40), *CYAN), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("column_body", 260, 1300), *CREAM), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("head_cap", 300, 460), *DARK), z=1400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_crown", 220, 60), *CYAN), z=1800))
        # side holster arm + coiled liquid-cooled cable
        parts.append(s3d.at(s3d.material(s3d.box("holster_arm", 120, 90, 60), *DARK), x=170, z=1100))
        parts.append(s3d.at(s3d.material(s3d.torus("cable_coil", 220, 44), *RUBBER), x=230, z=980, ry=90))
        parts.append(s3d.at(s3d.material(s3d.torus("cable_coil_2", 220, 44), *RUBBER), x=230, z=900, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("charge_plug", 70, 120), *RUBBER), x=230, z=760))
    # touch screen on the column front
    parts.append(s3d.at(s3d.material(s3d.box("touch_screen", 200, 20, 260), *CYAN), y=-135, z=1150))
    return s3d.assembly("station_ev_fast_charger_pedestal", *parts)
