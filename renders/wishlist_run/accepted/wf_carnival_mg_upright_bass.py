"""Jazz upright double bass on wooden stand seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#8A4A24")
EBONY = ("walnut", "#241A14")
STEEL = ("brushed_steel", "#B8C0C8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Wooden stand base at z=0
    stand_base = s3d.at(s3d.material(s3d.box("bass_stand_base", 420, 360, 40), *OAK), z=0)
    stand_post = s3d.at(s3d.material(s3d.box("bass_stand_post", 60, 60, 220), *OAK), z=40)
    parts.extend([stand_base, stand_post])

    with s3d.facets(12):
        # Carved figure-8 oak soundbox (620 x 220 x 960 at z=260..1220)
        lower_bout = s3d.at(s3d.material(s3d.cylinder("bass_lower_bout", 620, 220), *OAK), y=110, z=580, rx=90)
        upper_bout = s3d.at(s3d.material(s3d.cylinder("bass_upper_bout", 480, 210), *OAK), y=105, z=980, rx=90)
        waist = s3d.at(s3d.material(s3d.box("bass_waist", 340, 200, 420), *OAK), z=580)
        soundbox = s3d.join(lower_bout, upper_bout, waist)

        # Ebony fingerboard & neck
        fingerboard = s3d.at(s3d.material(s3d.box("ebony_fingerboard", 90, 24, 680), *EBONY), y=-114, z=540)
        neck = s3d.at(s3d.material(s3d.box("bass_neck", 70, 40, 620), *OAK), y=-80, z=540)
        scroll = s3d.at(s3d.material(s3d.cylinder("pegbox_scroll", 110, 80), *OAK), y=-40, z=1810, rx=90)

        # Steel endpin & tailpiece
        endpin = s3d.at(s3d.material(s3d.cylinder("steel_endpin", 18, 260), *STEEL), z=0)
        tailpiece = s3d.at(s3d.material(s3d.box("ebony_tailpiece", 80, 20, 260), *EBONY), y=-116, z=280)

        # Brass endpin collar & f-hole accents
        collar = s3d.at(s3d.material(s3d.cylinder("brass_endpin_collar", 44, 30), *BRASS), z=240)
        parts.extend([soundbox, fingerboard, neck, scroll, endpin, tailpiece, collar])

    return s3d.assembly("wf_carnival_mg_upright_bass", *parts)
