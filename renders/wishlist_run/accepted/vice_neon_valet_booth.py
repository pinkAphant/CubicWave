"""Deep purple and glowing magenta/cyan octagonal valet kiosk booth."""
import sand3d as s3d

PURPLE = ("painted_metal", "#3C1E5C")
MAGENTA = ("light", "#FF2E93")
CYAN = ("light", "#00F0FF")
GLASS = ("glass", "#88D8F0")
STEEL = ("brushed_steel", "#B8C2CC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("kiosk_plinth", 1200, 120), *PURPLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kiosk_counter", 1120, 860), *PURPLE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("counter_neon_ring", 1140, 40), *MAGENTA), z=980))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kiosk_roof", 1200, 160), *PURPLE), z=2040))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roof_neon_ring", 1200, 40), *CYAN), z=2160))
        for i in range(8):
            parts.append(s3d.at(s3d.material(s3d.box(f"window_mullion_{i}", 40, 40, 1040), *STEEL), x=520, z=1020, rz=i * 45))
    parts.append(s3d.at(s3d.material(s3d.box("kiosk_sign_box", 420, 120, 240), *MAGENTA), y=-560, z=1800))
    return s3d.assembly("vice_neon_valet_booth", *parts)
