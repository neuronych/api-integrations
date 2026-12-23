# Neironych TypeScript SDK (source preview)

[Official website](https://xn--e1aikcel5c5a.online/) · [Pricing (RUB & USD)](https://github.com/neuronych/api-integrations/blob/main/PRICES.md) · [Live pricing](https://api.xn--e1aikcel5c5a.online/prices?lang=en)

Node.js 22+ (ES modules); provisional package name, not published. From this
directory: `npm ci --ignore-scripts`, `npm test`, and `npm pack` to build a
local tarball. The automated tests mock Fetch and create no live requests.

Keep the API key on the server. With a local install of the built tarball,
this read-only example shows the model IDs:

```ts
import { Client } from "neironych-sdk";

const api = new Client({
  baseUrl: process.env.NEIRONYCH_API_ORIGIN!,
  apiKey: process.env.NEIRONYCH_API_KEY!,
});
const models = await api.listModels();
console.log(models.data.map(({ id }) => id));
```

| Method | Path | Semantics |
| --- | --- | --- |
| `listModels(options?)` | GET /v1/models | Public catalog; no generation |
| `createVideo(payload, key, options?)` | POST /v1/videos/generations | Potentially billable; one submit with a caller-provided stable key |
| `getVideo(requestId, options?)` | GET /v1/videos/{requestId} | One status check; stop polling on done, failed or expired |
| `downloadVideo(requestId, options?)` | GET /v1/videos/{requestId}/content | Same-origin authenticated content, buffered into an ArrayBuffer |

Set a bare HTTPS API origin without `/v1`. Every method accepts an optional
`{ signal }` (AbortSignal); the default per-call budget with Node Fetch is
30 seconds. No automatic retries or redirects. Before a billable submit,
persist the exact payload and key. If the submit is interrupted or the
response is ambiguous, never replace that key or silently switch model.
`SubmissionUnknown` carries the original idempotency key and does not retry.
`APIError` exposes safe-format error metadata without the raw response body
or a private result URL. Use bounded polling in your caller, and for large
results use the authenticated content endpoint with a streaming consumer.

CommonJS, browser use and published npm artifacts are not included in this preview.

### Text and image JSON endpoints

`chatCompletions`, `createResponse`, `createMessage`, `generateContent`, `createImage`, and `editImage` use the
same explicit persisted idempotency key as video submission. These are
non-streaming JSON methods; image edits use HTTPS references, not multipart.
Pick an enabled model supporting the endpoint. These operations can incur charges.

`waitVideo(requestId, { deadlineMs, intervalMs, signal })` retries only read-only
status checks with bounded backoff and jitter, and respects 429 Retry-After
within the deadline. The terminal response reports done, failed, or expired.
After a timeout or cancel, resume with the existing request ID, not a new POST.

`streamChatCompletions`, `streamResponse` and `streamMessage` yield SSE JSON events as async
iterators. Cancel with AbortSignal or break out of the loop. Ambiguous failures
retain the original persisted key and do not send another paid POST.
`listPublicPricing` reads public RUB rates; `getBalance` and `listMyPricing` return account money as the API's decimal strings.


`editImageFiles` accepts form strings plus ordered blobs with file names, and
sends repeated multipart `image[]` parts using one key. `createMediaUpload`
only requests a signed ticket with JSON metadata. PUT to the ticket URL
using a separate HTTP client with no API key and redirects disabled. Avoid
logging the signed URLs.

The [machine-readable catalog](../../data/models.json) includes current model IDs, limits, documented request payloads and tariffs; use the [OpenAPI 3.1 contract](../../openapi/neironych-api.json). Gemini content is JSON only; Messages has a distinct request and response shape.
