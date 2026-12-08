"""Vice City `glass` (#d4eef4) water pipe seated at z=0 with glowing `light` (#ff44cc) pink-and-cyan LED base puck and `chrome` (#c4ccd4) stem."""
import sand3d as s3d

GLASS = ("glass", "#d4eef4")
PINK = ("light", "#ff44cc")
CYAN = ("light", "#22e8ff")
CHROME = ("chrome", "#c4ccd4")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("led_puck", 146, 24), *PINK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("puck_cyan_ring", 132, 12), *CYAN), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("bulb", 118, 150, d2=42), *GLASS), z=36))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_stem", 28, 120), *CHROME), z=186))
        parts.append(s3d.at(s3d.material(s3d.torus("mouth_ring", 48, 12), *CHROME), z=306))
    return s3d.assembly("bong_neon_vice_glow", *parts)
