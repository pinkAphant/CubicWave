"""Classic step-sequencer drum machine: 460x290x64 mm."""
import sand3d as s3d

CHASSIS = ("painted_metal", "#23262C")
RUBBER = ("rubber", "#1B1D21")
RED = ("glossy_plastic", "#D42626")
ORANGE = ("glossy_plastic", "#FF924C")
YELLOW = ("glossy_plastic", "#FFCA3A")
WHITE = ("glossy_plastic", "#F4F4F0")
LED = ("light", "#FF4242")


def build():
    parts = []
    # Main chassis (460 x 290 x 64)
    parts.append(s3d.at(s3d.material(s3d.box("chassis", 460, 290, 64), *CHASSIS), z=0))

    # 16 step buttons (4x4 grid)
    for r in range(4):
        for c in range(4):
            mat = RED if r == 0 else (ORANGE if r == 1 else (YELLOW if r == 2 else WHITE))
            parts.append(s3d.at(s3d.material(s3d.box(f"step_{r}_{c}", 28, 22, 10), *mat), x=-160 + c * 42, y=-90 + r * 34, z=64))

    # 12 rotary knobs (3x4)
    with s3d.facets(8):
        for r in range(3):
            for c in range(4):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"knob_{r}_{c}", 22, 16), *RUBBER), x=40 + c * 42, y=-70 + r * 48, z=64))

    # Tempo LED
    parts.append(s3d.at(s3d.material(s3d.box("tempo_led", 14, 14, 10), *LED), x=-160, y=100, z=64))

    return s3d.assembly("hobby_drum_machine_808_style", *parts)
