"""Dash-mount GPS lap timer display with angled LCD and four tactile buttons."""
import sand3d as s3d

HOUSING = ("plastic", "#26282C")
LCD = ("light", "#48FF88")
BTN = ("plastic", "#C82824")


def build():
    parts = []
    # Main housing seated at z=0 (160 x 90 x 110)
    parts.append(s3d.at(s3d.material(s3d.box("timer_housing", 160, 90, 104), *HOUSING), z=0))
    # Backlit LCD screen on top face
    parts.append(s3d.at(s3d.material(s3d.box("lcd_screen", 136, 64, 10), *LCD), y=6, z=100))
    # Four tactile buttons along front edge
    with s3d.facets(8):
        for i, bx in enumerate((-54, -18, 18, 54)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"btn_{i}", 14, 10), *BTN), x=bx, y=-34, z=100))
    return s3d.assembly("cockpit_lap_timer_bezel", *parts)
