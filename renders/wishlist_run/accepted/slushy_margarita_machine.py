"""Twin-bowl frozen margarita brushed-steel bar machine with dual slush hoppers."""
import sand3d as s3d

STEEL = ("brushed_steel", "#788088")
GLASS = ("glass", "#D8EEF4")
LIME = ("light", "#34E860")
STRAWBERRY = ("light", "#FF4E8A")
CHROME = ("chrome", "#D0D6DC")


def build():
    parts = []
    # Brushed-steel base cabinet (440 x 260 x 320 at y=+110)
    parts.append(s3d.at(s3d.material(s3d.box("base_cabinet", 440, 260, 320), *STEEL), y=110, z=0))
    # Twin chrome drip trays at front (y=-100)
    parts.append(s3d.at(s3d.material(s3d.box("drip_tray_l", 160, 120, 24), *CHROME), x=-110, y=-100, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("drip_tray_r", 160, 120, 24), *CHROME), x=110, y=-100, z=0))
    # Twin glass hoppers (d=180, h=260) at z=320..580
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_l", 180, 260), *GLASS), x=-110, y=110, z=320))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_r", 180, 260), *GLASS), x=110, y=110, z=320))
        # Glowing slush fills inside hoppers (d=156, h=200)
        parts.append(s3d.at(s3d.material(s3d.cylinder("slush_lime", 156, 200), *LIME), x=-110, y=110, z=330))
        parts.append(s3d.at(s3d.material(s3d.cylinder("slush_strawberry", 156, 200), *STRAWBERRY), x=110, y=110, z=330))
        # Chrome hopper lids (d=190, h=24) at z=580..604
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_lid_l", 190, 24), *CHROME), x=-110, y=110, z=580))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_lid_r", 190, 24), *CHROME), x=110, y=110, z=580))
    # Twin chrome pour spouts at front (y=-20)
    parts.append(s3d.at(s3d.material(s3d.box("pour_spout_l", 36, 80, 36), *CHROME), x=-110, y=-20, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("pour_spout_r", 36, 80, 36), *CHROME), x=110, y=-20, z=220))
    return s3d.assembly("slushy_margarita_machine", *parts)
