"""Towering jazz acoustic upright double bass in steel floor stand (680x540x1880mm)."""
import sand3d as s3d

STAND = ("steel", "#24272B")
WALNUT = ("walnut", "#8C4B20")
EBONY = ("walnut", "#231B16")
BIRCH = ("birch", "#E2C99E")
STEEL = ("brushed_steel", "#C4CCD2")
BRASS = ("brass", "#D8A84E")


def build():
    # Heavy rubber-padded steel floor stand at z=0 (540mm deep)
    stand_base = s3d.at(s3d.material(s3d.box("bass_stand_base", 520, 540, 30), *STAND), x=0, y=0, z=0)
    stand_upright = s3d.at(s3d.material(s3d.box("bass_stand_upright", 60, 60, 480), *STAND), x=0, y=140, z=30)
    stand_yoke = s3d.at(s3d.material(s3d.box("bass_stand_yoke", 360, 140, 30), *STAND), x=0, y=80, z=490)

    # Brushed_steel endpin grounded on stand foot
    with s3d.facets(8):
        endpin = s3d.at(s3d.material(s3d.cylinder("bass_endpin", 16, 240), *STEEL), x=0, y=0, z=30)

    # Figure-8 resonant amber-walnut body (680x210x1080 at z=260..1340)
    lower_bout = s3d.at(s3d.material(s3d.chamfer(s3d.box("bass_lower_bout", 680, 210, 480), 40), *WALNUT), x=0, y=0, z=260)
    waist_bout = s3d.at(s3d.material(s3d.box("bass_waist_bout", 420, 200, 280), *WALNUT), x=0, y=0, z=700)
    upper_bout = s3d.at(s3d.material(s3d.chamfer(s3d.box("bass_upper_bout", 540, 210, 420), 40), *WALNUT), x=0, y=0, z=920)

    # Bridge, tailpiece, fingerboard, neck, scroll headstock + 4 brass tuners to z=1880
    bridge = s3d.at(s3d.material(s3d.box("birch_bridge", 140, 30, 110), *BIRCH), x=0, y=-115, z=680)
    tailpiece = s3d.at(s3d.material(s3d.box("ebony_tailpiece", 90, 24, 280), *EBONY), x=0, y=-112, z=360)
    fingerboard = s3d.at(s3d.material(s3d.box("ebony_fingerboard", 86, 36, 860), *EBONY), x=0, y=-100, z=840)
    neck = s3d.at(s3d.material(s3d.box("walnut_neck", 64, 60, 420), *WALNUT), x=0, y=-55, z=1320)
    headstock = s3d.at(s3d.material(s3d.box("scroll_headstock", 96, 70, 160), *WALNUT), x=0, y=-55, z=1720)
    tuners = [
        s3d.at(s3d.material(s3d.box(f"brass_tuner_{i+1}", 40, 16, 20), *BRASS), x=(-58 if i < 2 else 58), y=-55, z=1745 + (i % 2) * 50)
        for i in range(4)
    ]

    return s3d.assembly(
        "inst_upright_double_bass",
        stand_base,
        stand_upright,
        stand_yoke,
        endpin,
        lower_bout,
        waist_bout,
        upper_bout,
        bridge,
        tailpiece,
        fingerboard,
        neck,
        headstock,
        *tuners,
    )
