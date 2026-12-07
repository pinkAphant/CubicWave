"""Chunky dual-band Wi-Fi router with 4 articulated paddle antennas."""
import sand3d as s3d

BLACK = ("plastic", "#25282E")
COBALT = ("plastic", "#2A5DA8")
CYAN = ("light", "#38D9F5")


def build():
    # Horizontal matte-black box (240 x 150 x 42 at z=0)
    body = s3d.at(
        s3d.material(s3d.box("router_body", 240, 150, 42), *BLACK),
        y=-5,
        z=0,
    )

    # Cobalt-blue accent bevel on top
    bevel = s3d.at(
        s3d.material(s3d.box("accent_bevel", 226, 136, 10), *COBALT),
        y=-5,
        z=36,
    )

    # Front strip of 4 glowing cyan status LEDs
    leds = []
    for i in range(4):
        led = s3d.at(
            s3d.material(s3d.box(f"status_led_{i}", 12, 10, 10), *CYAN),
            x=-45 + i * 30,
            y=-78,
            z=16,
        )
        leds.append(led)

    # 4 thick 12 mm articulated paddle antennas rising along rear edge (top at z=170)
    antennas = []
    for i, ax in enumerate((-84, -28, 28, 84)):
        ant = s3d.at(
            s3d.material(s3d.box(f"paddle_antenna_{i}", 14, 12, 146), *BLACK),
            x=ax,
            y=70,
            z=24,
        )
        antennas.append(ant)

    return s3d.assembly("tech_wifi_router", body, bevel, *leds, *antennas)
