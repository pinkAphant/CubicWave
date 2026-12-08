import sand3d as s3d

WALNUT = ("walnut", "#6B482C")
ALUMINIUM = ("aluminium", "#B6BEC6")


def build():
    bar = s3d.chamfer(s3d.box("walnut_cable_drop_bar", 92, 44, 10), 2)
    parts = [s3d.material(bar, *WALNUT)]
    with s3d.facets(8):
        for i, x in enumerate((-30, 0, 30)):
            collar = s3d.tube(f"magnetic_cord_collar_{i+1}", 20, 10, 10)
            parts.append(s3d.material(s3d.at(collar, x=x, z=10), *ALUMINIUM))
    return s3d.assembly("cable_drop_magnetic_puck", *parts)
