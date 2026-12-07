"""mon_art_kinetic_wind_vane — 2600x2600x4800 mm kinetic civic wind-sculpture tower.

Stepped octagonal concrete base, tapered brushed-steel mast, and a pivoting
counterbalanced copper & cobalt twin-crescent kinetic rotor on a real revolute
joint (vane_spin, axis Z) atop the mast collar.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#8f8f88")
STEEL = ("brushed_steel", "#a8b0b8")
COPPER = ("copper", "#b0703a")
COBALT = ("painted_metal", "#1f4fa8")

HUB_Z = 3950  # rotor hub height


def _crescent(name, z, rz, color):
    """Horizontal half-torus crescent, tips at x=+-1300, wire d=160."""
    with s3d.facets(12):
        arc = s3d.torus(name, 2440, 160)
    cut = s3d.at(s3d.box(f"{name}_half_cut", 3000, 1600, 400), y=-800)
    arc = s3d.cut(arc, cut)
    return s3d.at(arc, z=z, rz=rz)


def build():
    with s3d.facets(8):
        base_lo = s3d.material(s3d.at(s3d.cylinder("base_step_low", 1400, 250), z=0), *CONCRETE)
        base_hi = s3d.material(s3d.at(s3d.cylinder("base_step_high", 1000, 200), z=250), *CONCRETE)

    # tapered brushed-steel mast d=240..130, z=450..3200
    with s3d.facets(12):
        mast = s3d.material(
            s3d.at(s3d.cone("tapered_mast", 240, 2750, d2=130), z=450), *STEEL)
        collar = s3d.material(
            s3d.at(s3d.cylinder("mast_collar", 210, 130), z=3130), *STEEL)

    # pivoting twin-crescent rotor (grouped rigid link on the vane_spin joint)
    with s3d.facets(12):
        hub_rod = s3d.material(
            s3d.at(s3d.cylinder("rotor_hub_rod", 110, 1540), z=3180), *COPPER)
        hub = s3d.material(s3d.at(s3d.sphere("rotor_hub", 260), z=HUB_Z - 130), *COPPER)
        crescent_lo = _crescent("crescent_copper", 4380, 0, COPPER)
        crescent_hi = _crescent("crescent_cobalt", 4640, 90, COBALT)
    # spokes tying each crescent arc back to the hub rod
    spoke_lo = s3d.at(s3d.box("spoke_copper", 44, 1300, 44), y=610, z=4358)
    spoke_hi = s3d.at(s3d.box("spoke_cobalt", 1300, 44, 44), x=-610, z=4618)
    # counterbalance fin hung under the copper crescent tip
    fin = s3d.at(s3d.box("counterweight_fin", 150, 60, 380), x=-1215, y=0, z=4040)
    rotor = s3d.group(
        "kinetic_rotor",
        hub_rod, hub,
        s3d.material(spoke_lo, *COPPER), s3d.material(crescent_lo, *COPPER),
        s3d.material(spoke_hi, *COBALT), s3d.material(crescent_hi, *COBALT),
        s3d.material(fin, *COBALT),
    )

    s3d.joint("vane_spin", rotor, on=s3d.bbox(collar, "+Z"),
              kind="revolute", axis="Z", range=(-180, 180))

    return s3d.assembly("mon_art_kinetic_wind_vane", base_lo, base_hi, mast, collar, rotor)
