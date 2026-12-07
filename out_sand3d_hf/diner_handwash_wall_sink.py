"""Compact wall-mounted commercial brushed_steel kitchen handwash basin with faucet and P-trap."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
CHROME = ("chrome", "#D8DEE4")
SOAP_WHITE = ("plastic", "#F2F0EA")


def build():
    parts = []
    # Brushed steel bowl hollowed with s3d.cut (460 x 420 x 180 at z=180..360)
    bowl_host = s3d.at(s3d.material(s3d.box("sink_bowl", 460, 420, 180), *STEEL), y=0, z=180)
    bowl_cut = s3d.at(s3d.box("bowl_cavity", 396, 336, 144), y=-14, z=220)
    parts.append(s3d.cut(bowl_host, bowl_cut))

    # High side splash guards & rear backsplash wall plate (z=360..560)
    parts.append(s3d.at(s3d.material(s3d.box("splash_left", 20, 420, 200), *STEEL), x=-220, y=0, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("splash_right", 20, 420, 200), *STEEL), x=220, y=0, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("backsplash_plate", 420, 20, 200), *STEEL), y=200, z=360))

    # Chrome gooseneck faucet & twin wrist-blade handles
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("faucet_riser", 26, 120), *CHROME), y=166, z=360))
        parts.append(s3d.at(s3d.material(s3d.cylinder("faucet_nozzle", 22, 34), *CHROME), y=62, z=446))
    parts.append(s3d.at(s3d.material(s3d.box("faucet_spout_arm", 24, 120, 22), *CHROME), y=114, z=472))
    parts.append(s3d.at(s3d.material(s3d.box("handle_left", 16, 62, 14), *CHROME), x=-58, y=156, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("handle_right", 16, 62, 14), *CHROME), x=58, y=156, z=360))

    # Underside chrome P-trap pipe seated at z=0..180
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drain_tailpiece", 38, 150), *CHROME), y=20, z=34))
    parts.append(s3d.at(s3d.material(s3d.box("ptrap_arm", 38, 180, 38), *CHROME), y=100, z=0))

    # White plastic wall soap dispenser box
    parts.append(s3d.at(s3d.material(s3d.box("soap_dispenser", 108, 78, 156), *SOAP_WHITE), x=132, y=154, z=384))

    return s3d.assembly("diner_handwash_wall_sink", *parts)
