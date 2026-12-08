"""Stylized low-poly line array (column PA tower) seated at z=0."""
import sand3d as s3d

DARK = ("painted_metal", "#20242A")
ALU = ("aluminium", "#32363C")
ACC = ("painted_metal", "#E63946")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sub_base", 320, 120), *DARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("column_body", 180, 1920), *ALU), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 200, 110), *DARK), z=2040))
        parts.append(s3d.at(s3d.material(s3d.cylinder("accent_ring", 196, 40), *ACC), z=1980))
    return s3d.assembly("ev_line_array_column_pa_tower", *parts)
