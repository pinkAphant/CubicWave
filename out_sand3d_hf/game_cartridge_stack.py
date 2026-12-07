"""Stack of 4 chunky retro game cartridges (3 matte grey + 1 gold-edition on top)."""
import sand3d as s3d

GREY = ("plastic", "#B9BCB7")
GOLD = ("brass", "#D8AC42")
LABEL_DARK = ("painted_metal", "#2D323A")

W, D, H = 134, 118, 84


def build():
    parts = []
    for idx in range(4):
        cz = idx * 21
        ox = -17 + idx * 11
        oy = -17 + idx * 11
        mat = GOLD if idx == 3 else GREY
        shell = s3d.at(
            s3d.material(s3d.box(f"cartridge_shell_{idx+1}", 100, 84, 18), *mat),
            x=ox, y=oy, z=cz,
        )
        ridge = s3d.at(
            s3d.material(s3d.box(f"cartridge_ridge_{idx+1}", 92, 16, 12), *mat),
            x=ox, y=oy + 30, z=cz + 9,
        )
        parts.extend([shell, ridge])

    label = s3d.at(s3d.material(s3d.box("gold_cartridge_label", 72, 48, 10), *LABEL_DARK), x=16, y=6, z=74)
    parts.append(label)

    return s3d.assembly("game_cartridge_stack", *parts)
