"""Validate every lesson: example runs, solution runs + defines the expected
variable (after any check_code), and the checker accepts the reference solution.

Run:  python test_curriculum.py
"""
from curriculum import MODULES, lesson_index
from app import base_env, exec_plain, run_user_code, check_answer

LESSONS = lesson_index(MODULES)


def main():
    failures = []
    total = 0
    for module in MODULES:
        for ls in module["lessons"]:
            total += 1
            lid = ls["id"]
            setup = ls.get("setup", "")
            check_code = ls.get("check_code", "")
            expects = ls.get("expects", "result")

            if ls.get("example"):
                try:
                    env = base_env()
                    exec_plain(setup, env)
                    run_user_code(ls["example"], env)
                except Exception as e:
                    failures.append((lid, "example", repr(e)))

            try:
                env = base_env()
                exec_plain(setup, env)
                run_user_code(ls["solution"], env)
                exec_plain(check_code, env)
                if expects not in env:
                    failures.append((lid, "solution", f"missing `{expects}`"))
            except Exception as e:
                failures.append((lid, "solution", repr(e)))
                continue

            try:
                res = check_answer(ls, ls["solution"])
                if not res.get("passed"):
                    failures.append((lid, "checker", res.get("message", "")))
            except Exception as e:
                failures.append((lid, "checker", repr(e)))

    print(f"Lessons checked: {total}")
    if failures:
        print(f"\nFAILURES ({len(failures)}):")
        for lid, stage, msg in failures:
            print(f"  [{lid}] {stage}: {msg}")
        raise SystemExit(1)
    print("All lessons valid - OK")


if __name__ == "__main__":
    main()
