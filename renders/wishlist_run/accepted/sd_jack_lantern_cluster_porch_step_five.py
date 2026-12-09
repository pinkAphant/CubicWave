"""Five-pumpkin porch cluster with carved glowing grin faces."""
import sand3d as s3d

ORANGE = ("plastic", "#E86C1E")
AMBER = ("plastic", "#F49A28")
BARK = ("bark", "#4E6328")
GLOW = ("light", "#FFAE2E")

WIDTH = 820
DEPTH = 480
HEIGHT = 620


def build():
    parts = []
    with s3d.facets(10):
        for i, (x, y, d, h, mat) in enumerate([
            (-270, 0, 280, 240, ORANGE),
            (-135, 100, 220, 190, AMBER),
            (0, -70, 300, 260, ORANGE),
            (150, 90, 230, 200, AMBER),
            (280, -20, 260, 230, ORANGE),
        ]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"ribbed_gourd_{i}", d), *mat), x=x, y=y, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"twisted_stem_{i}", 34, 100), *BARK), x=x, y=y, z=h - 20))
            parts.append(s3d.at(s3d.material(s3d.box(f"glowing_grin_{i}", 110, 12, 24), *GLOW), x=x, y=y - d // 2 + 12, z=h // 2))
    return s3d.assembly("sd_jack_lantern_cluster_porch_step_five", *parts)
