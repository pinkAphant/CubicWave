"""Open-top U-shaped galvanized corrugated steel basement egress window well (1500x960x1350 mm) seated at z=0: 12-facet curved half-oval retaining shell open on the +Y wall side with horizontal corrugation ribs, integral floor with crushed rock drainage bed, rolled top rim collar, and four bolted escape ladder rungs."""
import sand3d as s3d

W, D, H = 1500, 960, 1350
WALL_H = 1290
FLOOR_T = 110
STEEL = ("steel", "#9ea5ad")
DARK = ("steel", "#555c64")
ROCK = ("rock", "#7c7a74")


def _back(name, h, y0=0):
    return s3d.at(s3d.box(name, W + 400, 1200, h + 400), y=y0 + 600, z=-100)


def build():
    with s3d.facets(12):
        outer = s3d.extrude("well_shell_outer", s3d.ellipse(1420, 1840), WALL_H)
        inner = s3d.at(s3d.extrude("well_shell_void", s3d.ellipse(1300, 1720), WALL_H - FLOOR_T + 10),
                       z=FLOOR_T)
        shell = s3d.material(s3d.cut(outer, inner, _back("shell_back_cut", WALL_H)), *STEEL)
        parts = [shell]
        # horizontal corrugation ribs (proud rings, set between ladder rungs)
        for i, zr in enumerate((250, 650, 1050)):
            rib = s3d.extrude("well_rib_%d" % i, s3d.ellipse(1503, 1920), 50)
            rib = s3d.cut(rib,
                          s3d.at(s3d.extrude("rib_void", s3d.ellipse(1380, 1700), 60), z=-5),
                          _back("rib_back_cut", 50, y0=-8))
            parts.append(s3d.at(s3d.material(rib, *STEEL), z=zr))
        # rolled top rim collar seated on the wall top
        rim = s3d.extrude("well_rim", s3d.ellipse(1503, 1920), 60)
        rim = s3d.cut(rim,
                      s3d.at(s3d.extrude("rim_void", s3d.ellipse(1380, 1700), 70), z=-5),
                      _back("rim_back_cut", 60, y0=-16))
        parts.append(s3d.at(s3d.material(rim, *STEEL), z=WALL_H))
        # crushed rock drainage bed on the shell floor
        bed = s3d.extrude("well_drain_bed", s3d.ellipse(1290, 1710), 110)
        bed = s3d.cut(bed, _back("bed_back_cut", 110, y0=-24))
        parts.append(s3d.at(s3d.material(bed, *ROCK), z=FLOOR_T))
        # four bolted escape ladder rungs on the outer curve
        for i, zr in enumerate((350, 650, 950, 1250)):
            rung = s3d.material(
                s3d.at(s3d.cylinder("well_rung_%d" % i, 34, 420), ry=90, x=-210, y=-935, z=zr),
                *DARK)
            parts.append(rung)
    return s3d.assembly("egress_well_corrugated_1500", *parts)
