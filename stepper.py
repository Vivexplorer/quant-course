# Records what each line of a small program does. Used by the program stepper.
import io, json, sys
from contextlib import redirect_stdout

def _show(v):
    if v is None or isinstance(v, (bool, int, float, str, list, tuple, dict, set)):
        return repr(v)[:80]
    return None

def _record(code, limit=300):
    steps, out, space = [], io.StringIO(), {"__name__": "__main__"}
    class Full(Exception): pass
    def trace(frame, event, arg):
        if frame.f_code.co_filename != "<cell>": return None
        if event in ("line", "return"):
            names = {k: s for k, v in frame.f_locals.items() if not k.startswith("__") and (s := _show(v)) is not None}
            steps.append({"line": frame.f_lineno, "event": event, "where": frame.f_code.co_name, "names": names, "out": out.getvalue()})
            if len(steps) >= limit: raise Full
        return trace
    error = None
    try:
        program = compile(code, "<cell>", "exec")
        with redirect_stdout(out):
            sys.settrace(trace)
            try: exec(program, space)
            finally: sys.settrace(None)
    except Full: error = f"Stopped after {limit} steps."
    except Exception as e: error = f"{type(e).__name__}: {e}"
    for s in steps: print(json.dumps(s))
    print(json.dumps({"error": error}))
