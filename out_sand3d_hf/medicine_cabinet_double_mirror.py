"""Double-door frameless beveled mirror medicine cabinet 840x150x720mm."""
import sand3d as s3d

W, D, H = 840, 150, 720
ALU = ("aluminium", "#C4CCD2")
GLASS = ("glass", "#D6E4EC")


def build():
    carcass = s3d.box("cabinet_carcass", W, D, H)
    cavity = s3d.at(s3d.box("cavity_tool", 800, D, 680), y=-10, z=20)
    carcass = s3d.cut(carcass, cavity)
    s3d.material(carcass, *ALU)
    s3d.at(carcass, z=0)

    divider = s3d.at(s3d.material(s3d.box("center_divider", 10, 130, 672), *ALU), z=24)
    shelves = []
    for i, z in enumerate((220, 450)):
        for x in (-202, 202):
            sh = s3d.at(
                s3d.material(s3d.box(f"shelf_{i}_{'l' if x < 0 else 'r'}", 400, 130, 8), *ALU),
                x=x, z=z)
            shelves.append(sh)

    doors = []
    for tag, x, axis in (("l", -208, "-Z"), ("r", 208, "Z")):
        backer = s3d.at(s3d.material(s3d.box(f"mirror_backer_{tag}", 416, 20, 712), *ALU), x=x, y=-63, z=4)
        glass = s3d.at(s3d.material(s3d.box(f"mirror_glass_{tag}", 412, 4, 706), *GLASS), x=x, y=-70, z=7)
        door = s3d.group(f"mirror_door_{tag}_leaf", backer, glass)
        anchor = "-X-Z" if tag == "l" else "+X-Z"
        s3d.joint(f"mirror_door_{tag}", door, on=s3d.bbox(carcass, anchor),
                  kind="revolute", axis=axis, range=(0, 105))
        doors.append(door)

    return s3d.assembly("medicine_cabinet_double_mirror", carcass, divider, *shelves, *doors)
