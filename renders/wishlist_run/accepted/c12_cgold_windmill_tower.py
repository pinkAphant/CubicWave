"""Royal cobalt and leaf-gold lattice wind turbine tower with three-blade rotor."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("painted_metal", "#E0B441")
STEEL = ("steel", "#343A40")

WIDTH = 1400
DEPTH = 1400
HEIGHT = 2400


def build():
    parts = []
    # 4 corner lattice legs (100 x 100 x 1800 at z=0)
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-550, -550), (550, -550), (-550, 550), (550, 550))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tower_leg_{i}", 100, 1800), *COBALT), x=lx, y=ly, z=0))

    # 3 horizontal gold tie rings (z=500, 1000, 1500)
    with s3d.facets(8):
        for i, rz in enumerate((500, 1000, 1500)):
            parts.append(s3d.at(s3d.material(s3d.torus(f"tie_ring_{i}", 1100, 40), *GOLD), z=rz))

    # Octagonal cobalt nacelle housing (z=1800..2100)
    with s3d.facets(8):
        nacelle = s3d.at(s3d.material(s3d.cylinder("nacelle_housing", 420, 300), *COBALT), y=150, z=1950, rx=90)
        parts.append(nacelle)

    # Gold rotor hub + 3 blades spanning 1400 mm wide
    with s3d.facets(8):
        hub = s3d.at(s3d.material(s3d.cylinder("rotor_hub", 220, 160), *GOLD), y=-140, z=1950, rx=90)
        parts.append(hub)

    for i, angle in enumerate((0, 120, 240)):
        blade = s3d.at(s3d.material(s3d.box(f"rotor_blade_{i}", 120, 24, 620), *GOLD), y=-220, z=1950, ry=angle)
        parts.append(blade)

    return s3d.assembly("c12_cgold_windmill_tower", *parts)
