"""c12_stair_bsmt_concrete_3x3: monolithic cast-concrete straight basement staircase."""
import sand3d as s3d

CONCRETE = ("concrete", "#888985")
GALV = ("steel", "#8d949c")


def build():
    treads = []
    for k in range(15):
        t = s3d.at(s3d.box(f"tread_{k}", 200, 1100, 200 * (k + 1)), x=1400 - 200 * k, z=0)
        treads.append(s3d.material(s3d.chamfer(t, 10, "top"), *CONCRETE))

    landing = s3d.material(
        s3d.at(s3d.box("top_landing", 400, 3000, 200), x=-1296, z=2790), *CONCRETE)
    curb = s3d.material(
        s3d.at(s3d.box("side_curb_stringer", 3000, 150, 250), y=615, z=1500, ry=45), *CONCRETE)

    with s3d.facets(12):
        rail = s3d.material(
            s3d.at(s3d.cylinder("pipe_handrail", 50, 2263), x=800, y=615, z=1350, ry=-45), *GALV)
    brackets = [
        s3d.material(
            s3d.at(s3d.box(f"rail_bracket_{i}", 40, 40, 281), x=bx, y=615, z=1844 - bx), *GALV)
        for i, bx in enumerate((-600, -200, 200, 600))
    ]

    return s3d.assembly(
        "c12_stair_bsmt_concrete_3x3", *treads, landing, curb, rail, *brackets)
