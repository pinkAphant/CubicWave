"""Coin-operated purified drinking-water gallon refill kiosk."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E6EA8")
WHITE = ("painted_metal", "#F2F5F8")
STEEL = ("brushed_steel", "#969CA2")
CHROME = ("chrome", "#CFD6DC")
GREEN = ("light", "#44DD66")


def build():
    parts = []
    # Base plinth & main housing (920 x 680 x 1980)
    plinth = s3d.at(s3d.material(s3d.box("kiosk_plinth", 920, 680, 80), *BLUE), z=0)
    back_wall = s3d.at(s3d.material(s3d.box("kiosk_back_wall", 920, 120, 1900), *BLUE), y=280, z=80)
    side_l = s3d.at(s3d.material(s3d.box("kiosk_side_l", 120, 560, 1900), *BLUE), x=-400, y=-60, z=80)
    side_r = s3d.at(s3d.material(s3d.box("kiosk_side_r", 120, 560, 1900), *BLUE), x=400, y=-60, z=80)
    top_cap = s3d.at(s3d.material(s3d.box("kiosk_top_cap", 920, 680, 120), *WHITE), z=1860)
    parts.extend([plinth, back_wall, side_l, side_r, top_cap])

    # Front lower panel & brushed_steel bottle-fill alcove
    front_low = s3d.at(s3d.material(s3d.box("kiosk_front_panel", 680, 60, 760), *WHITE), y=-310, z=80)
    alcove_back = s3d.at(s3d.material(s3d.box("fill_alcove_back", 660, 20, 960), *STEEL), y=210, z=840)
    alcove_shelf = s3d.at(s3d.material(s3d.box("fill_alcove_shelf", 680, 240, 40), *STEEL), y=-160, z=840)
    parts.extend([front_low, alcove_back, alcove_shelf])

    # Chrome spigot & glowing green gallon counter
    with s3d.facets(12):
        spigot = s3d.at(s3d.material(s3d.cylinder("chrome_spigot", 36, 140), *CHROME), y=140, z=1560, rx=90)
        counter = s3d.at(s3d.material(s3d.cylinder("gallon_counter", 180, 24), *GREEN), x=220, y=-342, z=520, rx=90)
    parts.extend([spigot, counter])

    return s3d.assembly("vending_water_gallon_kiosk", *parts)
