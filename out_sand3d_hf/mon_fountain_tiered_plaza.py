"""Grand 3-tier civic plaza fountain centered on 6000x6000mm C12 footprint (z=0..3400)."""
import sand3d as s3d

CONCRETE = ("concrete", "#9D9990")
MARBLE = ("marble", "#EAE4D8")
WATER = ("water", "#3DB8C9")
BRASS = ("brass", "#D8A84E")


def build():
    with s3d.facets(12):
        # Outer concrete curb ring (d=6000, h=480, inner basin recessed to z=160)
        curb_outer = s3d.cylinder("fountain_curb_outer", 6000, 480)
        curb_cut = s3d.at(s3d.cylinder("fountain_basin_cut", 5200, 340), x=0, y=0, z=160)
        curb = s3d.at(s3d.material(s3d.cut(curb_outer, curb_cut), *CONCRETE), x=0, y=0, z=0)

        basin_water = s3d.at(s3d.material(s3d.cylinder("basin_water_disc", 5200, 245), *WATER), x=0, y=0, z=165)

        # Fluted marble central pedestal + 3 stacked scalloped catch bowls
        ped_lo = s3d.at(s3d.material(s3d.cylinder("marble_pedestal_lower", 960, 1090), *MARBLE), x=0, y=0, z=150)
        bowl_1_outer = s3d.cone("bowl_1_outer", 1100, 260, d2=2800)
        bowl_1_cut = s3d.at(s3d.cone("bowl_1_cut", 900, 200, d2=2560), x=0, y=0, z=80)
        bowl_1 = s3d.at(s3d.material(s3d.cut(bowl_1_outer, bowl_1_cut), *MARBLE), x=0, y=0, z=1200)
        water_1 = s3d.at(s3d.material(s3d.cylinder("water_disc_1", 2520, 80), *WATER), x=0, y=0, z=1320)

        ped_mid = s3d.at(s3d.material(s3d.cylinder("marble_pedestal_mid", 640, 720), *MARBLE), x=0, y=0, z=1380)
        bowl_2_outer = s3d.cone("bowl_2_outer", 760, 220, d2=1800)
        bowl_2_cut = s3d.at(s3d.cone("bowl_2_cut", 600, 170, d2=1600), x=0, y=0, z=70)
        bowl_2 = s3d.at(s3d.material(s3d.cut(bowl_2_outer, bowl_2_cut), *MARBLE), x=0, y=0, z=2050)
        water_2 = s3d.at(s3d.material(s3d.cylinder("water_disc_2", 1560, 70), *WATER), x=0, y=0, z=2150)

        ped_hi = s3d.at(s3d.material(s3d.cylinder("marble_pedestal_high", 420, 580), *MARBLE), x=0, y=0, z=2200)
        bowl_3 = s3d.at(s3d.material(s3d.cone("bowl_3_top", 460, 180, d2=960), *MARBLE), x=0, y=0, z=2750)
        water_3 = s3d.at(s3d.material(s3d.cylinder("water_disc_3", 860, 60), *WATER), x=0, y=0, z=2890)

        # Translucent water-sheet cones + brass finial spire to z=3400
        sheet_1 = s3d.at(s3d.material(s3d.cone("water_sheet_1", 2900, 810, d2=2680), *WATER), x=0, y=0, z=390)
        finial = s3d.at(s3d.material(s3d.cone("brass_finial_spire", 220, 480, d2=30), *BRASS), x=0, y=0, z=2920)

    return s3d.assembly(
        "mon_fountain_tiered_plaza",
        curb,
        basin_water,
        ped_lo,
        bowl_1,
        water_1,
        ped_mid,
        bowl_2,
        water_2,
        ped_hi,
        bowl_3,
        water_3,
        sheet_1,
        finial,
    )
