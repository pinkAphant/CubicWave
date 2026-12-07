"""42U enterprise data-center server rack cabinet with 8 blades and hinged door."""
import sand3d as s3d

BLACK = ("painted_metal", "#1D2024")
DARK_STEEL = ("steel", "#2E3238")
GREEN_LED = ("light", "#2EF078")
CYAN_LED = ("light", "#38C6FF")
GLASS = ("glass", "#4A525A")

WIDTH = 640
DEPTH = 1020
HEIGHT = 2060


def build():
    parts = []
    # Leveling feet at z=0..50
    for fx in (-270, 270):
        for fy in (-450, 450):
            foot = s3d.at(s3d.material(s3d.box(f"rack_foot_{fx}_{fy}", 50, 50, 50), *DARK_STEEL), x=fx, y=fy, z=0)
            parts.append(foot)

    # Matte-black steel enclosure (z=50..2060) deeply hollowed inside & vented on sides
    cab_outer = s3d.at(s3d.material(s3d.box("server_rack_enclosure", WIDTH, DEPTH - 40, HEIGHT - 50), *BLACK), y=20, z=50)
    cab_cav = s3d.at(s3d.box("server_rack_cavity", WIDTH - 60, DEPTH - 80, HEIGHT - 120), y=-20, z=90)
    side_vent = s3d.at(s3d.box("server_rack_side_vent", WIDTH + 20, 760, 1600), y=20, z=220)
    enclosure = s3d.cut(cab_outer, cab_cav, side_vent)
    parts.append(enclosure)

    # 8 stacked 2U/4U dark steel server blades connected to enclosure rails
    for i in range(8):
        bz = 160 + i * 215
        blade = s3d.at(s3d.material(s3d.box(f"server_blade_{i + 1}", WIDTH - 54, 820, 120), *DARK_STEEL), y=-10, z=bz)
        led_mat = GREEN_LED if i % 2 == 0 else CYAN_LED
        led_bar = s3d.at(s3d.material(s3d.box(f"server_led_{i + 1}", 120, 12, 16), *led_mat), x=-120, y=-422, z=bz + 50)
        parts.extend([blade, led_bar])

    # Hinged front smoked-glass & steel door with vertical lock handle via rack_mesh_door (total Y=1020)
    d_stile_l = s3d.at(s3d.material(s3d.box("rack_door_stile_l", 44, 24, HEIGHT - 90), *BLACK), x=-294, y=-484, z=70)
    d_stile_r = s3d.at(s3d.material(s3d.box("rack_door_stile_r", 44, 24, HEIGHT - 90), *BLACK), x=294, y=-484, z=70)
    d_rail_b = s3d.at(s3d.material(s3d.box("rack_door_rail_b", 544, 24, 44), *BLACK), y=-484, z=70)
    d_rail_t = s3d.at(s3d.material(s3d.box("rack_door_rail_t", 544, 24, 44), *BLACK), y=-484, z=HEIGHT - 64)
    d_glass = s3d.at(s3d.material(s3d.box("rack_door_glass", 544, 12, HEIGHT - 178), *GLASS), y=-484, z=114)
    d_handle = s3d.at(s3d.material(s3d.box("rack_door_handle", 24, 20, 180), *DARK_STEEL), x=280, y=-500, z=960)
    door_grp = s3d.group("rack_mesh_door_grp", d_stile_l, d_stile_r, d_rail_b, d_rail_t, d_glass, d_handle)
    parts.append(s3d.joint("rack_mesh_door", door_grp, on=s3d.bbox(enclosure, "-X-Y"), kind="revolute", axis="-Z", range=(0, 120)))

    return s3d.assembly("office_server_rack_42u", *parts)
