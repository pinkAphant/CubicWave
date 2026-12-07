"""C12 1500x140x950 mm white `birch` (#f3f0e8) porch/deck railing section with a clear
900 mm walkthrough gate opening seated at z=0.

Flanking end newel posts and short rail stubs, plus a real hinged matching picket
gate leaf with black `painted_metal` (#262a2e) strap hinges and thumb latch on a
`porch_gate_hinge` revolute joint, range (0, 110).
"""
import sand3d as s3d

W, D, H = 1500, 140, 950
OW = 900                          # clear gate opening, centred
POST = 120
WHITE = ("birch", "#f3f0e8")
BLACK = ("painted_metal", "#262a2e")

PIECE_META = {"mass_kg": {"porch_gate_hinge": 12.0}}


def build():
    parts = []

    # flanking end newel posts
    for sx in (-1, 1):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"newel_post_{'w' if sx < 0 else 'e'}", POST, D, H),
                   x=sx * (W / 2 - POST / 2), z=0), *WHITE))

    # short rail stubs between posts and the gate opening
    stub_top_w = None
    for sx in (-1, 1):
        tag = "w" if sx < 0 else "e"
        xc = sx * (OW / 2 + (W / 2 - POST - OW / 2) / 2)   # +-540
        top = s3d.material(s3d.at(s3d.box(f"stub_top_{tag}", 180, 40, 60), x=xc, z=830), *WHITE)
        parts.append(top)
        if sx < 0:
            stub_top_w = top
        parts.append(s3d.material(
            s3d.at(s3d.box(f"stub_bot_{tag}", 180, 40, 60), x=xc, z=150), *WHITE))
        for j, px in enumerate((-40, 40)):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"stub_picket_{tag}_{j}", 36, 30, 620), x=xc + px, z=210), *WHITE))

    # --- hinged picket gate leaf (880 wide, z = 100..820), hinge on the west stub ---
    leaf = []
    for sx in (-1, 1):
        leaf.append(s3d.material(
            s3d.at(s3d.box(f"gate_stile_{'w' if sx < 0 else 'e'}", 60, 40, 720),
                   x=sx * 410, z=100), *WHITE))
    leaf.append(s3d.material(s3d.at(s3d.box("gate_rail_top", 760, 40, 60), z=760), *WHITE))
    leaf.append(s3d.material(s3d.at(s3d.box("gate_rail_bot", 760, 40, 60), z=100), *WHITE))
    for k in range(5):
        leaf.append(s3d.material(
            s3d.at(s3d.box(f"gate_picket_{k}", 36, 30, 600), x=-304 + 152 * k, z=160), *WHITE))
    for j, zc in enumerate((180, 850)):
        leaf.append(s3d.material(
            s3d.at(s3d.box(f"strap_hinge_{j}", 120, 24, 36), x=-450, z=zc), *BLACK))
    leaf.append(s3d.material(
        s3d.at(s3d.box("thumb_latch", 40, 24, 90), x=430, y=-28, z=800), *BLACK))
    gate = s3d.group("gate_leaf", *leaf)
    s3d.joint("porch_gate_hinge", gate, on=s3d.bbox(stub_top_w, "+X+Z"),
              kind="revolute", axis="Z", range=(0, 110))
    parts.append(gate)

    return s3d.assembly("c12_porch_railing_gate_1500", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_porch_railing_gate_1500.glb")
