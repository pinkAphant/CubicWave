"""Tavern Bread & Cheese Board 520x360x180 mm seated at z=0: handled oak cutting paddle holding a crusty round loaf, cheese wedge, and knife."""
import sand3d as s3d

OAK = ("oak", "#8C623A")
CRUST = ("sand", "#C89454")
CHEESE = ("plastic", "#F0C848")
STEEL = ("brushed_steel", "#B8C0C8")
WALNUT = ("walnut", "#5A3820")


def build():
    parts = []
    # Oak cutting paddle with handle (520 x 360 x 24)
    paddle = s3d.at(s3d.material(s3d.box("paddle_board", 420, 360, 24), *OAK), x=-50, z=0)
    handle = s3d.at(s3d.material(s3d.box("paddle_handle", 110, 64, 24), *OAK), x=205, z=0)
    parts.extend([paddle, handle])

    # Crusty round loaf (d=220, h=156)
    with s3d.facets(10):
        loaf = s3d.at(s3d.material(s3d.sphere("round_loaf", 220), *CRUST), x=-110, z=24)
        parts.append(loaf)

    # Cheese wedge
    wedge = s3d.at(s3d.material(s3d.wedge("cheese_wedge", 130, 110, 90), *CHEESE), x=60, y=-80, z=24)
    parts.append(wedge)

    # Knife (blade + walnut handle)
    blade = s3d.at(s3d.material(s3d.box("knife_blade", 180, 32, 10), *STEEL), x=20, y=90, z=24)
    hilt = s3d.at(s3d.material(s3d.box("knife_handle", 90, 36, 20), *WALNUT), x=150, y=90, z=24)
    parts.extend([blade, hilt])

    return s3d.assembly("tavern_bread_cheese_board", *parts)
