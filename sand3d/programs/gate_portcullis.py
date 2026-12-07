"""Portcullis gate: static housing with a 60 mm slot, sliding 60 mm grid.

The grid rises 1950 mm on a prismatic joint read on the housing's bottom face —
through the slot between the two head cheeks, into the masonry above.
"""
import sand3d as s3d

OW, OH, T, BAR, PITCH = 900, 2100, 200, 40, 150
GRID_T, POST, HEAD, RISE = 60, 100, 150, 1950


def grid(w=OW, h=OH, t=GRID_T):
    part = None
    n = round(w / PITCH)
    for i in range(n):
        cx = -w / 2 + PITCH * (i + 0.5)
        bar = s3d.at(s3d.box("bar", BAR, t, h), x=cx)
        part = bar if part is None else s3d.join(part, bar)
    for zc in (120, h / 2 - 30, h - 180):
        part = s3d.join(part, s3d.at(s3d.box("rail", w, t, 60), z=zc))
    return s3d.at(part, z=0)  # join rebases the frame; re-seat before the joint


def build(w=OW, h=OH):
    x = w / 2 + POST / 2
    post_l = s3d.at(s3d.box("post_left", POST, T, h + HEAD), x=-x)
    post_r = s3d.at(s3d.box("post_right", POST, T, h + HEAD), x=+x)
    # two cheeks leave a 60 mm slot: the grid passes mm for mm
    cheek = (T - GRID_T) / 2
    cheek_f = s3d.at(s3d.box("cheek_front", w + 2 * POST, cheek, HEAD),
                     y=GRID_T / 2 + cheek / 2, z=h)
    cheek_b = s3d.at(s3d.box("cheek_back", w + 2 * POST, cheek, HEAD),
                     y=-(GRID_T / 2 + cheek / 2), z=h)
    gate = grid()
    s3d.joint("gate_raise", gate, on=s3d.bbox(post_l, "-Z"),
              kind="prismatic", axis="Z", range=(0, RISE))
    return s3d.assembly("gate_portcullis", post_l, post_r, cheek_f, cheek_b, gate)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gate_portcullis_900x2100.glb")
