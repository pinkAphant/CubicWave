"""Three-bottle chrome lounge lava-lamp stand with glowing rockets."""
import sand3d as s3d

CHROME = ("chrome", "#C0C8D0")
GLASS = ("glass", "#D8EEF4")
PINK = ("light", "#FF4E8A")
CYAN = ("light", "#48E8FF")


def build():
    parts = []
    with s3d.facets(8):
        # Shared chrome lounge base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("chrome_base", 320, 24), *CHROME), z=0)
        parts.append(base)

        # Three tall glass rocket bottles (d=120, h=320)
        for idx, (bx, by, mat) in enumerate(((-100, 0, PINK), (0, 0, CYAN), (100, 0, PINK))):
            bottle = s3d.at(s3d.material(s3d.cylinder(f"rocket_glass_{idx}", 120, 320), *GLASS), x=bx, y=by, z=24)
            glow = s3d.at(s3d.material(s3d.cylinder(f"rocket_glow_{idx}", 96, 220), *mat), x=bx, y=by, z=24)
            parts.extend([bottle, glow])

    return s3d.assembly("fx_lava_lamp_trio", *parts)
