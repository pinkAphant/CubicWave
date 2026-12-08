"""Gothic haunted pipe organ with dual keybeds, pedalboard, and 15 brass pipes."""
import sand3d as s3d

WALNUT = ("walnut", "#321F18")
IVORY = ("plastic", "#EAE6DA")
EBONY = ("plastic", "#1E2024")
BRASS = ("brass", "#B88C38")

WIDTH = 1380
DEPTH = 680
HEIGHT = 2150


def build():
    parts = []
    # Carved walnut console cabinet (1380 x 680 x 920 at z=0)
    console = s3d.at(s3d.material(s3d.box("walnut_console_cabinet", WIDTH, DEPTH, 920), *WALNUT), z=0)
    parts.append(console)

    # Dual keybeds (ivory & ebony) + foot pedalboard
    with s3d.facets(8):
        for k_idx, (k_mat, k_y, k_z) in enumerate([(IVORY, -180, 920), (EBONY, -280, 920)]):
            keybed = s3d.at(s3d.material(s3d.box(f"keybed_{k_idx}", 1180, 120, 36), *k_mat), y=k_y, z=k_z)
            parts.append(keybed)

        pedalboard = s3d.at(s3d.material(s3d.box("foot_pedalboard", 960, 220, 44), *EBONY), y=-220, z=4)
        parts.append(pedalboard)

        # 15 graduated brass vertical organ pipes (z=920..2150)
        for p_idx in range(15):
            px = -602 + p_idx * 86
            ph = 1230 - (p_idx % 5) * 110
            pipe = s3d.at(s3d.material(s3d.cylinder(f"brass_pipe_{p_idx}", 64, ph), *BRASS), x=px, y=180, z=920)
            parts.append(pipe)

    return s3d.assembly("sd_haunted_pipe_organ_gothic_spooky_console", *parts)
