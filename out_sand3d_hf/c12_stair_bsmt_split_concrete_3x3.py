"""c12_stair_bsmt_split_concrete_3x3: poured concrete split-level basement half-flight."""
import sand3d as s3d

CONCRETE = ("concrete", "#888985")
STEEL = ("steel", "#40464e")


def build():
    steps = []
    for k in range(10):
        w = 3000 if k == 0 else 1200
        steps.append(s3d.material(
            s3d.at(s3d.box(f"step_{k}", 240, w, 150 * (k + 1)), x=-1380 + 240 * k, z=0),
            *CONCRETE))

    landing = s3d.material(
        s3d.at(s3d.box("upper_landing", 600, 1200, 200), x=1200, z=1296), *CONCRETE)

    curbs = [
        s3d.material(
            s3d.at(s3d.box(f"cheek_curb_{i}", 1800, 150, 250), y=cy, z=810, ry=-32), *CONCRETE)
        for i, cy in enumerate((-615, 615))
    ]

    with s3d.facets(12):
        rail = s3d.material(
            s3d.at(s3d.cylinder("side_handrail", 50, 1651), x=-1300, y=615, z=581, ry=58), *STEEL)
    brackets = [
        s3d.material(
            s3d.at(s3d.box(f"rail_bracket_{i}", 30, 30, 300), x=bx, y=615, z=round(1095 + 0.625 * bx)),
            *STEEL)
        for i, bx in enumerate((-800, -400, 0))
    ]

    return s3d.assembly(
        "c12_stair_bsmt_split_concrete_3x3", *steps, landing, *curbs, rail, *brackets)
