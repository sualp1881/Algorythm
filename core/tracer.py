import sys

class ExecutionTracer:
    def __init__(self):
        self.events = []
        self.depth = 0

    def _trace_func(self, frame, event, arg):
        func_name = frame.f_code.co_name
        
        if func_name in ("_trace_func", "<genexpr>"):
            return self._trace_func

        if event == "call":
            self.depth += 1
            self.events.append({
                "type": "call",
                "line": frame.f_lineno,
                "func": func_name,
                "depth": self.depth
            })
        elif event == "line":
            self.events.append({
                "type": "line",
                "line": frame.f_lineno,
                "func": func_name,
                "depth": self.depth
            })
        elif event == "return":
            self.events.append({
                "type": "return",
                "line": frame.f_lineno,
                "func": func_name,
                "depth": self.depth
            })
            self.depth = max(0, self.depth - 1)

        return self._trace_func

    def run(self, code_str: str):
        self.events = []
        self.depth = 0
        compiled_code = compile(code_str, "<user_code>", "exec")
        execution_scope = {}
        
        sys.settrace(self._trace_func)
        try:
            exec(compiled_code, execution_scope)
        finally:
            sys.settrace(None)
            
        return self.events
