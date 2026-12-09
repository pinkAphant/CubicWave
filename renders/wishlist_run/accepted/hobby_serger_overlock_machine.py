"""4-thread overlock serger sewing machine with tall thread tree."""
import sand3d as s3d

WHITE = ("plastic", "#F4F4F0")
CHROME = ("chrome", "#D8DEE6")
RED = ("fabric", "#D42626")
BLUE = ("fabric", "#2A68C8")
YELLOW = ("fabric", "#FFCA3A")
GREEN = ("fabric", "#24A848")


def build():
    parts = []
    # Base bed (340 x 280 x 110)
    parts.append(s3d.at(s3d.material(s3d.box("serger_base", 340, 280, 110), *WHITE), z=0))
    # Vertical right pillar + top arm
    parts.append(s3d.at(s3d.material(s3d.box("serger_pillar", 110, 220, 210), *WHITE), x=115, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("serger_top_arm", 340, 200, 90), *WHITE), z=230))
    # Telescoping chrome thread antenna
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("thread_antenna", 16, 180), *CHROME), x=115, y=40, z=320))
        # 4 colored thread cone spools on antenna
        for i, mat in enumerate((RED, BLUE, YELLOW, GREEN)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"spool_{i}", 34, 36, d2=14), *mat), x=115, y=40, z=320 + i * 42))
    asm = s3d.assembly("hobby_serger_overlock_machine", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
