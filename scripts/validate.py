#!/usr/bin/env python3
"""Check artifact consistency without network or credentials; --live is read-only."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlsplit
from build_prices import check_or_write
from build_models import ROOT, ORIGIN, PROTOCOLS, MODEL_ID, PRICE, UNITS, safe_example


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(root: Path = ROOT):
    spec = json.loads((root / "openapi/neironych-api.json").read_text())
    idx = json.loads((root / "apis.json").read_text())
    data = json.loads((root / "data/models.json").read_text())
    require(spec["openapi"] == "3.1.0" and spec["servers"] == [{"url": ORIGIN}], "unexpected OpenAPI version or origin")
    require(data["schema_version"] == 1 and data["currency"] == "RUB", "unexpected catalog version")
    require(data["sources"] == [ORIGIN + "/v1/models", ORIGIN + "/api/v1/catalog/pricing"], "unexpected catalog sources")
    paths = spec["paths"]
    require(PROTOCOLS <= set(paths), "missing documented generation path")
    for path in ("/v1/models", "/api/v1/catalog/pricing"):
        require(paths[path]["get"]["security"] == [], "public catalog incorrectly requires credentials")
    for path in PROTOCOLS:
        op = paths[path]["post"]
        require({"$ref": "#/components/parameters/IdempotencyKey"} in op["parameters"], "missing paid-operation key")
        require(op["security"], "paid operation lacks auth")
    models = data["models"]
    require(models and len(models) == len({m["id"] for m in models}), "empty or duplicate models")
    for m in models:
        require(set(m) == {"id", "name", "category", "documentation_url", "agent_contract_url", "endpoint", "limits_ru", "examples", "rates"}, "unexpected model metadata")
        require(MODEL_ID.fullmatch(m["id"]) is not None, "invalid model identifier")
        require(m["category"] in {"text", "image", "video"}, "invalid category")
        for field in ("documentation_url", "agent_contract_url"):
            u = urlsplit(m[field])
            require(u.scheme + "://" + u.netloc == ORIGIN and u.path == "/docs", "unexpected model documentation origin")
        require(m["endpoint"] in PROTOCOLS and m["examples"] and m["rates"], "incomplete model contract")
        require(m["examples"][0]["path"] == m["endpoint"], "missing primary example")
        for example in m["examples"]:
            require(set(example) == {"path", "body"} and example["path"] in PROTOCOLS and example["body"]["model"] == m["id"], "example mismatch")
            safe_example(example["body"])
        seen = set()
        for row in m["rates"]:
            require(set(row) == {"mode", "resolution", "billing_unit", "price_rub"}, "unexpected tariff metadata")
            require(isinstance(row["price_rub"], str) and PRICE.fullmatch(row["price_rub"]) and row["billing_unit"] in UNITS, "invalid tariff")
            key = row["mode"], row["resolution"], row["billing_unit"]
            require(key not in seen, "duplicate tariff")
            seen.add(key)
    def visit(value):
        if isinstance(value, dict):
            if "$ref" in value:
                ref = value["$ref"]
                require(ref.startswith("#/"), "unexpected external schema reference")
                resolved = spec
                for segment in ref[2:].split("/"):
                    resolved = resolved[segment.replace("~1", "/").replace("~0", "~")]
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)
    visit(spec)
    all_operations = [(path, method, op) for path, methods in paths.items() for method, op in methods.items()]
    require(len({op["operationId"] for _, _, op in all_operations}) == len(all_operations), "duplicate operations")
    # The published index's raw URLs are checked locally against tracked artifacts.
    raw = "https://raw.githubusercontent.com/neuronych/api-integrations/main/"
    require(idx["url"] == raw + "apis.json", "invalid APIs.json self URL")
    for api in idx["apis"]:
        require(api["baseURL"] == ORIGIN, "unexpected catalog API origin")
        for prop in api["properties"]:
            url = prop["url"]
            if url.startswith(raw):
                target = (root / url[len(raw):]).resolve()
                require(target.is_relative_to(root.resolve()) and target.is_file(), "missing catalog index target")
            else:
                require(url.startswith(ORIGIN + "/"), "unexpected catalog link")
    check_or_write(root, check=True)
    print(f"Validated {len(models)} models, {sum(len(m['rates']) for m in models)} prices, {len(all_operations)} operations and local references")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="compare current public source data (no paid requests)")
    args = parser.parse_args()
    validate()
    if args.live:
        subprocess.run([sys.executable, str(ROOT / "scripts/build_models.py"), "--check"], check=True)


if __name__ == "__main__":
    main()
