import argparse, json, sys
from pathlib import Path
from factory_core.demo import build
from factory_core.golden import check_godot_goldens, prepare_godot_golden_contract
from factory_core.schema_export import export_schemas
from factory_core.verify import verify_repository

def main(argv=None):
    parser = argparse.ArgumentParser(prog="inkctl")
    sub = parser.add_subparsers(dest="command", required=True)
    demo = sub.add_parser("demo-build")
    demo.add_argument("--repo", default=".")
    demo.add_argument("--clean", action="store_true")
    schema = sub.add_parser("schema-export")
    schema.add_argument("--repo", default=".")
    verify = sub.add_parser("verify")
    verify.add_argument("--repo", default=".")
    golden = sub.add_parser("golden")
    golden_sub = golden.add_subparsers(dest="golden_command", required=True)
    prepare = golden_sub.add_parser("godot-prepare")
    prepare.add_argument("--repo", default=".")
    check = golden_sub.add_parser("godot-check")
    check.add_argument("--repo", default=".")
    args = parser.parse_args(argv)
    repo = Path(getattr(args, "repo", ".")).resolve()
    try:
        if args.command == "demo-build":
            result = build(repo, args.clean)
        elif args.command == "schema-export":
            result = {"status":"PASS", "schemas":[str(path) for path in export_schemas(repo / "schemas")]}
        elif args.command == "verify":
            result = verify_repository(repo)
        elif args.command == "golden" and args.golden_command == "godot-prepare":
            result = prepare_godot_golden_contract(repo)
        elif args.command == "golden" and args.golden_command == "godot-check":
            result = check_godot_goldens(repo).model_dump(mode="json")
        else:
            raise AssertionError("unhandled command")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except Exception as exc:
        print(json.dumps({"status":"FAIL", "error_type":type(exc).__name__, "error":str(exc)}), file=sys.stderr)
        return 1
