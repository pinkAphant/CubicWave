"""Star-Metal Meteorite Crater 940x880x780 mm seated at z=0: scorched soil impact rim cradling a pitted iron meteorite with glowing violet cracks."""
import sand3d as s3d

SOIL = ("soil", "#483C34")
IRON = ("steel", "#384052")
GLOW = ("light", "#B868FF")


def build():
    parts = []
    with s3d.facets(8):
        crater = s3d.cone("scorched_impact_rim", 940, 220, d2=620)
        crater = s3d.cut(crater, s3d.at(s3d.cylinder("crater_bowl", 620, 200), z=40))
        parts.append(s3d.material(crater, *SOIL))
        meteorite = s3d.at(s3d.sphere("pitted_iron_meteorite", 520), z=120)
        meteorite = s3d.cut(meteorite, s3d.at(s3d.sphere("pit_a", 140), x=-140, y=-180, z=380))
        meteorite = s3d.cut(meteorite, s3d.at(s3d.sphere("pit_b", 120), x=160, y=-140, z=340))
        parts.append(s3d.material(meteorite, *IRON))
        for i, (cx, cy, cz) in enumerate(((-120, -200, 300), (110, -180, 260), (0, -230, 420))):
            parts.append(s3d.at(s3d.material(s3d.box(f"glow_crack_{i}", 24, 60, 160), *GLOW), x=cx, y=cy, z=cz, ry=15))
    return s3d.assembly("crystal_node_star_meteorite", *parts)
