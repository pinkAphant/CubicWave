"""Heritage granite curb beam with fluted cast-iron bollards and guard bars."""
import sand3d as s3d

GRANITE = ("rock", "#928e86")
IRON = ("steel", "#292e34")
BAR = ("steel", "#383e45")
PIECE_META = {"colliderMode": "trimesh"}


def panel(name, pts_xz, y0, y1, material):
    ob = s3d.at(s3d.extrude(name, s3d.poly(pts_xz), y1 - y0), rx=90, y=y1)
    return s3d.material(ob, *material)


def build():
    beam = s3d.material(
        s3d.at(s3d.box("granite_curb_beam", 3000, 500, 150), z=0), *GRANITE)
    parts = [s3d.chamfer(beam, 25)]
    for i, cx in enumerate((-1000, 0, 1000)):
        with s3d.facets(10):
            base = s3d.at(s3d.cylinder(f"bollard_base_{i}", 180, 60), x=cx, z=150)
            shaft = s3d.at(s3d.cone(f"bollard_shaft_{i}", 140, 600, d2=110),
                           x=cx, z=210)
            collar = s3d.at(s3d.cylinder(f"bollard_collar_{i}", 160, 40),
                            x=cx, z=810)
            neck = s3d.at(s3d.cylinder(f"bollard_neck_{i}", 100, 60), x=cx, z=850)
            ball = s3d.at(s3d.sphere(f"bollard_ball_{i}", 100), x=cx, z=860)
        for ob in (base, shaft, collar, neck, ball):
            parts.append(s3d.material(ob, *IRON))
    for i, (x0, x1) in enumerate(((-950, -50), (50, 950))):
        mid = (x0 + x1) / 2
        parts.append(panel(f"guard_bar_{i}_a",
                           [(x0, 772), (mid, 712), (mid, 748), (x0, 808)],
                           -18, 18, BAR))
        parts.append(panel(f"guard_bar_{i}_b",
                           [(mid, 712), (x1, 772), (x1, 808), (mid, 748)],
                           -18, 18, BAR))
    return s3d.assembly("c12_cobble_curb_bollard_3x1", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_curb_bollard_3x1.glb")
