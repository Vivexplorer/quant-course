# Runs one cell and reports what happened as JSON. Used by the page and by scripts/verify-lessons.mjs alike.
import ast, base64, io, json, sys, traceback, math, warnings
_space = {"__name__": "__main__"}
_cases = []
# LightGBM names the columns itself and then complains that they had no names. Nothing for the learner to do.
warnings.filterwarnings("ignore", message="X does not have valid feature names")

def _close(a, b, tol):
    if hasattr(a, "tolist"): a = a.tolist()
    if hasattr(b, "tolist"): b = b.tolist()
    if isinstance(a, (str, bytes, bool, type(None))) or isinstance(b, (str, bytes, bool, type(None))):
        return type(a) is type(b) and a == b if isinstance(b, bool) else a == b
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_close(a[k], b[k], tol) for k in b)
    if hasattr(a, "tolist"): a = a.tolist()
    if hasattr(b, "tolist"): b = b.tolist()
    if isinstance(b, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(b) and all(_close(x, y, tol) for x, y in zip(a, b))
    try:
        return math.isclose(a, b, rel_tol=tol, abs_tol=tol)
    except TypeError:
        return a == b

def case(name, run, want, tol=1e-9):
    """One test: `run` is a function with no arguments, `want` what it should return."""
    try:
        got = run()
        ok = bool(_close(got, want, tol))
        shown = repr(got)
    except Exception as e:
        ok, shown = False, f"{type(e).__name__}: {e}"
    _cases.append({"name": name, "ok": ok, "got": shown[:300], "want": repr(want)[:300]})

def _images():
    if "matplotlib.pyplot" not in sys.modules: return []
    import matplotlib.pyplot as plt
    out = []
    for n in plt.get_fignums():
        b = io.BytesIO(); plt.figure(n).savefig(b, format="png", dpi=140, bbox_inches="tight"); out.append(base64.b64encode(b.getvalue()).decode())
    plt.close("all")
    return out

def _style(code):
    if "matplotlib" in code and "matplotlib" not in sys.modules:
        import matplotlib
        matplotlib.use("agg")
        warnings.filterwarnings("ignore", category=matplotlib.MatplotlibDeprecationWarning)  # its own drawing code, not the learner's
        warnings.filterwarnings("ignore", message="FigureCanvasAgg is non-interactive")  # charts appear below the cell with or without plt.show()
        from cycler import cycler
        ink, mute, rule, page = "#e6eaed", "#a3adb5", "#283038", "#12171c"
        matplotlib.rcParams.update({"figure.figsize": (8, 3.8), "figure.facecolor": page, "axes.facecolor": page, "savefig.facecolor": page, "text.color": ink, "axes.labelcolor": mute, "xtick.color": mute, "ytick.color": mute, "axes.edgecolor": rule, "grid.color": rule, "axes.grid": True, "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False, "axes.prop_cycle": cycler(color=["#7fb2d6", "#ff7a1a", "#6cc3a0", "#f07a86", "#a3adb5", "#54718a"])})

def _numpy(code):
    """The page's NumPy gives nan for a matrix without an inverse. Everywhere else it raises an error, so do the same here."""
    if "numpy" not in sys.modules and "numpy" not in code: return
    import numpy as np
    if hasattr(np.linalg, "_checked"): return
    def checked(f, message):
        def g(a, *rest, **named):
            r = f(a, *rest, **named)
            if np.isnan(r).any() and np.isfinite(a).all() and all(np.isfinite(x).all() for x in rest[:1] if not isinstance(x, bool)): raise np.linalg.LinAlgError(message)
            return r
        g.__name__, g.__doc__ = f.__name__, f.__doc__
        return g
    np.linalg.inv, np.linalg.solve = checked(np.linalg.inv, "Singular matrix"), checked(np.linalg.solve, "Singular matrix")
    np.linalg.cholesky = checked(np.linalg.cholesky, "Matrix is not positive definite")
    np.linalg._checked = True

def _line(e):
    if isinstance(e, SyntaxError): return e.lineno
    hits = [f.lineno for f in traceback.extract_tb(e.__traceback__) if f.filename == "<cell>"]
    return hits[-1] if hits else None

def _run(code, tests=None):
    _cases.clear()
    try:
        _style(code); _numpy(code)
        tree = ast.parse(code, "<cell>")
        last = tree.body.pop() if tree.body and isinstance(tree.body[-1], ast.Expr) and not code.rstrip().endswith(";") else None
        exec(compile(tree, "<cell>", "exec"), _space)
        value = eval(compile(ast.Expression(last.value), "<cell>", "eval"), _space) if last else None
        if tests:
            _space["case"] = case
            exec(compile(tests, "<tests>", "exec"), _space)
        r = {"images": _images()}
        if value is not None and not type(value).__module__.startswith("matplotlib") and not (isinstance(value, (list, tuple)) and value and type(value[0]).__module__.startswith("matplotlib")):
            if type(value).__module__.startswith("pandas") and hasattr(value, "to_frame"): value = value.to_frame()
            if hasattr(value, "to_html"): r["html"] = value.to_html(max_rows=20, border=0)
            else: r["text"] = repr(value)[:20000]
        if tests: r["cases"] = _cases
        return json.dumps(r)
    except (Exception, SystemExit, KeyboardInterrupt) as e:
        if "matplotlib.pyplot" in sys.modules: sys.modules["matplotlib.pyplot"].close("all")
        return json.dumps({"error": {"kind": type(e).__name__, "message": str(e) if not isinstance(e, SyntaxError) else e.msg, "line": _line(e)}})
