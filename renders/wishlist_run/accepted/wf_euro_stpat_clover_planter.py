"""Coopered oak half-barrel planter overflowing with shamrocks."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
SOIL = ("soil", "#3D2B1F")
LEAF = ("leaf", "#24A148")

WIDTH = 540
DEPTH = 540
HEIGHT = 460


def build():
    parts = []
    # 12-facet oak stave tub (540 x 540 x 320 at z=0)
    with s3d.facets(12):
        tub_outer = s3d.at(
            s3d.material(s3d.cylinder("oak_stave_tub", 540, 320), *OAK),
            x=0,
            y=0,
            z=0,
        )
        tub_cav = s3d.at(
            s3d.cylinder("tub_cavity", 460, 280),
            x=0,
            y=0,
            z=60,
        )
        tub = s3d.cut(tub_outer, tub_cav)
        parts.append(tub)

        # Soil bed inside tub
        soil_bed = s3d.at(
            s3d.material(s3d.cylinder("soil_bed", 456, 220), *SOIL),
            x=0,
            y=0,
            z=60,
        )
        parts.append(soil_bed)

    # Lush green clover tufts overflowing the rim (z = 280..460)
    with s3d.facets(6):
        for idx, (cx, cy, cz, d) in enumerate([
            (0, 0, 360, 180),
            (-140, -110, 320, 140),
            (140, -110, 320, 140),
            (-130, 130, 330, 150),
            (130, 130, 330, 150),
            (-190, 0, 290, 120),
            (190, 0, 290, 120),
            (0, -190, 290, 120),
            (0, 190, 290, 120),
        ]):
            tuft = s3d.at(
                s3d.material(s3d.sphere(f"clover_tuft_{idx}", d), *LEAF),
                x=cx,
                y=cy,
                z=cz,
            )
            parts.append(tuft)

    return s3d.assembly("wf_euro_stpat_clover_planter", *parts)
