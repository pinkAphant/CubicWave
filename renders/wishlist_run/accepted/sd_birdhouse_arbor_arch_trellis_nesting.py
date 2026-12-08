"""Spring garden arbor with hanging birdhouses seated at z=0: 1450x520x2150 mm oak lattice arch draped with leaf wisteria and plastic blossoms, suspending two pine pastel birdhouses."""
import sand3d as s3d

OAK = ("oak", "#8F643E")
LEAF = ("leaf", "#4E8234")
BLOSSOM = ("plastic", "#B888E8")
PINE = ("pine", "#F4D0DC")
ROOF = ("painted_metal", "#6B4A6B")
BRASS = ("brass", "#D8A84E")


def _bh(name, x, y, z, w, d, h, roof_h, mat):
    box = s3d.material(s3d.box(name + "_box", w, d, h), *mat)
    box = s3d.at(box, x=x, y=y, z=z)
    roof = s3d.material(s3d.wedge(name + "_roof", w + 24, d + 24, roof_h), *ROOF)
    roof = s3d.at(roof, x=x, y=y, z=z + h)
    return [box, roof]


def build():
    parts = []
    # oak lattice arch: two posts + arched top beam
    for sx in (-650, 650):
        parts.append(s3d.material(s3d.box(f"arch_post_{sx}", 90, 90, 1900), *OAK))
        parts.append(s3d.at(s3d.material(s3d.box(f"post_foot_{sx}", 150, 150, 60), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("arch_beam", 1450, 90, 90), *OAK), z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("arch_crown", 1450, 60, 60), *OAK), z=2090))
    # lattice cross bars between posts
    for i, zc in enumerate((500, 900, 1300)):
        parts.append(s3d.at(s3d.material(s3d.box(f"lattice_bar_{i}", 1210, 40, 40), *OAK), z=zc))
    # leaf wisteria garlands + plastic blossoms draped on the beam
    for i, gx in enumerate((-450, 0, 450)):
        parts.append(s3d.at(s3d.material(s3d.box(f"wisteria_{i}", 260, 120, 120), *LEAF), x=gx, z=1820))
        parts.append(s3d.at(s3d.material(s3d.box(f"blossom_{i}", 120, 120, 120), *BLOSSOM), x=gx, y=-60, z=1760))
    # two hanging pastel pine birdhouses
    for i, hx in enumerate((-300, 300)):
        parts += _bh(f"birdhouse_{i}", hx, 0, 1300, 220, 220, 260, 120, PINE)
        parts.append(s3d.at(s3d.material(s3d.box(f"hang_rod_{i}", 20, 20, 340), *BRASS), x=hx, z=1560))
    return s3d.assembly("sd_birdhouse_arbor_arch_trellis_nesting", *parts)
