"""Vice City C12 miami_mint stucco balcony seated at z=0: seafoam mint (#7ed9c4) and coral (#f26d5b) curved Art Deco stucco balcony with chrome rail and fluted fascia. `s3d.facets(8)` for curved solids, every part grounded cleanly at z=0."""
import sand3d as s3d

MINT = ("concrete", "#7ed9c4")
CORAL = ("concrete", "#f26d5b")
CHROME = ("chrome", "#d8dee6")
def box(name, w, d, h, mat, x=0, y=0, z=0, **kwargs):
    transforms = {k: kwargs.pop(k) for k in ('rx', 'ry', 'rz', 'anchor') if k in kwargs}
    ob = s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z, **transforms)
    return s3d.material(ob, *mat, **kwargs)
def cylinder(name, d, h, mat, x=0, y=0, z=0, facets=8, **kwargs):
    transforms = {k: kwargs.pop(k) for k in ('rx', 'ry', 'rz', 'anchor') if k in kwargs}
    with s3d.facets(facets):
        ob = s3d.at(s3d.cylinder(name, d, h), x=x, y=y, z=z, **transforms)
    return s3d.material(ob, *mat, **kwargs)
def arch(name, w, d, h, mat, x=0, y=0, z=0, **kwargs):
    transforms = {k: kwargs.pop(k) for k in ('rx', 'ry', 'rz', 'anchor') if k in kwargs}
    ob = s3d.at(s3d.extrude(name, s3d.poly([(0, 0), (w, 0), (w, h - w / 2), (w / 2, h), (0, h - w / 2)]), d), x=x - w / 2, y=y + d / 2, z=z, rx=90, **transforms)
    return s3d.material(ob, *mat, **kwargs)
def build():
    parts = [box('balcony_slab', 750, 2000, 120, MINT, z=0), box('coral_fascia', 750, 2000, 60, CORAL, z=120), box('back_wall', 750, 120, 1820, MINT, y=940, z=180), box('coral_crown', 750, 120, 120, CORAL, y=940, z=2000, anchor='center')]
    for i in range(6):
        parts.append(box(f'flute_{i}', 40, 40, 1600, CORAL, x=-300 + i * 120, y=860, z=180))
    for i in range(5):
        parts.append(cylinder(f'baluster_{i}', 30, 760, CHROME, x=-300 + i * 150, y=-940, z=180))
    parts.append(cylinder('chrome_rail', 40, 750, CHROME, x=-375, y=-940, z=940, ry=90))
    return s3d.assembly('vice_mint_stucco_balcony', *parts)
