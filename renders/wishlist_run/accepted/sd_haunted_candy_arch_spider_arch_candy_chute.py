"""Halloween candy-chute arch with angled PVC slide pipe and glowing target funnel."""
import sand3d as s3d

METAL = ("painted_metal", "#6B2E9E")
PIPE = ("plastic", "#E86A1E")
GLOW = ("light", "#6BFF5E")

WIDTH = 1400
DEPTH = 620
HEIGHT = 2050


def build():
    parts = []
    # Painted metal arched gantry frame (1400 x 620 x 2050)
    for side, sx in [("left", -640), ("right", 640)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_post_{side}", 120, 120, 1720), *METAL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_foot_{side}", 120, 620, 40), *METAL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("arch_crown", 1400, 120, 120), *METAL), z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("arch_crest", 240, 120, 210), *METAL), z=1840))

    # Angled 120 mm PVC slide pipe descending from gantry to glowing target funnel
    with s3d.facets(10):
        chute = s3d.material(s3d.cylinder("candy_chute_pipe", 120, 1480), *PIPE)
        parts.append(s3d.at(chute, x=0, y=220, z=1720, rx=72))

        funnel = s3d.material(s3d.cone("target_funnel", 120, 220, d2=320), *GLOW)
        parts.append(s3d.at(funnel, x=0, y=-180, z=0))

    return s3d.assembly("sd_haunted_candy_arch_spider_arch_candy_chute", *parts)
