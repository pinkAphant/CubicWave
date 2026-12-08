"""Stylized low-poly kinetic wind-spinner totem with twin copper pinwheels."""
import sand3d as s3d

STEEL = ("steel", "#C4CCD4")
COPPER = ("copper", "#C4723C")
NEON = ("light", "#FF42B8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("totem_base", 920, 120), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("totem_mast", 120, 2630), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("mast_orb", 180), *NEON), z=2570))

    # Twin counter-rotating copper spoked pinwheel rotors
    for rz in (1450, 2050):
        parts.append(s3d.at(s3d.material(s3d.cylinder(f"rotor_hub_{rz}", 140, 80), *COPPER), z=rz))
        for i in range(4):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"rotor_blade_{rz}_{i}", 320, 24, 140), *COPPER),
                    x=220 if i % 2 == 0 else -220,
                    y=120 if i < 2 else -120,
                    z=rz,
                    rz=i * 90,
                )
            )

    return s3d.assembly("ev_rave_totem_kinetic_wind_spinner", *parts)
