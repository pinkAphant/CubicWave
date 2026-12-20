"""Rust C12 copper skin auto turret seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) automated sentry turret on tripod legs with twin-barrel housing and sensor dome. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#3a8e7e")
BRONZE = ("copper", "#b87333")
STEEL = ("steel", "#343a40")
LENS = ("light", "#ff5a36")
PIECE_META = {"dynamic_root": True, "root_node": "body", "mass_kg": {"body": 48.0}, "root_extras": {"propRole": "c12_auto_turret", "socketType": "turret_mount"}}
def build():
    parts = []
    for i, (lx, ly) in enumerate(((-260, -260), (260, -260), (-260, 260), (260, 260))):
        parts.append(s3d.at(s3d.material(s3d.box(f"tripod_foot_{i}", 90, 90, 40), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("body", 620, 620, 420), *COPPER), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("bronze_belt", 660, 660, 90), *BRONZE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("sensor_dome", 260, 260, 160), *BRONZE), z=460))
    parts.append(s3d.at(s3d.material(s3d.box("sensor_lens", 120, 40, 70), *LENS), y=-140, z=510))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.tube("barrel_0", 64, 40, 420), *STEEL), x=-150, y=-280, z=260, rx=90))
        parts.append(s3d.at(s3d.material(s3d.tube("barrel_1", 64, 40, 420), *STEEL), x=150, y=-280, z=260, rx=90))
    return s3d.assembly("c12_copper_auto_turret", *parts)
