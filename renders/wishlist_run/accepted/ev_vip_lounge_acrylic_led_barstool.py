"""Stylized low-poly chrome pedestal swivel barstool with glowing acrylic seat shell."""
import sand3d as s3d

CHROME = ("chrome", "#D8DEE6")
GLASS = ("glass", "#B8E8FF")
LED = ("light", "#40D8FF")
VELVET = ("velvet", "#242830")


def build():
    parts = []
    with s3d.facets(12):
        # Weighted chrome pedestal base (460 dia x 40 mm)
        base = s3d.at(s3d.material(s3d.cylinder("pedestal_base", 460, 40), *CHROME), z=0)
        # Central chrome column (z=40..720)
        column = s3d.at(s3d.material(s3d.cylinder("pedestal_column", 64, 680), *CHROME), z=40)
        # Glowing cyan LED footring (z=260..280)
        footring = s3d.at(s3d.material(s3d.torus("led_footring", 340, 20), *LED), z=260)
        # Footring support spokes connecting column to footring
        spoke_f = s3d.at(s3d.material(s3d.box("footring_spoke_f", 20, 160, 20), *CHROME), y=-150, z=260)
        spoke_b = s3d.at(s3d.material(s3d.box("footring_spoke_b", 20, 160, 20), *CHROME), y=150, z=260)
        spoke_l = s3d.at(s3d.material(s3d.box("footring_spoke_l", 160, 20, 20), *CHROME), x=-150, z=260)
        spoke_r = s3d.at(s3d.material(s3d.box("footring_spoke_r", 160, 20, 20), *CHROME), x=150, z=260)

        # Glowing translucent acrylic contoured seat shell (z=720..820)
        seat_shell = s3d.at(s3d.material(s3d.cylinder("acrylic_seat_shell", 420, 80), *GLASS), z=720)
        seat_cushion = s3d.at(s3d.material(s3d.cylinder("velvet_seat_cushion", 380, 20), *VELVET), z=796)

    parts.extend([base, column, footring, spoke_f, spoke_b, spoke_l, spoke_r, seat_shell, seat_cushion])
    return s3d.assembly("ev_vip_lounge_acrylic_led_barstool", *parts)
