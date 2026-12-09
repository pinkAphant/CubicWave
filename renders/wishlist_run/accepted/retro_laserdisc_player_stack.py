"""1990s hi-fi LaserDisc & amplifier component stack seated at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#24262A")
TRIM = ("painted_metal", "#383C42")
VFD = ("light", "#44DD66")
BRASS = ("brass", "#C9A24B")
GLASS = ("glass", "#222830")


def build():
    parts = []
    # Lower amplifier deck (430 x 410 x 110 at z=0)
    amp_base = s3d.at(s3d.material(s3d.box("amp_chassis", 430, 410, 104), *BLACK), z=0)
    amp_top = s3d.at(s3d.material(s3d.box("amp_top_trim", 418, 398, 10), *TRIM), z=104)
    parts.extend([amp_base, amp_top])

    # Upper LaserDisc deck (430 x 410 x 110 at z=114)
    ld_base = s3d.at(s3d.material(s3d.box("ld_chassis", 430, 410, 104), *BLACK), z=114)
    ld_top = s3d.at(s3d.material(s3d.box("ld_top_trim", 418, 398, 10), *TRIM), z=218)
    parts.extend([ld_base, ld_top])

    # Wide 300 mm disc tray on lower deck front
    tray = s3d.at(s3d.material(s3d.box("disc_tray", 300, 24, 16), *TRIM), x=0, y=-208, z=44)
    parts.append(tray)

    # Glowing green VFD display on upper deck front
    vfd = s3d.at(s3d.material(s3d.box("vfd_display", 180, 12, 34), *VFD), x=-60, y=-206, z=148)
    parts.append(vfd)

    # Brass rotary volume knob on lower deck front-right
    with s3d.facets(10):
        knob = s3d.at(s3d.material(s3d.cylinder("volume_knob", 36, 22), *BRASS), x=140, y=-200, z=52, rx=90)
        parts.append(knob)

    return s3d.assembly("retro_laserdisc_player_stack", *parts)
