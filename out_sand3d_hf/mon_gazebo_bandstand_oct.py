"""Octagonal town-square bandstand gazebo on 6000x6000mm C12 pad (h=4600mm)."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#9D9990")
BIRCH = ("birch", "#D9C39E")
GREEN = ("painted_metal", "#2E6A4E")
COPPER = ("copper", "#4F8F7D")


def build():
    with s3d.facets(8):
        skirt = s3d.at(s3d.material(s3d.cylinder("concrete_skirt", 5400, 650), *CONCRETE), x=0, y=0, z=0)
        deck = s3d.at(s3d.material(s3d.cylinder("birch_stage_deck", 5400, 100), *BIRCH), x=0, y=0, z=650)

    parts = [skirt, deck]

    # 3-step front staircase on +Y leading down to z=0 (step 1 outside skirt y>=2700, step 3 ends at z=640)
    parts.append(s3d.at(s3d.material(s3d.box("stair_step_1", 1800, 280, 220), *BIRCH), x=0, y=2850, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stair_step_2", 1800, 340, 220), *BIRCH), x=0, y=2600, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("stair_step_3", 1800, 340, 200), *BIRCH), x=0, y=2380, z=440))

    # 8 birch corner posts (z=750..3150) + handrails on 7 sides (leaving +Y open)
    r_post = 2420
    for i in range(8):
        ang = math.radians(i * 45 + 22.5)
        px = r_post * math.cos(ang)
        py = r_post * math.sin(ang)
        parts.append(s3d.at(s3d.material(s3d.box(f"corner_post_{i+1}", 140, 140, 2400), *BIRCH), x=px, y=py, z=750))

        # Skip +Y stair opening (between post 1 at 67.5 deg and post 2 at 112.5 deg)
        if i != 1:
            ang_next = math.radians((i + 1) * 45 + 22.5)
            nx = r_post * math.cos(ang_next)
            ny = r_post * math.sin(ang_next)
            mx = (px + nx) / 2.0
            my = (py + ny) / 2.0
            seg_len = math.hypot(nx - px, ny - py) - 80
            rz = math.degrees(math.atan2(ny - py, nx - px))
            rail_b = s3d.at(s3d.material(s3d.box(f"rail_bot_{i+1}", seg_len, 80, 80), *BIRCH), x=mx, y=my, z=820, rz=rz)
            rail_t = s3d.at(s3d.material(s3d.box(f"rail_top_{i+1}", seg_len, 100, 80), *BIRCH), x=mx, y=my, z=1620, rz=rz)
            parts.extend([rail_b, rail_t])

    # 8-facet ring beam fascia + green pagoda roof cone (d=6000) + copper cupola finial to z=4600
    with s3d.facets(8):
        fascia = s3d.at(s3d.material(s3d.cylinder("ring_beam_fascia", 5300, 250), *BIRCH), x=0, y=0, z=3150)
        roof = s3d.at(s3d.material(s3d.cone("pagoda_roof_cone", 6000, 1050, d2=600), *GREEN), x=0, y=0, z=3400)
        finial = s3d.at(s3d.material(s3d.cone("copper_cupola_finial", 500, 180, d2=80), *COPPER), x=0, y=0, z=4420)
    parts.extend([fascia, roof, finial])

    return s3d.assembly("mon_gazebo_bandstand_oct", *parts)
