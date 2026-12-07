"""Classic retro twin-bell analog alarm clock (122x64x168mm)."""
import sand3d as s3d

WIDTH = 122
DEPTH = 64
HEIGHT = 168

BODY_RED = ("painted_metal", "#C92A34")
CHROME = ("chrome", "#DCE2E8")
DIAL_CREAM = ("fabric", "#F4EED8")
HAND_DARK = ("painted_metal", "#22252A")


def build():
    parts = []
    # Two chrome peg feet seated at z=0
    with s3d.facets(8):
        foot_l = s3d.at(s3d.material(s3d.cylinder("foot_l", 14, 28), *CHROME), x=-32, y=0, z=0)
        foot_r = s3d.at(s3d.material(s3d.cylinder("foot_r", 14, 28), *CHROME), x=32, y=0, z=0)
    parts.extend([foot_l, foot_r])

    # Round painted-metal drum body (120mm dia, 54mm deep, z=18..138)
    with s3d.facets(10):
        drum_body = s3d.at(s3d.material(s3d.cylinder("clock_drum_body", 120, 54), *BODY_RED), y=27, z=78, rx=90)
        chrome_bezel = s3d.at(s3d.material(s3d.cylinder("dial_bezel_ring", 110, 10), *CHROME), y=-22, z=78, rx=90)
        dial_face = s3d.at(s3d.material(s3d.cylinder("clock_dial_face", 98, 8), *DIAL_CREAM), y=-28, z=78, rx=90)
    parts.extend([drum_body, chrome_bezel, dial_face])

    # Clock hands on front face
    hour_hand = s3d.at(s3d.material(s3d.box("hour_hand", 8, 8, 24), *HAND_DARK), x=0, y=-36, z=78)
    minute_hand = s3d.at(s3d.material(s3d.box("minute_hand", 30, 8, 8), *HAND_DARK), x=11, y=-36, z=74)
    parts.extend([hour_hand, minute_hand])

    # Top twin chrome bells, posts, and central hammer (reaching z=168mm)
    with s3d.facets(8):
        bell_l = s3d.at(s3d.material(s3d.dome("bell_left", 44, 24), *CHROME), x=-38, y=0, z=120, ry=-20)
        bell_r = s3d.at(s3d.material(s3d.dome("bell_right", 44, 24), *CHROME), x=38, y=0, z=120, ry=20)
        hammer_stem = s3d.at(s3d.material(s3d.cylinder("hammer_stem", 10, 26), *CHROME), x=0, y=0, z=130)
        hammer_knob = s3d.at(s3d.material(s3d.sphere("hammer_knob", 16), *CHROME), x=0, y=0, z=152)
    parts.extend([bell_l, bell_r, hammer_stem, hammer_knob])

    return s3d.assembly("alarm_clock_twin_bell", *parts)
