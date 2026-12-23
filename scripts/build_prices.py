#!/usr/bin/env python3
"""Generate bilingual public retail price lists and CSV from the catalog + dated public FX."""
from __future__ import annotations

import argparse
import csv
from datetime import date
from decimal import Decimal, ROUND_HALF_UP, localcontext
import io
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://xn--e1aikcel5c5a.online/"
ONLINE = "https://api.xn--e1aikcel5c5a.online/prices"
CATEGORIES = ("text", "image", "video")
CATEGORY_LABELS = {
    "text": ("Text models", "Текстовые модели"),
    "image": ("Image models", "Модели изображений"),
    "video": ("Video models", "Видеомодели"),
}
MODES = {
    "default": ("Standard", "Обычный"),
    "input_tokens": ("Input", "Входные"),
    "output_tokens": ("Output", "Выходные"),
    "cached_input_tokens": ("Cache read", "Чтение кеша"),
    "cache_write_tokens": ("Cache write", "Запись в кеш"),
    "cache_write_1h_tokens": ("Cache write (1h)", "Запись в кеш (1 ч)"),
    "reference_image": ("Reference", "Референс"),
    "video_input": ("Video input", "Видеовход"),
    "edit": ("Edit", "Редактирование"),
}
UNITS = {
    "million_tokens": ("Per 1M tokens", "За 1 млн токенов"),
    "generation": ("Per image", "За изображение"),
    "image_reference": ("Per reference image", "За референс"),
    "second": ("Per second", "За секунду"),
}
SAFE_VALUE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*\Z")
DECIMAL = re.compile(r"(?:0|[1-9][0-9]*)(?:\.[0-9]+)?\Z")
COLUMNS = ("model_id", "category", "mode", "resolution", "billing_unit", "price_rub",
           "price_usd_estimate", "rub_per_usd", "fx_date")


def validate_fx(fx: dict) -> Decimal:
    if set(fx) != {"currency", "quote_currency", "rub_per_usd", "date", "source"}:
        raise ValueError("unexpected FX metadata")
    raw = fx["rub_per_usd"]
    if fx["currency"] != "USD" or fx["quote_currency"] != "RUB" or not isinstance(raw, str) or not DECIMAL.fullmatch(raw):
        raise ValueError("FX must be a positive RUB/USD decimal string")
    rate = Decimal(raw)
    if rate <= 0:
        raise ValueError("FX must be positive")
    day = date.fromisoformat(fx["date"])
    if day.isoformat() != fx["date"]:
        raise ValueError("FX date must be ISO YYYY-MM-DD")
    expected = "https://www.cbr.ru/eng/currency_base/daily/?UniDbQuery.Posted=True&UniDbQuery.To=" + day.strftime("%d.%m.%Y")
    if fx["source"] != expected:
        raise ValueError("FX source must be the official CBR daily page for the recorded date")
    return rate


def usd_equivalent(rub: str, rate: Decimal) -> str:
    if not isinstance(rub, str) or not DECIMAL.fullmatch(rub):
        raise ValueError("invalid public RUB tariff")
    with localcontext() as ctx:
        ctx.prec = max(40, len(rub) + len(rate.as_tuple().digits) + 10)
        value = Decimal(rub) / rate
        # Six decimal places normally; preserve positive estimates for tiny rates.
        scale = max(6, -value.adjusted() + 2) if value else 6
        rounded = value.quantize(Decimal(1).scaleb(-scale), rounding=ROUND_HALF_UP)
        return format(rounded, "f")


def collect_rows(catalog: dict, fx: dict) -> list[dict]:
    rate = validate_fx(fx)
    if catalog["currency"] != "RUB" or not catalog["models"]:
        raise ValueError("expected nonempty RUB catalog")
    rows = []
    seen = set()
    for model in catalog["models"]:
        if model["category"] not in CATEGORIES or not model["rates"]:
            raise ValueError("unexpected public model category or empty rates")
        for tariff in model["rates"]:
            model_id, mode, resolution, unit = model["id"], tariff["mode"], tariff["resolution"], tariff["billing_unit"]
            if not all(SAFE_VALUE.fullmatch(value) for value in (model_id, mode, resolution, unit)):
                raise ValueError("unsafe public pricing field")
            if unit not in UNITS:
                raise ValueError("unknown billing unit")
            key = model_id, mode, resolution, unit
            if key in seen:
                raise ValueError("duplicate public tariff")
            seen.add(key)
            rows.append(dict(zip(COLUMNS, (
                model_id, model["category"], mode, resolution, unit, tariff["price_rub"],
                usd_equivalent(tariff["price_rub"], rate), fx["rub_per_usd"], fx["date"],
            ))))
    return sorted(rows, key=lambda row: (
        CATEGORIES.index(row["category"]), row["model_id"], row["mode"], row["resolution"], row["billing_unit"],
    ))


def markdown(catalog: dict, fx: dict, rows: list[dict], *, ru: bool) -> str:
    lang = int(ru)
    # Source timestamps from the catalog; do not generate from machine clock.
    timestamp = catalog["retrieved_at"]
    if not re.fullmatch(r"[0-9T:+.Z-]+", timestamp):
        raise ValueError("invalid catalog timestamp")
    n_models = len({row["model_id"] for row in rows})
    if ru:
        lines = [
            "# Нейроныч — прайс API (₽ и $)",
            "",
            f"[Официальный сайт]({SITE}) · [Актуальные цены онлайн]({ONLINE}) · [English](PRICES.md) · [CSV](data/prices.csv) · [Каталог моделей](data/models.json)",
            "",
            f"Публичный снимок: **{n_models} моделей / {len(rows)} тарифов**, получен `{timestamp}`.",
            "",
            "Цены в рублях — опубликованные розничные тарифы API. Списание производится в RUB; фактический тариф конкретного аккаунта может отличаться. Перед платным запросом проверьте актуальные цены.",
            "",
            f"**USD — справочный эквивалент**, а не валюта списания: цена RUB / {fx['rub_per_usd']}. Курс ЦБ РФ на {fx['date']} — [1 USD = {fx['rub_per_usd']} RUB]({fx['source']}). Округление до 6 знаков после точки (больше для очень малых сумм).",
            "",
            "Тарифы ниже сгруппированы по типу модели; режим и единица списания указаны для каждой строки.",
        ]
        header = "| ID модели | Режим | Качество | Единица расчёта | RUB (₽) | USD ≈ ($) |"
    else:
        lines = [
            "# Neuronych API pricing (RUB & USD)",
            "",
            f"[Official website]({SITE}) · [Live pricing]({ONLINE}?lang=en) · [Русская версия](PRICES.ru.md) · [CSV](data/prices.csv) · [Model catalog](data/models.json)",
            "",
            f"Public snapshot: **{n_models} models / {len(rows)} tariff rows**, retrieved `{timestamp}`.",
            "",
            "RUB prices are the published retail API rates. Billing is in RUB; effective account-specific rates may differ. Check the live price before making a paid request.",
            "",
            f"**USD is an indicative equivalent**, not the billing currency: RUB price / {fx['rub_per_usd']}. Bank of Russia, {fx['date']}: [1 USD = {fx['rub_per_usd']} RUB]({fx['source']}). Rounded to 6 decimal places (more for very small amounts).",
            "",
            "Rates are grouped by model type; the mode and billing unit are stated for every row.",
        ]
        header = "| Model ID | Mode | Quality | Billing unit | RUB (₽) | USD ≈ ($) |"
    for category in CATEGORIES:
        lines.extend(["", "## " + CATEGORY_LABELS[category][lang], "", header, "| --- | --- | --- | --- | ---: | ---: |"])
        for row in rows:
            if row["category"] != category:
                continue
            mode = MODES.get(row["mode"], (row["mode"], row["mode"]))[lang]
            unit = UNITS[row["billing_unit"]][lang]
            quality = "—" if row["resolution"] == "default" else row["resolution"]
            lines.append(f"| `{row['model_id']}` | {mode} | {quality} | {unit} | {row['price_rub']} | {row['price_usd_estimate']} |")
    return "\n".join(lines) + "\n"


def artifacts(root: Path = ROOT, *, catalog: dict | None = None) -> dict[Path, bytes]:
    if catalog is None:
        catalog = json.loads((root / "data/models.json").read_text(encoding="utf-8"))
    fx = json.loads((root / "data/pricing-fx.json").read_text(encoding="utf-8"))
    rows = collect_rows(catalog, fx)
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return {
        root / "PRICES.md": markdown(catalog, fx, rows, ru=False).encode("utf-8"),
        root / "PRICES.ru.md": markdown(catalog, fx, rows, ru=True).encode("utf-8"),
        root / "data/prices.csv": stream.getvalue().encode("utf-8"),
    }


def check_or_write(root: Path = ROOT, *, check: bool, catalog: dict | None = None) -> None:
    rendered = artifacts(root, catalog=catalog)
    if check:
        stale = [str(path.relative_to(root)) for path, content in rendered.items()
                 if not path.is_file() or path.read_bytes() != content]
        if stale:
            raise ValueError("stale public pricing artifacts: " + ", ".join(stale) + "; run python scripts/build_prices.py")
    else:
        for path, content in rendered.items():
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_bytes(content)
            tmp.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify deterministic output without writing")
    args = parser.parse_args()
    check_or_write(check=args.check)
    print("Public RUB/USD price lists and CSV " + ("match the catalog" if args.check else "updated"))


if __name__ == "__main__":
    main()
