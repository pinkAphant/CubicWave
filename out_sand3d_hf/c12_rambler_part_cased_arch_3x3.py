"""C12 3000x140x3000 mm interior cased wide pass-through partition seated at z=0: separate 600 mm `ceramic` (#f0ede5) drywall piers and upper beam (z=2250..3000) framing a clear 1800x2250 mm open archway aperture (explicitly open pass-through, no door leaf) trimmed with wide `birch` (#f7f5f0) jamb casing, baseboards, and top entablature."""
import sand3d as s3d

W, H = 3000, 3000
PIER_W = 600
ARCH_W = 1800
ARCH_H = 2250
CERAMIC = ("ceramic", "#f0ede5")
BIRCH = ("birch", "#f7f5f0")


def _arch_open():
    arch = s3d.material(s3d.at(s3d.box("arch_open", ARCH_W, 400, ARCH_H), z=0),
                        *CERAMIC)
    return s3d.cut(arch,
                   s3d.at(s3d.box("arch_cut", ARCH_W + 40, 440, ARCH_H + 40), z=-20))


def build():
    pier_l = s3d.material(
        s3d.at(s3d.box("pier_l", PIER_W, 140, H), x=-1200, z=0), *CERAMIC)
    pier_r = s3d.material(
        s3d.at(s3d.box("pier_r", PIER_W, 140, H), x=1200, z=0), *CERAMIC)
    arch_open = _arch_open()
    beam = s3d.material(
        s3d.at(s3d.box("arch_beam", ARCH_W, 400, H - ARCH_H), z=ARCH_H), *CERAMIC)

    casing_l = s3d.material(
        s3d.at(s3d.box("casing_l", 30, 40, H - ARCH_H), x=-1475, z=ARCH_H), *BIRCH)
    casing_r = s3d.material(
        s3d.at(s3d.box("casing_r", 30, 40, H - ARCH_H), x=1475, z=ARCH_H), *BIRCH)
    base_l = s3d.material(
        s3d.at(s3d.box("base_l", 30, 40, ARCH_H), x=-1475, z=0), *BIRCH)
    base_r = s3d.material(
        s3d.at(s3d.box("base_r", 30, 40, ARCH_H), x=1475, z=0), *BIRCH)
    entablature = s3d.material(
        s3d.at(s3d.box("entablature", 2940, 40, 30), z=H - 30), *BIRCH)

    return s3d.assembly("c12_rambler_part_cased_arch_3x3", pier_l, pier_r, arch_open,
                        beam, casing_l, casing_r, base_l, base_r, entablature)
