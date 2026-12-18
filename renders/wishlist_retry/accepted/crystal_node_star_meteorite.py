"""Star-Metal Meteorite Crater 940x880x780 mm seated at z=0: scorched soil impact rim cradling a pitted steel iron meteorite with glowing violet cracks."""
import sand3d as s3d

SOIL = ("soil", "#483C34")
STEEL = ("steel", "#384052")
GLOW = ("light", "#B868FF")


def build():
    with s3d.facets(8):
        # Scorched impact crater rim (hollowed soil bowl)
        rim_outer = s3d.at(s3d.cylinder("crater_rim_outer", 940, 220), z=0)
        rim_cut = s3d.at(s3d.cylinder("crater_rim_cut", 660, 220), z=40)
        crater_rim = s3d.material(s3d.cut(rim_outer, rim_cut), *SOIL)

        # Pitted iron meteorite core seated inside crater
        meteorite = s3d.at(s3d.material(s3d.sphere("iron_meteorite", 480), *STEEL), z=40)

        # Glowing violet crystal spires erupting from meteorite crown
        spire_main = s3d.at(s3d.material(s3d.cone("violet_spire_main", 160, 740, d2=20), *GLOW), z=40)
        spire_l = s3d.at(s3d.material(s3d.cone("violet_spire_left", 110, 460, d2=16), *GLOW), x=-180, y=40, z=180, ry=22)
        spire_r = s3d.at(s3d.material(s3d.cone("violet_spire_right", 110, 420, d2=16), *GLOW), x=180, y=-40, z=180, ry=-22)

    return s3d.assembly("crystal_node_star_meteorite", crater_rim, meteorite, spire_main, spire_l, spire_r)
