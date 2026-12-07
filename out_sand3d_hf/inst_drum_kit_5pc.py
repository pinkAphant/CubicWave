"""Complete stage-ready 5-piece acoustic drum kit seated on drum rug at z=0."""
import sand3d as s3d

RUG = ("fabric", "#2D3138")
RUBY = ("glossy_plastic", "#B8292F")
CREAM = ("plastic", "#F0EBDC")
CHROME = ("chrome", "#D4DCE0")
BRASS = ("brass", "#DDB44E")
LEATHER = ("leather", "#222428")


def build():
    parts = []
    # 12 mm thick dark charcoal fabric drum rug at z=0 (1850 x 1550)
    rug = s3d.at(s3d.material(s3d.box("drum_rug", 1850, 1550, 12), *RUG), z=0)
    parts.append(rug)

    with s3d.facets(12):
        # 22-inch ruby kick drum (d=560, l=460) + cream front head + chrome hoops
        kick = s3d.at(s3d.material(s3d.cylinder("kick_drum", 560, 460), *RUBY), y=180, z=292, rx=90)
        kick_head = s3d.at(s3d.material(s3d.cylinder("kick_front_head", 540, 14), *CREAM), y=-274, z=292, rx=90)
        kick_hoop = s3d.at(s3d.material(s3d.tube("kick_front_hoop", 570, 540, 24), *CHROME), y=-262, z=292, rx=90)
        parts.extend([kick, kick_head, kick_hoop])

        # Twin kick-mounted rack toms
        tom_l = s3d.at(s3d.material(s3d.cylinder("rack_tom_l", 280, 220), *RUBY), x=-160, y=40, z=560, rx=-15)
        tom_r = s3d.at(s3d.material(s3d.cylinder("rack_tom_r", 320, 240), *RUBY), x=170, y=40, z=550, rx=-15)
        parts.extend([tom_l, tom_r])

        # 16-inch floor tom on 3 chrome legs
        floor_tom = s3d.at(s3d.material(s3d.cylinder("floor_tom", 410, 380), *RUBY), x=-460, y=220, z=220)
        parts.append(floor_tom)

        # Chrome snare on stand
        snare = s3d.at(s3d.material(s3d.cylinder("snare_drum", 350, 150), *CHROME), x=320, y=280, z=520)
        parts.append(snare)

        # Hi-hat stand + paired 10 mm brass cymbals
        hh_cym_b = s3d.at(s3d.material(s3d.cylinder("hihat_bottom", 350, 12), *BRASS), x=620, y=180, z=860)
        hh_cym_t = s3d.at(s3d.material(s3d.cylinder("hihat_top", 350, 12), *BRASS), x=620, y=180, z=882)
        parts.extend([hh_cym_b, hh_cym_t])

        # Tilted crash and ride cymbals on chrome stands (crash reaches z=1320)
        crash = s3d.at(s3d.material(s3d.cylinder("crash_cymbal", 420, 12), *BRASS), x=-540, y=-180, z=1258, rx=14)
        ride = s3d.at(s3d.material(s3d.cylinder("ride_cymbal", 500, 12), *BRASS), x=560, y=-160, z=1140, rx=14)
        parts.extend([crash, ride])

        # Padded black leather round drum throne seated behind
        throne_seat = s3d.at(s3d.material(s3d.cylinder("throne_seat", 340, 110), *LEATHER), y=540, z=480)
        parts.append(throne_seat)

    # Chrome stands & posts connecting everything cleanly to drum_rug (z=12)
    parts.append(s3d.at(s3d.material(s3d.box("kick_pedal", 100, 220, 24), *CHROME), y=290, z=12))
    for lx, ly in ((-640, 220), (-280, 220), (-460, 400)):
        parts.append(s3d.at(s3d.material(s3d.box(f"floor_tom_leg_{lx}_{ly}", 20, 20, 240), *CHROME), x=lx, y=ly, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("snare_stand_post", 28, 28, 510), *CHROME), x=320, y=280, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("hihat_stand_post", 24, 24, 940), *CHROME), x=620, y=180, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("crash_stand_post", 24, 24, 1250), *CHROME), x=-540, y=-180, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("ride_stand_post", 24, 24, 1130), *CHROME), x=560, y=-160, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("throne_post", 32, 32, 470), *CHROME), y=540, z=12))

    return s3d.assembly("inst_drum_kit_5pc", *parts)
