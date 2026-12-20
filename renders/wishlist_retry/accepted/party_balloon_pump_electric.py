import sand3d as s3d

PINK = ("plastic", "#ec4899")
BLUE = ("plastic", "#38bdf8")
DARK = ("rubber", "#263238")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("blower_base", 140, 100), *PINK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 112, 20), *PINK), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_left", 12, 45), *DARK), x=-42, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_right", 12, 45), *DARK), x=42, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_bar", 12, 96), *DARK), x=-48, z=159, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nozzle_left", 24, 35), *BLUE), x=-28, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nozzle_right", 24, 35), *BLUE), x=28, z=120))
        parts.append(s3d.at(s3d.material(s3d.torus("coiled_cord", 42, 10), *DARK), x=76, z=43, rx=90))
    return s3d.assembly("party_balloon_pump_electric", *parts)
