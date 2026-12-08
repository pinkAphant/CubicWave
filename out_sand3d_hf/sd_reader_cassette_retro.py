import sand3d as s3d

CREAM = ("plastic", "#E8DFCE")
STEEL = ("steel", "#4A4E56")
DARK = ("plastic", "#303238")

LENGTH = 84
WIDTH = 54
HEIGHT = 14


def build():
    shell = s3d.at(s3d.material(s3d.extrude("mini_cassette_shell", s3d.rect(84, 54, chamfer=4), 10), *CREAM), z=0)
    slot_tool = s3d.at(s3d.box("microsd_side_slot_tool", 12, 3, 8), x=22, y=-26, z=1)
    shell = s3d.cut(shell, slot_tool)
    s3d.material(shell, *CREAM)
    parts = [shell]
    with s3d.facets(8):
        for side, x in (("left", -18), ("right", 18)):
            parts.append(s3d.at(s3d.material(s3d.tube(f"{side}_steel_reel_ring", 22, 12, 10), *STEEL), x=x, z=4))
    window = s3d.at(s3d.material(s3d.box("cassette_center_window", 14, 18, 10), *DARK), z=4)
    parts.append(window)
    return s3d.assembly("sd_reader_cassette_retro", *parts)
