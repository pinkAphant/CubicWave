"""Stylized low-poly circular hover disk bumper car pod seated at z=0."""
import sand3d as s3d

RUBBER = ("rubber", "#22252A")
STEEL = ("steel", "#3A4048")
CYAN = ("light", "#40E8FF")
CHROME = ("chrome", "#C8D0D8")


def build():
    parts = []
    with s3d.facets(16):
        # Glowing cyan underglow ring at z=0..40
        underglow = s3d.at(
            s3d.material(s3d.tube("hover_underglow_ring", 1420, 1240, 40), *CYAN),
            z=0,
        )
        # Inflated rubber bumper ring at z=40..260
        bumper = s3d.at(
            s3d.material(s3d.tube("hover_rubber_bumper", 1480, 1220, 220), *RUBBER),
            z=40,
        )
        # Central pod deck at z=260..340
        deck = s3d.at(
            s3d.material(s3d.cylinder("hover_pod_deck", 1240, 80), *STEEL),
            z=260,
        )
        parts.extend([underglow, bumper, deck])

    with s3d.facets(8):
        # Central chrome seat pedestal + seat back at z=340..980
        pedestal = s3d.at(
            s3d.material(s3d.cylinder("hover_seat_pedestal", 260, 220), *CHROME),
            x=80,
            z=340,
        )
        seat = s3d.at(
            s3d.material(s3d.box("hover_seat_cushion", 420, 420, 120), *RUBBER),
            x=80,
            z=560,
        )
        backrest = s3d.at(
            s3d.material(s3d.box("hover_seat_backrest", 120, 420, 400), *RUBBER),
            x=260,
            z=680,
        )
        parts.extend([pedestal, seat, backrest])

    # Twin joystick levers with glowing cyan tips
    for side, jy in [("left", -320), ("right", 320)]:
        stem = s3d.at(
            s3d.material(s3d.box(f"hover_joystick_stem_{side}", 36, 36, 220), *CHROME),
            x=-260,
            y=jy,
            z=340,
        )
        knob = s3d.at(
            s3d.material(s3d.box(f"hover_joystick_knob_{side}", 64, 64, 64), *CYAN),
            x=-260,
            y=jy,
            z=560,
        )
        parts.extend([stem, knob])

    return s3d.assembly("ev_bumper_car_hover_disk_pod", *parts)
