"""Bundle path shim (loaded automatically when tools/pathshim is on PYTHONPATH; run_all.sh does this).

The frozen, hash-registered project modules hard-code '/workspace/lab/...' (the lab box layout). Their bytes on disk must stay
identical so the PREREG / GATE0 / A5 / DEPTH_PLAN / E3 hash gates still pass. Instead of editing them, this shim rewrites the
string '/workspace/lab' -> $VFC_LAB_ROOT (the bundle's lab/ dir) IN MEMORY, only for Python source files located under
$VFC_LAB_ROOT, at import time. Nothing on disk changes; no bytecode cache is used for those files.

If $VFC_TRACE is set, every file open whose path starts with '/workspace/lab' but lies OUTSIDE the bundle (the parent of
$VFC_LAB_ROOT) is appended to $VFC_TRACE (leak detector: a self-contained run must log zero such opens)."""
import os, sys
ROOT = os.environ.get('VFC_LAB_ROOT')
if ROOT:
    import importlib.machinery as _M
    ROOT = os.path.abspath(ROOT)
    _OLD, _NEW = b'/workspace/lab', ROOT.encode()
    _orig_s2c = _M.SourceFileLoader.source_to_code
    _orig_get_code = _M.SourceFileLoader.get_code
    def _get_code(self, fullname):
        path = self.get_filename(fullname)
        if os.path.abspath(path).startswith(ROOT + os.sep):
            data = self.get_data(path)
            return _orig_s2c(self, data.replace(_OLD, _NEW), path)
        return _orig_get_code(self, fullname)
    _M.SourceFileLoader.get_code = _get_code
    sys.dont_write_bytecode = True
TRACE = os.environ.get('VFC_TRACE')
if TRACE:
    _BUNDLE = os.path.dirname(ROOT) if ROOT else '/nonexistent'
    def _hook(ev, args):
        if ev == 'open' and args and isinstance(args[0], (str, bytes, os.PathLike)):
            p = os.fsdecode(args[0])
            if p.startswith('/workspace/lab') and not p.startswith(_BUNDLE + os.sep) and not p.startswith(TRACE):
                with open(TRACE, 'a') as f: f.write(f'{os.getpid()} {p}\n')
    sys.addaudithook(_hook)
