"""Galvanized steel basement egress window well (1500x960x1400 mm) seated at z=0 with operable walk-safe bar-grate cover: corrugated half-oval retaining shell with rock drainage bed and escape rungs, topped at z=1350..1400 by a welded dark steel grate lid hinged along the +Y wall lip via s3d.joint('egress_grate_hinge', kind='revolute', axis='X', range=(0, 95))."""
import sand3d as s3d

W, D, H = 1500, 960, 1400
SHELL_H = 1350
FLOOR_T = 110
STEEL = ("steel", "#9ea5ad")
DARK = ("steel", "#383d44")
RUNG = ("steel", "#555c64")
ROCK = ("rock", "#7c7a74")


def _back(name, h, y0=0):
    return s3d.at(s3d.box(name, W + 400, 1200, h + 400), y=y0 + 600, z=-100)


def build():
    with s3d.facets(12):
        outer = s3d.extrude("well_shell_outer", s3d.ellipse(1420, 1840), SHELL_H)
        inner = s3d.at(s3d.extrude("well_shell_void", s3d.ellipse(1300, 1720), SHELL_H - FLOOR_T + 10),
                       z=FLOOR_T)
        shell = s3d.material(s3d.cut(outer, inner, _back("shell_back_cut", SHELL_H)), *STEEL)
        parts = [shell]
        for i, zr in enumerate((250, 650, 1050)):
            rib = s3d.extrude("well_rib_%d" % i, s3d.ellipse(1503, 1920), 50)
            rib = s3d.cut(rib,
                          s3d.at(s3d.extrude("rib_void", s3d.ellipse(1380, 1700), 60), z=-5),
                          _back("rib_back_cut", 50, y0=-8))
            parts.append(s3d.at(s3d.material(rib, *STEEL), z=zr))
        bed = s3d.extrude("well_drain_bed", s3d.ellipse(1290, 1710), 110)
        bed = s3d.cut(bed, _back("bed_back_cut", 110, y0=-24))
        parts.append(s3d.at(s3d.material(bed, *ROCK), z=FLOOR_T))
        for i, zr in enumerate((350, 650, 950, 1250)):
            rung = s3d.material(
                s3d.at(s3d.cylinder("well_rung_%d" % i, 34, 420), ry=90, x=-210, y=-935, z=zr),
                *RUNG)
            parts.append(rung)
    frame = s3d.material(s3d.box("grate_frame", 1400, 960, 50), *DARK)
    frame = s3d.cut(frame, s3d.at(s3d.box("grate_frame_void", 1280, 840, 60), z=-5))
    frame = s3d.at(frame, y=-480, z=SHELL_H)
    bars = []
    for i in range(6):
        bar = s3d.material(
            s3d.at(s3d.box("grate_bar_%d" % i, 30, 840, 40), x=-525 + i * 210, y=-480, z=SHELL_H + 5),
            *DARK)
        bars.append(bar)
    grate = s3d.group("egress_grate_lid", frame, *bars)
    s3d.joint("egress_grate_hinge", grate, on=s3d.bbox(shell, "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
    return s3d.assembly("egress_well_grate_1500", *parts, grate)
