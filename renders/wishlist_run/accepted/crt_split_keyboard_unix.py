"""1980s Unix workstation CRT with sidecar floppy tower seated at z=0."""
import sand3d as s3d

BEIGE = ("plastic", "#D4CCB8")
DARK_BEIGE = ("plastic", "#BEB49E")
SCREEN = ("light", "#E4ECF0")
KEY_DARK = ("plastic", "#3A3E42")


def build():
    parts = []
    # Wide desktop pizza-box CPU unit (520 x 220 x 110 at y=160)
    cpu = s3d.at(s3d.material(s3d.box("unix_cpu_box", 520, 220, 110), *BEIGE), y=160, z=0)
    parts.append(cpu)

    # Sidecar floppy tower (140 x 220 x 460 at x=-190, y=-160)
    tower = s3d.at(s3d.material(s3d.box("floppy_tower", 140, 220, 460), *BEIGE), x=-190, y=-160, z=0)
    parts.append(tower)

    # Monitor chassis (340 x 220 x 350 at x=+70, y=-160, z=110)
    mon_chassis = s3d.at(s3d.material(s3d.box("crt_monitor_chassis", 340, 220, 350), *BEIGE), x=70, y=-160, z=110)
    # Recessed screen bezel + glowing white tube
    bezel = s3d.at(s3d.material(s3d.box("crt_bezel", 290, 24, 270), *DARK_BEIGE), x=70, y=-264, z=150)
    screen = s3d.at(s3d.material(s3d.box("crt_screen", 250, 14, 230), *SCREEN), x=70, y=-270, z=170)
    parts.extend([mon_chassis, bezel, screen])

    # Ergonomic keyboard (420 x 140 x 28 at y=-200, z=0)
    kbd = s3d.at(s3d.material(s3d.box("unix_keyboard", 420, 140, 28), *DARK_BEIGE), x=20, y=-200, z=0)
    parts.append(kbd)

    return s3d.assembly("crt_split_keyboard_unix", *parts)
