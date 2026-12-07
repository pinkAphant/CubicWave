#!/usr/bin/env python3
"""AST transforms for `data_v6`:

1. Transitive, dead-code-pruned AST inliner for local `CubicWave` helper modules
   (`c12_elevator_common`, `c12_hotel_common`, `c12_tower_common`, `c12_bridge_common`,
   `c12_bleacher_kit`, `c12_rci_*`, `c12_igloo_common`, `c12_roof_urban_common`,
   `dock_common`, `court_kit`, `urban_prop_kit`, `curb_kit`, `_vehicle_shell`, etc.)
   so thin wrapper modules become crisp, self-contained `def build():` scripts while
   preserving `PIECE_META` and intentional `1 mm` `*_lock` joints.
2. `Sandflow` Parquet `entry -> def build():` AST normalizer (Trap A fix).
3. `Sandflow/sand3d-nature` ground/turf detector & explicit prompt tagger (Trap B fix).
"""
from __future__ import annotations

import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEARCH_DIRS = (
    ROOT / "sand3d" / "programs",
    ROOT / "sand3d",
    ROOT / "tools",
)

# Allowed standard / runtime modules in standalone sand3d scripts
ALLOWED_EXTERNAL_MODULES = {
    "__future__",
    "sand3d",
    "math",
    "random",
    "numpy",
    "scipy",
    "hashlib",
    "copy",
    "itertools",
    "functools",
    "collections",
    "dataclasses",
    "typing",
    "json",
    "re",
    "bpy",
    "bmesh",
    "mathutils",
}

# Build-runner / CLI-only modules stripped during standalone inlining
STRIP_CLI_MODULES = {
    "export_khr",
    "build_and_check",
    "verify_kit",
    "c12_gate",
    "c12_assembly_gate",
    "render_previews",
    "render_c12_020_024",
    "argparse",
    "pathlib",
    "sys",
    "os",
    "importlib",
    "time",
}

SCENE_OR_RECIPE_PATTERNS = (
    "scene",
    "audit",
    "ring_town",
    "review",
    "_assembly",
    "_crossing",
)


def is_single_piece_program(prog_path: Path) -> bool:
    """True for single-piece CAD programs (excludes full-city scene composers and external-JSON RCI engines)."""
    stem = prog_path.stem.lower()
    if stem.startswith("c12_rci_") or stem.endswith("_common") or stem.endswith("_kit") or stem.startswith("_"):
        return False
    if any(tok in stem for tok in SCENE_OR_RECIPE_PATTERNS):
        return False
    return True


def resolve_local_module(mod_name: str) -> Path | None:
    if not mod_name:
        return None
    top = mod_name.split(".")[0]
    if top in ALLOWED_EXTERNAL_MODULES or top in STRIP_CLI_MODULES:
        return None
    rel = Path(*mod_name.split(".")).with_suffix(".py")
    for base in SEARCH_DIRS:
        cand = base / rel
        if cand.exists():
            return cand
    return None


def _defined_names(node: ast.stmt) -> list[str]:
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return [node.name]
    if isinstance(node, ast.Assign):
        out: list[str] = []
        for t in node.targets:
            if isinstance(t, ast.Name):
                out.append(t.id)
            elif isinstance(t, (ast.Tuple, ast.List)):
                out.extend(elt.id for elt in t.elts if isinstance(elt, ast.Name))
        return out
    if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
        return [node.target.id]
    return []


def _referenced_names(node: ast.AST) -> set[str]:
    refs: set[str] = set()
    for sub in ast.walk(node):
        if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load):
            refs.add(sub.id)
    return refs


def _is_sys_path_or_cli_boilerplate(stmt: ast.stmt) -> bool:
    if isinstance(stmt, ast.If):
        # if __name__ == "__main__":
        test = stmt.test
        if (
            isinstance(test, ast.Compare)
            and len(test.ops) == 1
            and isinstance(test.ops[0], ast.Eq)
            and isinstance(test.left, ast.Name)
            and test.left.id == "__name__"
        ):
            return True
    src_line = ast.unparse(stmt)
    if "sys.path." in src_line or "Path(__file__)" in src_line:
        return True
    return False


class _ModuleAttrRewriter(ast.NodeTransformer):
    """Rewrites `alias.func(...)` -> `prefix_func(...)` when `import local_mod as alias` is used."""

    def __init__(self, alias_to_prefix: dict[str, str], alias_symbols: dict[str, set[str]]) -> None:
        self.alias_to_prefix = alias_to_prefix
        self.alias_symbols = alias_symbols

    def visit_Attribute(self, node: ast.Attribute) -> ast.AST:
        self.generic_visit(node)
        if isinstance(node.value, ast.Name) and node.value.id in self.alias_to_prefix:
            alias = node.value.id
            prefix = self.alias_to_prefix[alias]
            self.alias_symbols[alias].add(node.attr)
            new_name = f"{prefix}{node.attr}" if prefix else node.attr
            return ast.copy_location(ast.Name(id=new_name, ctx=node.ctx), node)
        return node


def extract_needed_from_local_module(
    mod_path: Path,
    needed_symbols: set[str],
    prefix: str = "",
    visited_stack: frozenset[Path] = frozenset(),
    emitted: dict[tuple[Path, str], set[int]] | None = None,
) -> tuple[list[str], list[ast.stmt]]:
    """Recursively extract & dead-code-prune only `needed_symbols` (+ transitive deps) from `mod_path`."""
    if mod_path in visited_stack:
        return [], []
    visited_stack = visited_stack | {mod_path}
    if emitted is None:
        emitted = {}

    code = mod_path.read_text(encoding="utf-8")
    tree = ast.parse(code)

    ext_imports: list[str] = []
    from_local: dict[str, tuple[Path, str]] = {}  # local_alias -> (path, orig_name)
    mod_aliases: dict[str, Path] = {}  # mod_alias -> path
    defs_in_order: list[tuple[list[str], ast.stmt]] = []

    for stmt in tree.body:
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant) and isinstance(stmt.value.value, str):
            continue
        if _is_sys_path_or_cli_boilerplate(stmt):
            continue
        if isinstance(stmt, ast.Import):
            kept_aliases = []
            for a in stmt.names:
                top = a.name.split(".")[0]
                loc = resolve_local_module(a.name)
                if loc is not None:
                    mod_aliases[a.asname or a.name] = loc
                elif top in ALLOWED_EXTERNAL_MODULES:
                    kept_aliases.append(a)
            if kept_aliases:
                ext_imports.append(ast.unparse(ast.Import(names=kept_aliases)))
            continue
        if isinstance(stmt, ast.ImportFrom):
            mod = stmt.module or ""
            top = mod.split(".")[0]
            loc = resolve_local_module(mod)
            if loc is not None:
                for a in stmt.names:
                    if a.name == "*":
                        # Expand all public defs from target
                        sub_code = loc.read_text(encoding="utf-8")
                        sub_tree = ast.parse(sub_code)
                        for s2 in sub_tree.body:
                            for dn in _defined_names(s2):
                                if not dn.startswith("_"):
                                    from_local[dn] = (loc, dn)
                    else:
                        from_local[a.asname or a.name] = (loc, a.name)
            elif top in ALLOWED_EXTERNAL_MODULES:
                ext_imports.append(ast.unparse(stmt))
            continue

        dnames = _defined_names(stmt)
        if dnames:
            defs_in_order.append((dnames, stmt))

    # Rewrite `mod_alias.attr` references inside defs
    alias_to_prefix = {al: f"_{al}_" for al in mod_aliases}
    alias_used_attrs: dict[str, set[str]] = {al: set() for al in mod_aliases}
    if alias_to_prefix:
        rewriter = _ModuleAttrRewriter(alias_to_prefix, alias_used_attrs)
        defs_in_order = [(dn, rewriter.visit(st)) for dn, st in defs_in_order]

    name_to_idx: dict[str, int] = {}
    for idx, (dnames, _) in enumerate(defs_in_order):
        for dn in dnames:
            name_to_idx[dn] = idx

    # Transitive reachability inside this module
    keep_indices: set[int] = set()
    needed_from_imports: dict[Path, set[str]] = {}
    needed_prefixed_mods: dict[tuple[Path, str], set[str]] = {}

    queue = list(needed_symbols)
    seen_sym: set[str] = set()
    while queue:
        sym = queue.pop()
        if sym in seen_sym:
            continue
        seen_sym.add(sym)
        if sym in name_to_idx:
            idx = name_to_idx[sym]
            if idx not in keep_indices:
                keep_indices.add(idx)
                _, st = defs_in_order[idx]
                for ref in _referenced_names(st):
                    if ref not in seen_sym:
                        queue.append(ref)
        elif sym in from_local:
            loc_p, orig_n = from_local[sym]
            needed_from_imports.setdefault(loc_p, set()).add(orig_n)

    # Check if any kept def used `mod_alias.attr`
    for al, loc_p in mod_aliases.items():
        pref = alias_to_prefix[al]
        for idx in keep_indices:
            _, st = defs_in_order[idx]
            for ref in _referenced_names(st):
                if ref.startswith(pref):
                    orig_attr = ref[len(pref) :]
                    needed_prefixed_mods.setdefault((loc_p, pref), set()).add(orig_attr)

    collected_stmts: list[ast.stmt] = []
    # 1. Upstream local imports first
    for loc_p, orig_names in needed_from_imports.items():
        sub_imp, sub_stmts = extract_needed_from_local_module(
            loc_p, orig_names, prefix="", visited_stack=visited_stack, emitted=emitted
        )
        ext_imports.extend(sub_imp)
        collected_stmts.extend(sub_stmts)
        # Handle alias renames (`from x import foo as bar`)
        for local_al, (lp, orig_n) in from_local.items():
            if lp == loc_p and orig_n in orig_names and local_al != orig_n:
                collected_stmts.append(ast.parse(f"{local_al} = {orig_n}").body[0])

    for (loc_p, pref), orig_attrs in needed_prefixed_mods.items():
        sub_imp, sub_stmts = extract_needed_from_local_module(
            loc_p, orig_attrs, prefix=pref, visited_stack=visited_stack, emitted=emitted
        )
        ext_imports.extend(sub_imp)
        collected_stmts.extend(sub_stmts)

    # 2. Kept statements in original declaration order (deduped across diamond imports)
    mod_key = (mod_path, prefix)
    already_emitted = emitted.setdefault(mod_key, set())
    emit_indices = [idx for idx in sorted(keep_indices) if idx not in already_emitted]
    already_emitted.update(emit_indices)

    defined_set = {dn for idx in keep_indices for dn in defs_in_order[idx][0]}
    if prefix:
        class _PrefixRenamer(ast.NodeTransformer):
            def visit_FunctionDef(self, n: ast.FunctionDef) -> ast.AST:
                self.generic_visit(n)
                if n.name in defined_set:
                    n.name = f"{prefix}{n.name}"
                return n

            def visit_ClassDef(self, n: ast.ClassDef) -> ast.AST:
                self.generic_visit(n)
                if n.name in defined_set:
                    n.name = f"{prefix}{n.name}"
                return n

            def visit_Name(self, n: ast.Name) -> ast.AST:
                if n.id in defined_set:
                    return ast.copy_location(ast.Name(id=f"{prefix}{n.id}", ctx=n.ctx), n)
                return n

        ren = _PrefixRenamer()
        for idx in emit_indices:
            collected_stmts.append(ren.visit(defs_in_order[idx][1]))
    else:
        for idx in emit_indices:
            collected_stmts.append(defs_in_order[idx][1])

    return ext_imports, collected_stmts


def inline_cubicwave_program(prog_path: Path) -> str | None:
    """Return a clean, self-contained Python module defining `def build():` (and `PIECE_META` if present),
    with all sibling `CubicWave` helper modules AST-inlined and dead-code-pruned."""
    code = prog_path.read_text(encoding="utf-8")
    tree = ast.parse(code)
    if not any(isinstance(n, ast.FunctionDef) and n.name == "build" for n in tree.body):
        return None

    doc = ast.get_docstring(tree)
    ext_imports: list[str] = []
    from_local: dict[str, tuple[Path, str]] = {}
    mod_aliases: dict[str, Path] = {}
    body_stmts: list[ast.stmt] = []

    for idx, stmt in enumerate(tree.body):
        if idx == 0 and isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant) and isinstance(stmt.value.value, str):
            continue
        if _is_sys_path_or_cli_boilerplate(stmt):
            continue
        if isinstance(stmt, ast.Import):
            kept = []
            for a in stmt.names:
                top = a.name.split(".")[0]
                loc = resolve_local_module(a.name)
                if loc is not None:
                    mod_aliases[a.asname or a.name] = loc
                elif top in ALLOWED_EXTERNAL_MODULES:
                    kept.append(a)
            if kept:
                ext_imports.append(ast.unparse(ast.Import(names=kept)))
            continue
        if isinstance(stmt, ast.ImportFrom):
            mod = stmt.module or ""
            top = mod.split(".")[0]
            loc = resolve_local_module(mod)
            if loc is not None:
                for a in stmt.names:
                    if a.name == "*":
                        sub_tree = ast.parse(loc.read_text(encoding="utf-8"))
                        for s2 in sub_tree.body:
                            for dn in _defined_names(s2):
                                if not dn.startswith("_"):
                                    from_local[dn] = (loc, dn)
                    else:
                        from_local[a.asname or a.name] = (loc, a.name)
            elif top in ALLOWED_EXTERNAL_MODULES:
                ext_imports.append(ast.unparse(stmt))
            continue
        body_stmts.append(stmt)

    if not from_local and not mod_aliases:
        # Already standalone: strip CLI boilerplate only and re-emit cleanly
        lines: list[str] = []
        if doc:
            lines.append(f'"""{doc}"""')
        seen_imp: list[str] = []
        for imp in ext_imports:
            if imp not in seen_imp:
                seen_imp.append(imp)
        lines.extend(seen_imp)
        if seen_imp:
            lines.append("")
        for st in body_stmts:
            lines.append(ast.unparse(st))
        return "\n".join(lines).rstrip() + "\n"

    alias_to_prefix = {al: f"_{al}_" for al in mod_aliases}
    alias_used_attrs: dict[str, set[str]] = {al: set() for al in mod_aliases}
    if alias_to_prefix:
        rewriter = _ModuleAttrRewriter(alias_to_prefix, alias_used_attrs)
        body_stmts = [rewriter.visit(st) for st in body_stmts]

    all_refs: set[str] = set()
    local_defs: set[str] = set()
    for st in body_stmts:
        local_defs.update(_defined_names(st))
        all_refs.update(_referenced_names(st))

    needed_by_path: dict[Path, set[str]] = {}
    for sym, (loc_p, orig_n) in from_local.items():
        if sym in all_refs and sym not in local_defs:
            needed_by_path.setdefault(loc_p, set()).add(orig_n)

    inlined_stmts: list[ast.stmt] = []
    emitted: dict[tuple[Path, str], set[int]] = {}
    for loc_p, orig_names in needed_by_path.items():
        sub_imp, sub_stmts = extract_needed_from_local_module(
            loc_p, orig_names, prefix="", visited_stack=frozenset({prog_path}), emitted=emitted
        )
        ext_imports.extend(sub_imp)
        inlined_stmts.extend(sub_stmts)
        for local_al, (lp, orig_n) in from_local.items():
            if lp == loc_p and orig_n in orig_names and local_al != orig_n and local_al in all_refs:
                inlined_stmts.append(ast.parse(f"{local_al} = {orig_n}").body[0])

    for al, loc_p in mod_aliases.items():
        pref = alias_to_prefix[al]
        used = {r[len(pref) :] for r in all_refs if r.startswith(pref)}
        if used:
            sub_imp, sub_stmts = extract_needed_from_local_module(
                loc_p, used, prefix=pref, visited_stack=frozenset({prog_path}), emitted=emitted
            )
            ext_imports.extend(sub_imp)
            inlined_stmts.extend(sub_stmts)

    # Deduplicate imports (`from __future__` always first!)
    fut_imps: list[str] = []
    std_imps: list[str] = []
    for imp in ext_imports:
        if imp.startswith("from __future__"):
            if imp not in fut_imps:
                fut_imps.append(imp)
        else:
            if imp not in std_imps:
                std_imps.append(imp)
    if not any("sand3d" in imp for imp in std_imps):
        std_imps.insert(0, "import sand3d as s3d")

    out_lines: list[str] = []
    if doc:
        out_lines.append(f'"""{doc}"""')
    out_lines.extend(fut_imps)
    out_lines.extend(std_imps)
    out_lines.append("")
    for st in inlined_stmts:
        out_lines.append(ast.unparse(st))
    for st in body_stmts:
        out_lines.append(ast.unparse(st))

    result = "\n".join(out_lines).rstrip() + "\n"
    ast.parse(result)
    return result


# ---------------------------------------------------------------------------
# Trap A Fix: Sandflow Parquet `entry` -> `def build():` AST Normalizer
# ---------------------------------------------------------------------------

def normalize_sandflow_entry(code: str, entry: str | None) -> str | None:
    """Normalize any upstream `Sandflow/sand3d-*` program so `def build():` is the clean entrypoint."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return None

    # Strip `if __name__ == "__main__":` blocks
    new_body: list[ast.stmt] = [st for st in tree.body if not _is_sys_path_or_cli_boilerplate(st)]
    tree.body = new_body

    func_names = {st.name for st in tree.body if isinstance(st, ast.FunctionDef)}
    if "build" in func_names and (not entry or entry == "build"):
        return code.strip() + "\n"

    target_entry = (entry or "").strip()
    if target_entry and target_entry in func_names:
        # Check whether `target_entry` is referenced anywhere else in the module (e.g., recursive call)
        other_refs: set[str] = set()
        target_fn: ast.FunctionDef | None = None
        for st in tree.body:
            if isinstance(st, ast.FunctionDef) and st.name == target_entry:
                target_fn = st
                # Check body of target_fn itself for recursion
                for sub in ast.walk(st):
                    if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load) and sub.id == target_entry:
                        other_refs.add(target_entry)
            else:
                other_refs.update(_referenced_names(st))

        if target_fn is not None and target_entry not in other_refs and "build" not in func_names:
            # Clean exact token replacement on the `def <target_entry>(` declaration line so original formatting stays intact!
            pat = re.compile(rf"^(\s*def\s+){re.escape(target_entry)}(\s*\()", flags=re.MULTILINE)
            replaced, n_sub = pat.subn(r"\1build\2", code, count=1)
            if n_sub == 1:
                # Strip trailing __main__ block if present
                replaced = re.sub(r'\n+if\s+__name__\s*==\s*["\']__main__["\']\s*:[\s\S]*$', "", replaced, flags=re.MULTILINE)
                ast.parse(replaced)
                return replaced.rstrip() + "\n"

        # Fallback wrapper when `target_entry` is referenced elsewhere or `build` needs forwarding
        cleaned = re.sub(r'\n+if\s+__name__\s*==\s*["\']__main__["\']\s*:[\s\S]*$', "", code, flags=re.MULTILINE).rstrip()
        wrapped = f"{cleaned}\n\n\ndef build():\n    return {target_entry}()\n"
        ast.parse(wrapped)
        return wrapped

    return None


# ---------------------------------------------------------------------------
# Trap B Fix: `Sandflow/sand3d-nature` Ground / Turf Patch Detector & Tagger
# ---------------------------------------------------------------------------

_GROUND_CODE_RE = re.compile(
    r"(?:def\s+[a-z0-9_]*(?:ground|soil|turf|carpet|mud_patch|sand_patch|pebble_bed|moss_bed|reef_ground|floor_patch|terrain|substrat)[a-z0-9_]*\s*\("
    r"|\bground\s*=\s*[a-z0-9_]+\("
    r"|s3d\.snap\(\s*ground\b)",
    flags=re.IGNORECASE,
)

_GROUND_PROMPT_RE = re.compile(
    r"\b(?:ground\s+patch|bare\s+soil|grass\s+carpet|moss\s+carpet|sandy\s+bed|generous\s+area|scattered\s+pebbles|terrain\s+patch|forest\s+floor\s+patch)\b",
    flags=re.IGNORECASE,
)

NATURE_GROUND_TAG = "Include a matching low-poly terrain ground base patch seated at z = 0 underneath the subject."


def detect_and_tag_nature_ground(prompt: str, code: str) -> tuple[str, bool]:
    """Detect whether a `sand3d-nature` program builds a ground/soil/turf slab underneath the asset,
    and explicitly tag the prompt so standalone objects never grow unexpected swamp turf."""
    has_ground = bool(_GROUND_CODE_RE.search(code) or _GROUND_PROMPT_RE.search(prompt))
    clean_prompt = " ".join(prompt.strip().split())
    if has_ground and "ground base patch" not in clean_prompt.lower():
        if not clean_prompt.endswith((".", "!", "?")):
            clean_prompt += "."
        clean_prompt = f"{clean_prompt} {NATURE_GROUND_TAG}"
    return clean_prompt, has_ground
