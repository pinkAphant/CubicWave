"""C12 3000x160x2400 mm screened-in sun-porch perimeter wall panel seated at z=0: 750 mm pine clapboard knee wall with birch sill cap, three vertical birch mullions, and fine charcoal mesh screen glazing above."""
import sand3d as s3d

W, T, H = 3000, 160, 2400
KNEE = 750
CAP = 40
SCREEN_H = H - KNEE - CAP          # 1610

PINE = ("pine", "#d7d0c1")
BIRCH = ("birch", "#f3f0e8")
MESH = ("glass", "#3b4248")


def build():
    knee = s3d.material(s3d.box("knee_wall", W, T, KNEE), *PINE)
    cap = s3d.material(s3d.at(s3d.box("sill_cap", W, T, CAP), z=KNEE), *BIRCH)
    mullions = [s3d.material(s3d.at(s3d.box("mullion", 64, 100, SCREEN_H - 60),
                                     x=x, z=KNEE + CAP), *BIRCH)
                for x in (-1000, 0, 1000)]
    screen = s3d.material(s3d.at(s3d.box("screen_mesh", W, 14, SCREEN_H - 68),
                                  z=KNEE + CAP + 4), *MESH, opacity=0.25)
    top_rail = s3d.material(s3d.at(s3d.box("top_rail", W, T, 60), z=H - 60), *BIRCH)
    return s3d.assembly("c12_porch_screen_wall_3x3", knee, cap,
                        *mullions, screen, top_rail)
