"""residue-grammar-r97-load.py — RUN 97: the hyphen-safe loader surface.
THE CLASS [the run's own find, the discipline's instance 25]: a
hyphen-bearing FILE's importable module name contains the same hyphens
(find_spec('residue-grammar-r97') resolves; find_spec('residue_grammar
_r97') is None) — import statements can't carry hyphens, so any
import-relationship across hyphen-named files must go through a LOADER
surface, never a statement. Registered: cross-instrument imports in
this repo use SourceFileLoader-by-absolute-path (the run-85 lesson's
import-face); every new sibling names ITS loader in its own head."""
import importlib.machinery
import importlib.util
import os

_R = os.path.dirname(os.path.abspath(__file__))


def load(stem):
    """Import a (possibly hyphen-named) sibling module by file stem.
    ONE canonical loader for the hyphen class."""
    path = os.path.join(_R, stem + ".py")
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    loader = importlib.machinery.SourceFileLoader(stem, path)
    spec = importlib.util.spec_from_loader(loader.name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod