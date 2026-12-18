"""Bright festival hydration station with four bottle-filler spigots."""
import sand3d as s3d

CYAN = ("painted_metal", "#38BDF8")
CHROME = ("chrome", "#DCE2E8")
DARK = ("painted_metal", "#172535")
WHITE = ("painted_metal", "#F4F7FA")


def build():
    parts = [
        s3d.at(s3d.material(s3d.box("station_plinth", 520, 520, 60), *DARK), z=0),
        s3d.at(s3d.material(s3d.box("water_column", 340, 340, 1260), *CYAN), z=60),
        s3d.at(s3d.material(s3d.box("drip_grate", 420, 180, 24), *CHROME), y=-220, z=760),
        s3d.at(s3d.material(s3d.box("free_water_cube", 420, 420, 200), *WHITE), z=1320),
    ]
    for i, x in enumerate((-120, -40, 40, 120)):
        parts.append(s3d.at(s3d.material(s3d.box(f"filler_spigot_{i}", 34, 70, 90), *CHROME), x=x, y=-190, z=850))
        parts.append(s3d.at(s3d.material(s3d.box(f"push_button_{i}", 46, 24, 46), *DARK), x=x, y=-176, z=980))
    return s3d.assembly("fest_water_bottle_refill_totem", *parts)
