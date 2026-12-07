"""Countertop energy-drink single-door glass chiller (480x500x760mm)."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#1F242B")
INNER_LIGHT = ("light", "#E6F6FF")
CHROME = ("chrome", "#CCD2D8")
CAN_GREEN = ("glossy_plastic", "#3CE058")
CAN_CYAN = ("glossy_plastic", "#2CD4E0")
GLASS = ("glass", "#DDF0F4")


def build():
    cy = 10
    shell_outer = s3d.box("cooler_shell_outer", 480, 480, 760)
    shell_cut = s3d.at(s3d.box("cooler_cavity_cut", 400, 400, 560), x=0, y=-50, z=60)
    shell = s3d.at(s3d.material(s3d.cut(shell_outer, shell_cut), *DARK_METAL), x=0, y=cy, z=0)

    light_strip = s3d.at(s3d.material(s3d.box("inner_led_strip", 18, 18, 540), *INNER_LIGHT), x=-192, y=cy - 180, z=70)
    header = s3d.at(s3d.material(s3d.box("backlit_fascia_header", 440, 16, 100), *INNER_LIGHT), x=0, y=cy - 236, z=640)

    parts = [shell, light_strip, header]

    # 3 chrome wire shelves carrying slim neon-green and cyan cans
    with s3d.facets(8):
        for sz in [190, 350, 500]:
            shelf = s3d.at(s3d.material(s3d.box(f"wire_shelf_{sz}", 406, 360, 10), *CHROME), x=0, y=cy - 10, z=sz)
            parts.append(shelf)
            for i, cx in enumerate([-135, -45, 45, 135]):
                cmat = CAN_GREEN if (i % 2 == 0) else CAN_CYAN
                can = s3d.at(s3d.material(s3d.cylinder(f"can_{sz}_{i}", 54, 118), *cmat), x=cx, y=cy - 60, z=sz + 10)
                parts.append(can)

    # Framed glass front door hinged on front-left jamb
    door_glass = s3d.at(s3d.material(s3d.box("mini_cooler_door_glass", 420, 16, 560), *GLASS), x=0, y=cy - 242, z=60)
    door_handle = s3d.at(s3d.material(s3d.box("mini_cooler_door_handle", 16, 16, 110), *CHROME), x=180, y=cy - 252, z=290)
    door_grp = s3d.group("mini_cooler_door_group", door_glass, door_handle)
    s3d.joint(
        "mini_cooler_door",
        door_grp,
        on=s3d.bbox(shell, "-X-Y-Z"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )

    return s3d.assembly("bodega_counter_drink_cooler", *parts, door_grp)
