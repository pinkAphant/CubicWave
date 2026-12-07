"""Nearfield studio reference monitor speaker on a 16 mm foam isolation pad."""
import sand3d as s3d

FOAM = ("foam", "#2B2E34")
CABINET = ("painted_metal", "#22252A")
WOOFER_YELLOW = ("plastic", "#F0BE32")
BLACK_RUBBER = ("rubber", "#15171A")
LED_WHITE = ("light", "#F5FAFF")

W, D, H = 230, 280, 350


def build():
    parts = []
    pad = s3d.at(s3d.material(s3d.box("foam_isolation_pad", 226, 276, 16), *FOAM), z=0)
    parts.append(pad)

    cab_raw = s3d.extrude("speaker_enclosure", s3d.rect(230, 274, chamfer=10), 334)
    cab_raw = s3d.at(s3d.material(cab_raw, *CABINET), y=1, z=16)

    with s3d.facets(12):
        woofer_cut = s3d.at(s3d.cylinder("woofer_pocket_cut", 156, 24), x=0, y=-120, z=145, rx=90)
    tweeter_cut = s3d.at(s3d.box("tweeter_waveguide_cut", 110, 20, 74), x=0, y=-128, z=242)
    port_cut = s3d.at(s3d.box("bass_reflex_port_cut", 148, 36, 20), x=0, y=-120, z=36)
    cab = s3d.cut(cab_raw, woofer_cut, tweeter_cut, port_cut)
    parts.append(cab)

    with s3d.facets(12):
        surround = s3d.at(
            s3d.material(s3d.cylinder("woofer_surround", 152, 22), *BLACK_RUBBER),
            x=0, y=-118, z=145, rx=90,
        )
        cone = s3d.at(
            s3d.material(s3d.cone("woofer_yellow_cone", 136, 18, d2=50), *WOOFER_YELLOW),
            x=0, y=-124, z=145, rx=90,
        )
        dust_cap = s3d.at(
            s3d.material(s3d.cylinder("woofer_dust_cap", 46, 16), *BLACK_RUBBER),
            x=0, y=-130, z=145, rx=90,
        )
        tweeter_dome = s3d.at(
            s3d.material(s3d.cylinder("tweeter_dome", 36, 22), *BLACK_RUBBER),
            x=0, y=-118, z=279, rx=90,
        )
        parts.extend([surround, cone, dust_cap, tweeter_dome])

    power_led = s3d.at(s3d.material(s3d.box("power_led", 10, 10, 10), *LED_WHITE), x=0, y=-137, z=218)
    parts.append(power_led)

    return s3d.assembly("inst_studio_monitor_speaker", *parts)
