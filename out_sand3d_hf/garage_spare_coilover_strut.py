"""Lootable automotive coilover suspension strut with safety-yellow spring coils."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B4BCC4")
CHROME = ("chrome", "#D8E0E8")
YELLOW = ("painted_metal", "#E8B820")
DARK_ALUM = ("aluminium", "#363A40")


def build():
    parts = []
    # Lower clevis fork mount at z=0..64
    clevis_base = s3d.at(
        s3d.material(s3d.box("strut_clevis_base", 64, 56, 64), *DARK_ALUM),
        z=0,
    )
    parts.append(clevis_base)

    # Anodized brushed_steel threaded shock damper tube (z=64..320)
    with s3d.facets(8):
        damper = s3d.at(
            s3d.material(s3d.cylinder("strut_damper_tube", 68, 256), *STEEL),
            z=64,
        )
        # Chrome piston rod (z=320..540)
        piston_rod = s3d.at(
            s3d.material(s3d.cylinder("strut_piston_rod", 32, 220), *CHROME),
            z=320,
        )
        parts.extend([damper, piston_rod])

    # Lower spring perch collar
    with s3d.facets(8):
        perch = s3d.at(
            s3d.material(s3d.cylinder("strut_spring_perch", 136, 22), *DARK_ALUM),
            z=210,
        )
        parts.append(perch)

    # 6 stacked thick safety-yellow coil spring torus rings (d=130, d_wire=18, facets(6) for budget)
    with s3d.facets(6):
        for i in range(6):
            coil = s3d.at(
                s3d.material(s3d.torus(f"strut_coil_ring_{i + 1}", 130, 18), *YELLOW),
                z=232 + i * 48,
            )
            parts.append(coil)

    # Twin vertical retainer tie-bars connecting coil rings to spring perch and top hat
    for side, sx in [("left", -60), ("right", 60)]:
        tie = s3d.at(
            s3d.material(s3d.box(f"strut_spring_guide_{side}", 12, 12, 320), *DARK_ALUM),
            x=sx,
            z=225,
        )
        parts.append(tie)

    # Dark aluminium 3-bolt top strut mount hat (160 mm dia, top at z=580 mm)
    with s3d.facets(8):
        top_hat = s3d.at(
            s3d.material(s3d.cylinder("strut_top_mount_hat", 160, 40), *DARK_ALUM),
            z=540,
        )
        parts.append(top_hat)

    return s3d.assembly("garage_spare_coilover_strut", *parts)
