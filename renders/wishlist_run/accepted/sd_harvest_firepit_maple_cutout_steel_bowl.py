"""Autumn maple-leaf cutout steel firepit bowl with copper bowl and glowing embers."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
COPPER = ("copper", "#9E4E28")
BARK = ("bark", "#5A3B24")
EMBER = ("light", "#FF5A1E")


def build():
    parts = []
    with s3d.facets(12):
        # 3-legged tripod ring stand (z=0..220)
        for i, (lx, ly) in enumerate(((0, -260), (-225, 130), (225, 130))):
            parts.append(s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 44, 44, 220), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.tube("stand_ring", 520, 440, 40), *STEEL), z=180))

        # Flared weathered copper fire bowl (z=220..420)
        bowl_outer = s3d.at(s3d.material(s3d.cone("copper_bowl", 340, 200, d2=560), *COPPER), z=220)
        bowl_cut = s3d.at(s3d.cone("bowl_cavity", 260, 170, d2=480), z=260)
        parts.append(s3d.cut(bowl_outer, bowl_cut))

        # Stacked bark logs and glowing embers inside bowl
        for i, (lx, ly, rz) in enumerate(((-60, -20, 25), (50, 30, -35), (0, 0, 80))):
            parts.append(s3d.at(s3d.material(s3d.box(f"fire_log_{i}", 220, 48, 48), *BARK), x=lx, y=ly, z=270, rz=rz))
        parts.append(s3d.at(s3d.material(s3d.box("ember_bed", 260, 260, 36), *EMBER), z=260))

    return s3d.assembly("sd_harvest_firepit_maple_cutout_steel_bowl", *parts)
