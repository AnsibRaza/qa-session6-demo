# The checks a change has to pass before a person looks at it.
#
#   python check_rules.py            rules for the whole suite (the pipeline runs this)
#   python check_rules.py --repair   also: did a repair stay inside its limits?
#
# It reads the code. It does not run the tests, and it does not replace reading the diff.

import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent


def suite_problems():
    problems = []
    for path in sorted(ROOT.glob("tests/*.py")) + sorted(ROOT.glob("pages/*.py")):
        name = path.relative_to(ROOT).as_posix()
        source = path.read_text(encoding="utf-8")
        is_test_file = name.startswith("tests/")

        for number, line in enumerate(source.splitlines(), 1):
            if line.lstrip().startswith("#"):
                continue
            if re.search(r"time\.sleep|wait_for_timeout", line):
                problems.append(f"{name}:{number} fixed wait")
            if is_test_file and re.search(r"\bpage\.|\.locator\(|\bget_by_\w+\(", line):
                problems.append(f"{name}:{number} locator or page call in a test")

        if not is_test_file:
            continue
        for node in ast.walk(ast.parse(source)):
            if not isinstance(node, ast.FunctionDef) or not node.name.startswith("test_"):
                continue
            inside = list(ast.walk(node))
            checks = any(isinstance(n, ast.Assert) for n in inside) or any(
                isinstance(n, ast.Call) and getattr(n.func, "id", "") == "expect" for n in inside)
            if not checks:
                problems.append(f"{name}:{node.lineno} {node.name} checks nothing")
            for decorator in node.decorator_list:
                call = decorator if isinstance(decorator, ast.Call) else None
                target = call.func if call else decorator
                if getattr(target, "attr", "") in ("skip", "xfail"):
                    if not call or "reason" not in [k.arg for k in call.keywords]:
                        problems.append(f"{name}:{node.lineno} {node.name} is skipped or xfail with no reason")
    return problems


def git(*arguments):
    result = subprocess.run(["git", *arguments], cwd=ROOT, capture_output=True,
                            text=True, encoding="utf-8")
    if result.returncode != 0:
        sys.exit(f"git failed: {result.stderr.strip()}")
    return result.stdout


def repair_problems():
    # A repair may change page classes only. Anything else needs a person to say yes.
    changed = git("diff", "--name-only", "--relative", "HEAD").splitlines()
    changed += git("ls-files", "--others", "--exclude-standard").splitlines()
    problems = [f"{name} changed, outside pages/" for name in changed if not name.startswith("pages/")]

    for line in git("diff", "-U0", "--relative", "HEAD", "--", "pages").splitlines():
        if line.startswith("-") and not line.startswith("---") and "expect(" in line:
            problems.append(f"a check was removed from a page class: {line[1:].strip()}")
        if line.startswith("+") and not line.startswith("+++") and "timeout" in line:
            problems.append(f"a timeout was added: {line[1:].strip()}")
    return problems


if __name__ == "__main__":
    found = suite_problems()
    if "--repair" in sys.argv:
        found += repair_problems()
    for problem in found:
        print("STOP:", problem)
    print(f"{len(found)} problem(s)" if found else "Rules OK")
    sys.exit(1 if found else 0)
