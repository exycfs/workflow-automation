"""Workflow execution engine."""
import subprocess, time

class WorkflowEngine:
    def __init__(self, dry_run=False):
        self.dry_run = dry_run
        self.context = {}

    def execute(self, config: dict) -> dict:
        steps = config.get("steps", [])
        completed = 0
        for i, step in enumerate(steps):
            name = step.get("name", f"step_{i}")
            if "if" in step and not self._eval_condition(step["if"]):
                print(f"  SKIP: {name} (condition not met)")
                continue
            if "run" in step:
                result = self._run_command(step["run"])
                if result["exit_code"] != 0 and step.get("required", False):
                    return {"status": "failed", "steps_run": completed, "steps_total": len(steps)}
            elif "http" in step:
                result = self._http_request(step["http"])
            elif "delay" in step:
                if not self.dry_run: time.sleep(int(step["delay"]))
                result = {"status": "ok"}
            else:
                result = {"status": "skipped"}
            self.context[f"step_{i}"] = result
            completed += 1
            print(f"  DONE: {name}")
        return {"status": "success", "steps_run": completed, "steps_total": len(steps)}

    def _run_command(self, cmd):
        if self.dry_run: return {"exit_code": 0, "output": "[dry-run]"}
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)
        return {"exit_code": r.returncode, "output": r.stdout + r.stderr}

    def _http_request(self, config):
        if self.dry_run: return {"status": "ok"}
        import requests
        r = requests.request(config.get("method", "GET"), config["url"], json=config.get("body"), headers=config.get("headers", {}))
        return {"status_code": r.status_code, "body": r.text[:500]}

    def _eval_condition(self, expr):
        try: return bool(eval(expr, {"__builtins__": {}}, self.context))
        except: return False
