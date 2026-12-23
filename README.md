# Neuronych Text, Image & Video API Catalog + SDK

[Official website](https://xn--e1aikcel5c5a.online/) · [Pricing (RUB & USD)](PRICES.md) · [Русская версия](README.ru.md) · [API reference](https://api.xn--e1aikcel5c5a.online/docs?lang=en) · [Live pricing](https://api.xn--e1aikcel5c5a.online/prices?lang=en) · [Account and API keys](https://api.xn--e1aikcel5c5a.online/cabinet)

Neuronych provides text, image and video generation through one HTTPS API origin, with model discovery, public RUB tariffs, account-specific rates, uploads and asynchronous video recovery. This repository is a developer-facing integration kit; it contains no service implementation or private routes.

## Pricing

**[Full price list in ₽ and $ →](PRICES.md)** · [Download CSV](data/prices.csv) · [Live RUB rates](https://api.xn--e1aikcel5c5a.online/prices?lang=en)

Every public model and tariff is listed, including token, reference, image and video-second billing units. USD is an indicative conversion using the dated [Bank of Russia exchange rate](data/pricing-fx.json), not a billing currency. RUB is authoritative; account-specific rates may differ.

## Machine-readable API catalog

| File | What it provides |
| --- | --- |
| [APIs.json](apis.json) | Discovery index for API tooling and agents |
| [OpenAPI 3.1](openapi/neironych-api.json) | 16 documented HTTP operations; import into Postman or Insomnia, or generate a client |
| [Model dataset](data/models.json) | Current public model IDs, modality, limits, validated public request examples and RUB tariffs, with retrieval timestamp |
| [Price list CSV](data/prices.csv) | Public retail rate per billing unit in RUB and indicative USD, plus FX date and rate |

Choose a model from the live public catalog before making a request. The snapshot retains actual published rates as decimal strings; the effective rates of an existing or negotiated account may differ. The OpenAPI schema deliberately allows model-specific settings and does not freeze model IDs into a restrictive enum. The model's live documentation and price list are authoritative for its valid parameters and availability.

```bash
# Free reads: no API key or generation needed.
curl --fail https://api.xn--e1aikcel5c5a.online/v1/models
curl --fail https://api.xn--e1aikcel5c5a.online/api/v1/catalog/pricing

# Inspect public video rates; no network or credentials.
jq -r '.models[] | select(.category=="video") | .id as $id | .rates[] | [$id,.mode,.resolution,.price_rub,.billing_unit] | @tsv' data/models.json
```

### SDK and integration examples

- [Quickstart](examples/api-quickstart): Python or curl public catalog lookup and offline examples for text, images, edits and video.
- [Python SDK](sdk/python): Python 3.12+ sync/async client, source preview.
- [TypeScript SDK](sdk/typescript): Node.js 22+ client, source preview.
- [n8n templates](sdk/n8n): inactive manual workflows with placeholder URLs and no preconfigured credentials, including public model/pricing reads.

Both SDKs expose Chat Completions, Responses, Messages, Gemini JSON, image generation/edits, video submission/status/download, signed upload tickets, public pricing, personal pricing and balance. Chat Completions, Responses and Messages support incremental SSE. See the [API reference](https://api.xn--e1aikcel5c5a.online/docs?lang=en) for model-specific options and authenticated recovery paths.

### Refresh and validate the catalog

```bash
# Only credential-free GET requests to the official public API.
python scripts/build_models.py
python scripts/build_models.py --check   # live comparison, does not modify files
python scripts/build_prices.py --check   # offline price-list parity

# Offline consistency and OpenAPI validation.
python -m pip install -r scripts/requirements-catalog.txt
python scripts/validate.py
python -m openapi_spec_validator openapi/neironych-api.json
python -m unittest discover -s tests -v
```

`build_models.py` joins public model discovery, public pricing and documented per-model request examples. It refuses to overwrite a snapshot if any source disagrees, a response is incomplete, a model card cannot be parsed, or a request example contains an unsafe URL. `--check` ignores only the retrieval timestamp; any real change requires regeneration and review. No paid calls are used by the refresh or tests. The model builder also regenerates both price pages and CSV. To refresh USD equivalents, verify the official daily Bank of Russia rate and update the dated public record in `data/pricing-fx.json`, then run `python scripts/build_prices.py` (offline). When adding or changing public models, rebuild the data, review the diff, validate the API contract and run both SDK test suites before releasing.

Generation can incur charges. Keep keys on the server, save the original payload and idempotency key before submitting, and recover an unknown result with the original operation rather than a new key. Never send the API key to a signed storage URL. Local tests use synthetic fixtures and send no paid requests. Source previews do not mean packages have been published to registries.

Licensed under [MIT](LICENSE). Third-party dependencies retain their own licenses.
