"""Retro brushed_steel-silver curved universal media remote."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4C9CF")
RUBBER = ("rubber", "#2B2E33")
LCD = ("glass", "#24303C")
BLUE = ("plastic", "#3B82C4")
GOLD = ("plastic", "#E5A93B")
GREEN = ("plastic", "#3DA35D")


def build():
    # Brushed-steel top shell (60 x 224 x 16)
    top_shell = s3d.at(
        s3d.material(s3d.box("remote_top_shell", 60, 224, 16), *STEEL),
        z=6,
    )

    # Tapered rubber battery belly at z=0
    belly = s3d.at(
        s3d.material(s3d.box("battery_belly", 48, 180, 14), *RUBBER),
        y=10,
        z=0,
    )

    # Recessed tiny LCD readout strip
    lcd = s3d.at(
        s3d.material(s3d.box("lcd_readout", 38, 34, 10), *LCD),
        y=-68,
        z=15,
    )

    # Color-coded media transport button bars (top at z=28)
    btn_blue = s3d.at(
        s3d.material(s3d.box("transport_blue", 42, 14, 10), *BLUE),
        y=-22,
        z=18,
    )
    btn_gold = s3d.at(
        s3d.material(s3d.box("transport_gold", 42, 14, 10), *GOLD),
        y=0,
        z=18,
    )
    btn_green = s3d.at(
        s3d.material(s3d.box("transport_green", 42, 14, 10), *GREEN),
        y=22,
        z=18,
    )

    # Navigation pad
    nav_pad = s3d.at(
        s3d.material(s3d.box("nav_pad", 32, 32, 10), *RUBBER),
        y=66,
        z=18,
    )

    return s3d.assembly(
        "tech_tv_remote_universal",
        top_shell,
        belly,
        lcd,
        btn_blue,
        btn_gold,
        btn_green,
        nav_pad,
    )
