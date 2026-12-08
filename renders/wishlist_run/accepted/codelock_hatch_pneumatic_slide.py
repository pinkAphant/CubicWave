"""codelock_hatch_pneumatic_slide — 1600x340x2250 mm bi-parting pneumatic bulkhead door."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
LEAF = ("painted_metal", "#707880")
CHROME = ("chrome", "#C6CDD4")
AMBER = ("light", "#FFB830")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def _c(name, d, h, mat, x=0, y=0, z=0, rx=0, ry=0):
    return s3d.at(s3d.material(s3d.cylinder(name, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry)


def build():
    p = []
    # chamfered steel gantry frame
    p.append(_b("frame_post_l", 120, 340, 2250, STEEL, x=-740))
    p.append(_b("frame_post_r", 120, 340, 2250, STEEL, x=740))
    p.append(_b("frame_lintel", 1600, 340, 160, STEEL, z=2090))
    p.append(_b("frame_sill", 1360, 340, 60, STEEL))
    # top hydraulic cylinders
    with s3d.facets(10):
        for sx, tag in ((-1, "l"), (1, "r")):
            p.append(_c(f"pneu_cyl_{tag}", 90, 420, CHROME, x=sx * 420, z=2160))
            p.append(_c(f"pneu_cap_{tag}", 110, 60, STEEL, x=sx * 420, z=2190))
    # twin interlocking chevron leaves
    for sx, tag, jname in ((-1, "l", "pneu_l_slide"), (1, "r", "pneu_r_slide")):
        leaf = []
        leaf.append(_b(f"leaf_{tag}_panel", 660, 60, 2030, LEAF, x=sx * 340, z=60))
        leaf.append(_b(f"leaf_{tag}_chev_a", 300, 20, 60, STEEL, x=sx * 340, y=-40, z=1500, ry=sx * 35))
        leaf.append(_b(f"leaf_{tag}_chev_b", 300, 20, 60, STEEL, x=sx * 340, y=-40, z=1300, ry=sx * 35))
        leaf.append(_b(f"leaf_{tag}_chev_c", 300, 20, 60, STEEL, x=sx * 340, y=-40, z=1100, ry=sx * 35))
        leaf.append(_b(f"leaf_{tag}_edge", 40, 70, 2030, STEEL, x=sx * 20, z=60))
        leaf.append(_b(f"leaf_{tag}_status", 60, 20, 120, AMBER, x=sx * 340, y=-40, z=1900))
        leaf = s3d.group(f"leaf_{tag}_group", *leaf)
        s3d.joint(jname, leaf, on=s3d.bbox(p[0], "+X-Z"),
                  kind="prismatic", axis="X", range=(0, 480))
        p.append(leaf)
    return s3d.assembly("codelock_hatch_pneumatic_slide", *p)
