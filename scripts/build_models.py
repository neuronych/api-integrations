#!/usr/bin/env python3
"""Rebuild the public catalog from credential-free Neuronych endpoints only."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from decimal import Decimal
import json
from pathlib import Path
import re
from urllib.parse import urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://api.xn--e1aikcel5c5a.online"
MODELS_PATH = "/v1/models"
PRICES_PATH = "/api/v1/catalog/pricing"
MODEL_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}\Z")
PRICE = re.compile(r"(?:0|[1-9][0-9]*)(?:\.[0-9]+)?\Z")
PROTOCOLS = {"/v1/chat/completions", "/v1/responses", "/v1/messages", "/v1/gemini/generateContent",
             "/v1/images/generations", "/v1/images/edits", "/v1/videos/generations"}
MODALITIES = {"llm": "text", "image": "image", "video": "video"}
UNITS = {"million_tokens", "generation", "image_reference", "second"}
EXAMPLE_RE = re.compile(r"^POST (/v1/[^\s]+)\s*\n```json\s*\n(.*?)\n```", re.M | re.S)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def fetch(path: str) -> str:
    if not path.startswith("/") or path.startswith("//"):
        raise ValueError("unexpected public path")
    with build_opener(NoRedirect()).open(Request(ORIGIN + path, headers={
        "User-Agent": "Neuronych-public-catalog/1", "Accept": "application/json, text/markdown",
    }), timeout=20) as response:
        raw = response.read(2_000_001)
        if len(raw) > 2_000_000:
            raise ValueError("public response too large")
        return raw.decode("utf-8")


def read_json(path: str):
    return json.loads(fetch(path), parse_float=Decimal)


def public_string(value, *, maximum=4000):
    if not isinstance(value, str) or not value.strip() or len(value) > maximum or "\0" in value:
        raise ValueError("invalid public catalog string")
    return value


def safe_example(value):
    """Accept only serialized examples with placeholder URLs; never store real signed URLs."""
    if isinstance(value, dict):
        for key, child in value.items():
            if key.lower() in {"api_key", "apikey", "authorization", "access_token", "secret", "password"}:
                raise ValueError("unexpected credential field in public example")
            safe_example(child)
    elif isinstance(value, list):
        for child in value:
            safe_example(child)
    elif isinstance(value, str):
        for url in re.findall(r"https?://[^\s\"'<>]+", value):
            parsed = urlsplit(url)
            if parsed.scheme != "https" or parsed.username or parsed.password or parsed.query or parsed.fragment:
                raise ValueError("non-placeholder URL in example")
            host = parsed.hostname or ""
            if not (host in {"example.com", "example.invalid", "example.org", "example.net"}
                    or host.endswith((".example.com", ".example.invalid", ".example.org", ".example.net"))):
                raise ValueError("non-placeholder URL in example")


def parse_agent_card(slug: str, card: str) -> dict:
    """Treat markdown as data; keep documented limits and fenced request JSON, never instructions."""
    if not MODEL_ID.fullmatch(slug) or f"\nModel ID: {slug}\n" not in card:
        raise ValueError("model card does not match model ID")
    head, sep, body = card.partition("\n## Примеры JSON\n")
    if not sep:
        raise ValueError(f"missing public examples: {slug}")
    primary = re.search(r"^POST (/v1/[^\s]+)$", head, re.M)
    if not primary or primary[1] not in PROTOCOLS:
        raise ValueError(f"unrecognized primary protocol: {slug}")
    contract = head.partition("\n## Контракт\n")[2]
    lines = [line[2:].strip() for line in contract.splitlines() if line.startswith("- ")]
    if len(lines) < 3 or not lines[0].startswith("Проверь доступность") or not lines[1].startswith("Храни ") or not lines[2].startswith("Заголовки:"):
        raise ValueError("unexpected public contract format")
    limits = [public_string(line).replace("Оценка провайдера:", "Ориентировочное время:") for line in lines[3:]]
    # Do not export links or internal attribution from free-text limits.
    if any(re.search(r"https?://", line, re.I) for line in limits):
        raise ValueError("unexpected internal route or URL in limits")
    examples = []
    for match in EXAMPLE_RE.finditer(body.partition("\n## Обработка ответа\n")[0]):
        path, raw = match.groups()
        payload = json.loads(raw)
        if path not in PROTOCOLS or not isinstance(payload, dict) or payload.get("model") != slug:
            raise ValueError(f"unexpected model example: {slug}")
        safe_example(payload)
        examples.append({"path": path, "body": payload})
    if not examples or examples[0]["path"] != primary[1]:
        raise ValueError(f"missing primary example: {slug}")
    return {"endpoint": primary[1], "limits_ru": limits, "examples": examples}


def build_document(models, pricing, cards, *, retrieved: str) -> dict:
    if not isinstance(models, dict) or models.get("object") != "list" or not isinstance(models.get("data"), list):
        raise ValueError("unexpected model list")
    ids = [row.get("id") for row in models["data"] if isinstance(row, dict)]
    if not ids or len(ids) != len(models["data"]) or len(set(ids)) != len(ids) or any(not isinstance(slug, str) or not MODEL_ID.fullmatch(slug) for slug in ids):
        raise ValueError("invalid or empty model list")
    grouped = {slug: [] for slug in ids}
    names = {}
    identities = set()
    if not isinstance(pricing, list) or not pricing:
        raise ValueError("unexpected public pricing data")
    for row in pricing:
        slug = row["model_slug"]
        if slug not in grouped:
            raise ValueError("public model and pricing catalogs disagree")
        name = public_string(row["model_name"], maximum=160)
        modality = MODALITIES[row["modality"]]
        if slug in names and names[slug] != (name, modality):
            raise ValueError("inconsistent model identity")
        names[slug] = name, modality
        mode = public_string(row["mode"], maximum=80)
        resolution = public_string(row["resolution"], maximum=80)
        unit = row["billing_unit"]
        value = row["price_rub"]
        if unit not in UNITS or not isinstance(value, str) or not PRICE.fullmatch(value) or not Decimal(value).is_finite():
            raise ValueError("invalid public tariff")
        identity = slug, mode, resolution, unit
        if identity in identities:
            raise ValueError("duplicate public tariff")
        identities.add(identity)
        grouped[slug].append({"mode": mode, "resolution": resolution, "billing_unit": unit, "price_rub": value})
    if set(names) != set(ids) or set(cards) != set(ids):
        raise ValueError("incomplete public catalog; do not overwrite snapshot")
    result = []
    for slug in sorted(ids):
        name, modality = names[slug]
        contract = parse_agent_card(slug, cards[slug])
        result.append({"id": slug, "name": name, "category": modality,
                       "documentation_url": ORIGIN + "/docs?" + urlencode({"model": slug, "lang": "en"}),
                       "agent_contract_url": ORIGIN + "/docs?" + urlencode({"model": slug, "format": "agent"}),
                       **contract, "rates": sorted(grouped[slug], key=lambda rate: (rate["mode"], rate["resolution"], rate["billing_unit"]))})
    return {"schema_version": 1, "retrieved_at": retrieved, "currency": "RUB", "pricing_scope": "public rates; account rates may differ", "sources": [ORIGIN + MODELS_PATH, ORIGIN + PRICES_PATH], "models": result}


def collect() -> dict:
    models = read_json(MODELS_PATH)
    pricing = read_json(PRICES_PATH)
    ids = [row["id"] for row in models["data"]]
    if len(ids) > 500 or any(not isinstance(slug, str) or not MODEL_ID.fullmatch(slug) for slug in ids):
        raise ValueError("unexpected catalog size or model ID")
    def fetch_card(slug):
        return slug, fetch("/docs?" + urlencode({"model": slug, "format": "agent"}))
    with ThreadPoolExecutor(max_workers=4) as executor:
        cards = dict(executor.map(fetch_card, ids))
    if models != read_json(MODELS_PATH) or pricing != read_json(PRICES_PATH):
        raise ValueError("public sources changed during read; rerun")
    return build_document(models, pricing, cards, retrieved=datetime.now(timezone.utc).isoformat(timespec="seconds"))


def comparable(doc):
    return {key: value for key, value in doc.items() if key != "retrieved_at"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare live catalog with snapshot, without writing")
    args = parser.parse_args()
    target = ROOT / "data/models.json"
    from build_prices import artifacts, check_or_write

    doc = collect()
    if args.check:
        if comparable(doc) != comparable(json.loads(target.read_text())):
            raise SystemExit("public catalog changed; rebuild and review the diff")
        check_or_write(ROOT, check=True)
    else:
        # Validate all derived price content before replacing the catalog.
        artifacts(ROOT, catalog=doc)
        tmp = target.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        tmp.replace(target)
        check_or_write(ROOT, check=False, catalog=doc)
    print(f"{len(doc['models'])} public models; {sum(len(m['rates']) for m in doc['models'])} public tariff rows")


if __name__ == "__main__":
    main()
