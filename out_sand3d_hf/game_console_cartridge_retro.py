"""Classic 16-bit boxy grey plastic retro cartridge console (244x204x112mm)."""
import sand3d as s3d

GREY = ("plastic", "#CFD1CC")
DARK_GREY = ("plastic", "#7A7E7B")
PURPLE = ("glossy_plastic", "#6F4AA8")
CHARCOAL = ("plastic", "#2A2D32")
LABEL_ART = ("painted_metal", "#D9433B")


def build():
    feet = [
        s3d.at(s3d.material(s3d.box(f"rubber_foot_{i+1}", 36, 36, 10), *CHARCOAL), x=fx, y=fy, z=0)
        for i, (fx, fy) in enumerate([(-94, -74), (94, -74), (-94, 74), (94, 74)])
    ]
    base_body = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("console_base_shell", 244, 204, 40), 3), *GREY),
        x=0,
        y=0,
        z=6,
    )
    top_deck = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("console_top_deck", 210, 176, 12), 2), *DARK_GREY),
        x=0,
        y=4,
        z=44,
    )

    # Royal-purple power/reset slider switches
    power_sw = s3d.at(
        s3d.material(s3d.box("power_switch", 24, 30, 12), *PURPLE),
        x=-58,
        y=-28,
        z=52,
    )
    reset_sw = s3d.at(
        s3d.material(s3d.box("reset_switch", 24, 30, 12), *PURPLE),
        x=-20,
        y=-28,
        z=52,
    )
    eject_bar = s3d.at(
        s3d.material(s3d.box("eject_bar", 110, 14, 12), *PURPLE),
        x=0,
        y=-62,
        z=52,
    )

    # Recessed front twin controller ports
    port_l = s3d.at(
        s3d.material(s3d.box("controller_port_l", 40, 12, 20), *CHARCOAL),
        x=-55,
        y=-98,
        z=14,
    )
    port_r = s3d.at(
        s3d.material(s3d.box("controller_port_r", 40, 12, 20), *CHARCOAL),
        x=55,
        y=-98,
        z=14,
    )

    # Chunky grey game cartridge seated vertically in top slot (top z=112)
    cartridge = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("inserted_cartridge", 132, 28, 64), 2), *GREY),
        x=0,
        y=28,
        z=48,
    )
    cart_label = s3d.at(
        s3d.material(s3d.box("cartridge_label_panel", 96, 10, 42), *LABEL_ART),
        x=0,
        y=17,
        z=64,
    )

    return s3d.assembly(
        "game_console_cartridge_retro",
        *feet,
        base_body,
        top_deck,
        power_sw,
        reset_sw,
        eject_bar,
        port_l,
        port_r,
        cartridge,
        cart_label,
    )
