"""bodega_atm_machine — 540x660x1520 mm freestanding corner-store ATM."""
import sand3d as s3d

CHAR = ("painted_metal", "#292E35")
SILVER = ("painted_metal", "#BAC2CA")
STEEL = ("brushed_steel", "#AEB6BE")
BLUE = ("light", "#3A9BFF")
GREEN = ("light", "#2ECC71")
BLACK = ("plastic", "#1A1D20")


def build():
    parts = []
    # armored lower vault cabinet
    vault = s3d.at(s3d.box("vault_cabinet", 540, 660, 860), z=0)
    vault_void = s3d.at(s3d.box("vault_inner_void_cut", 460, 560, 700), z=60)
    vault = s3d.cut(vault, vault_void)
    parts.append(s3d.material(vault, *CHAR))
    # heavy hinged vault service door + static hinge bar + lock
    door = s3d.at(s3d.box("vault_door", 500, 26, 800), y=-306, z=30)
    door = s3d.material(door, *CHAR)
    hinge = s3d.at(s3d.box("vault_hinge_bar", 30, 40, 800), x=-250, y=-290, z=34)
    hinge = s3d.material(hinge, *STEEL)
    lock = s3d.at(s3d.cylinder("vault_lock", 50, 30), x=200, y=-285, z=430, rx=90)
    leaf = s3d.group("vault_leaf", door, s3d.material(lock, *STEEL))
    s3d.joint("atm_vault_door", leaf, on=s3d.bbox(vault, "-X-Y-Z"),
              kind="revolute", axis="Z", range=(0, 105))
    parts.append(hinge)
    parts.append(leaf)

    # upper user console with recessed screen cavity
    console = s3d.at(s3d.box("user_console", 540, 660, 500), z=860)
    screen_cav = s3d.at(s3d.box("screen_cavity_cut", 340, 44, 220), y=-326, z=1120)
    console_void = s3d.at(s3d.box("console_inner_void_cut", 400, 560, 300), z=900)
    console = s3d.cut(console, screen_cav, console_void)
    for sy in (-1, 1):
        for i in range(4):
            pocket = s3d.at(s3d.box(f"btn_pocket_cut_{sy}_{i}", 50, 20, 38),
                            x=sy * 225, y=-322, z=1068 + i * 60)
            console = s3d.cut(console, pocket)
    keypad_recess = s3d.at(s3d.box("keypad_recess_cut", 300, 20, 168), x=0, y=-322, z=946)
    console = s3d.cut(console, keypad_recess)
    parts.append(s3d.material(console, *SILVER))
    # glowing screen on the cavity back wall
    parts.append(s3d.material(
        s3d.at(s3d.box("atm_screen", 300, 10, 180), y=-304, z=1140), *BLUE))
    # 8 side function buttons seated in their pockets
    for sy, tag in ((-1, "l"), (1, "r")):
        for i in range(4):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"function_button_{tag}_{i}", 48, 19, 37),
                       x=sy * 225, y=-322, z=1069 + i * 60), *BLACK))

    # sloped PIN keypad pad + keys
    parts.append(s3d.material(
        s3d.at(s3d.box("keypad_pad", 300, 60, 90), y=-286, z=950), *STEEL))
    for i in range(12):
        bx = -100 + (i % 3) * 100
        bz = 952 + (i // 3) * 38
        parts.append(s3d.material(
            s3d.at(s3d.box(f"key_{i}", 60, 20, 28), x=bx, y=-322, z=bz), *BLACK))

    # card reader bezel, receipt slot, bill dispenser
    parts.append(s3d.material(
        s3d.at(s3d.box("card_reader", 180, 30, 34), y=-312, z=1330), *GREEN))
    parts.append(s3d.material(
        s3d.at(s3d.box("receipt_slot", 160, 16, 16), y=-312, z=1260), *BLACK))
    parts.append(s3d.material(
        s3d.at(s3d.box("bill_dispenser", 260, 40, 70), y=-306, z=880), *BLACK))

    # glowing marquee
    parts.append(s3d.material(
        s3d.at(s3d.box("atm_marquee", 540, 660, 160), z=1360), *GREEN))
    return s3d.assembly("bodega_atm_machine", *parts)
