"""Six-metre toll lane with a live counterweighted revolute barrier boom."""
import sand3d as s3d

POST = ("painted_metal", "#d7d9d4")
RED = ("painted_metal", "#c43d35")
WHITE = ("painted_metal", "#f2eee0")
COUNTER = ("concrete", "#666b6b")

PIECE_META = {
    "mass_kg": {"toll_barrier_hinge": 48.0},
    "roles": {"toll_barrier_hinge": "toll_lane_barrier"},
    "node_extras": {"toll_barrier_hinge": {"closedTargetRad": 0.0, "openTargetRad": 1.570796327}},
}


def build():
    post = s3d.material(s3d.at(s3d.box("barrier_post", 200, 300, 1400), x=-2900), *POST)
    parts = []
    # Eight alternating 725 mm boom segments, X -2800..3000.
    for i in range(8):
        parts.append(s3d.material(s3d.at(s3d.box(f"barrier_boom_{i}", 725, 120, 100), x=-2437.5 + i * 725, z=1350), *(RED if i % 2 == 0 else WHITE)))
    parts.append(s3d.material(s3d.at(s3d.box("barrier_counterweight", 200, 400, 400), x=-2900, z=1200), *COUNTER))
    boom = s3d.group("lane_barrier_body", *parts)
    s3d.joint("toll_barrier_hinge", boom, on=s3d.bbox(post, "+X+Z"), kind="revolute", axis="-Y", range=(0, 90))
    return s3d.assembly("c12_toll_lane_barrier_6m", post, boom)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_toll_lane_barrier_6m.glb")
