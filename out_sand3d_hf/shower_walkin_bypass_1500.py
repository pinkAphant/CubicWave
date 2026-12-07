"""1500 mm walk-in shower with a recessed pan and twin bypass glass doors."""
import sand3d as s3d

W, D, H = 1520, 920, 2140
CERAMIC = ("ceramic", "#F4F5F6")
MARBLE = ("marble", "#E8E5DF")
STEEL = ("brushed_steel", "#B2BAC0")
CHROME = ("chrome", "#CFD6DD")
GLASS = ("glass", "#D8ECEF")


def build():
    pan = s3d.box("recessed_shower_pan", W, D, 90)
    pan = s3d.cut(pan, s3d.at(s3d.box("pan_basin_tool", 1400, 800, 60), z=40))
    parts = [s3d.at(s3d.material(pan, *CERAMIC), z=0)]
    parts.append(s3d.at(s3d.material(s3d.box("corner_bench_seat", 352, 352, 500), *CERAMIC), x=576, y=276, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("marble_back_wall", W, 60, H - 90), *MARBLE), y=430, z=90))
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.at(s3d.material(s3d.box(f"marble_side_wall_{tag}", 60, 800, H - 90), *MARBLE), x=sx * 730, y=-40, z=90))
    bottom = s3d.at(s3d.material(s3d.box("bottom_bypass_track", 1500, 60, 24), *STEEL), y=-420, z=90)
    top = s3d.at(s3d.material(s3d.box("top_bypass_track", 1500, 60, 40), *STEEL), y=-420, z=2040)
    parts += [bottom, top]
    doors = []
    for tag, x, y, axis in (("l", -360, -434, "X"), ("r", 360, -410, "-X")):
        glass = s3d.at(s3d.material(s3d.box(f"glass_door_{tag}", 750, 14, 1926), *GLASS, opacity=0.32), x=x, y=y, z=114)
        pull = s3d.at(s3d.material(s3d.box(f"door_pull_{tag}", 24, 20, 300), *CHROME), x=x + (300 if tag == "l" else -300), y=-446 if tag == "l" else -422, z=950)
        door = s3d.group(f"bypass_door_{tag}", glass, pull)
        s3d.joint(f"door_slide_{tag}", door, on=s3d.bbox(top, "-Y-Z"), kind="prismatic", axis=axis, range=(0, 700))
        doors.append(door)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rainfall_showerhead", 240, 24), *CHROME), x=-470, y=250, z=1960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mixer_valve", 100, 24), *CHROME), x=-600, y=400, z=1100, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shower_drain", 100, 12), *CHROME), x=-520, y=180, z=40))
    parts.append(s3d.material(s3d.wire("shower_riser", [(-600, 388, 1120), (-600, 388, 1990), (-600, 250, 1990), (-470, 250, 1990)], 24), *CHROME))
    return s3d.assembly("shower_walkin_bypass_1500", *parts, *doors)
