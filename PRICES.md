# Neuronych API pricing (RUB & USD)

[Official website](https://xn--e1aikcel5c5a.online/) · [Live pricing](https://api.xn--e1aikcel5c5a.online/prices?lang=en) · [Русская версия](PRICES.ru.md) · [CSV](data/prices.csv) · [Model catalog](data/models.json)

Public snapshot: **61 models / 224 tariff rows**, retrieved `2026-12-23T09:07:20+00:00`.

RUB prices are the published retail API rates. Billing is in RUB; effective account-specific rates may differ. Check the live price before making a paid request.

**USD is an indicative equivalent**, not the billing currency: RUB price / 82.7624. Bank of Russia, 2026-12-23: [1 USD = 82.7624 RUB](https://www.cbr.ru/eng/currency_base/daily/?UniDbQuery.Posted=True&UniDbQuery.To=23.12.2026). Rounded to 6 decimal places (more for very small amounts).

Rates are grouped by model type; the mode and billing unit are stated for every row.

## Text models

| Model ID | Mode | Quality | Billing unit | RUB (₽) | USD ≈ ($) |
| --- | --- | --- | --- | ---: | ---: |
| `claude-fable-5` | Cache write (1h) | — | Per 1M tokens | 845.00 | 10.209950 |
| `claude-fable-5` | Cache write | — | Per 1M tokens | 499.08 | 6.030275 |
| `claude-fable-5` | Cache read | — | Per 1M tokens | 39.93 | 0.482465 |
| `claude-fable-5` | Input | — | Per 1M tokens | 399.27 | 4.824292 |
| `claude-fable-5` | Output | — | Per 1M tokens | 1996.32 | 24.121098 |
| `claude-fable-5-1` | Cache write (1h) | — | Per 1M tokens | 845.00 | 10.209950 |
| `claude-fable-5-1` | Cache write | — | Per 1M tokens | 499.08 | 6.030275 |
| `claude-fable-5-1` | Cache read | — | Per 1M tokens | 9.99 | 0.120707 |
| `claude-fable-5-1` | Input | — | Per 1M tokens | 399.27 | 4.824292 |
| `claude-fable-5-1` | Output | — | Per 1M tokens | 1996.32 | 24.121098 |
| `claude-fable-5-2` | Cache write (1h) | — | Per 1M tokens | 676.00 | 8.167960 |
| `claude-fable-5-2` | Cache write | — | Per 1M tokens | 399.27 | 4.824292 |
| `claude-fable-5-2` | Cache read | — | Per 1M tokens | 7.99 | 0.096541 |
| `claude-fable-5-2` | Input | — | Per 1M tokens | 319.41 | 3.859361 |
| `claude-fable-5-2` | Output | — | Per 1M tokens | 1597.05 | 19.296806 |
| `claude-haiku-5-5` | Cache write (1h) | — | Per 1M tokens | 8.45 | 0.102100 |
| `claude-haiku-5-5` | Cache write | — | Per 1M tokens | 5.00 | 0.060414 |
| `claude-haiku-5-5` | Cache read | — | Per 1M tokens | 0.40 | 0.004833 |
| `claude-haiku-5-5` | Input | — | Per 1M tokens | 4.00 | 0.048331 |
| `claude-haiku-5-5` | Output | — | Per 1M tokens | 19.97 | 0.241293 |
| `claude-opus-4-8` | Cache write (1h) | — | Per 1M tokens | 422.50 | 5.104975 |
| `claude-opus-4-8` | Cache write | — | Per 1M tokens | 249.54 | 3.015137 |
| `claude-opus-4-8` | Cache read | — | Per 1M tokens | 19.97 | 0.241293 |
| `claude-opus-4-8` | Input | — | Per 1M tokens | 199.64 | 2.412207 |
| `claude-opus-4-8` | Output | — | Per 1M tokens | 998.16 | 12.060549 |
| `claude-opus-5` | Cache write (1h) | — | Per 1M tokens | 422.50 | 5.104975 |
| `claude-opus-5` | Cache write | — | Per 1M tokens | 249.54 | 3.015137 |
| `claude-opus-5` | Cache read | — | Per 1M tokens | 19.97 | 0.241293 |
| `claude-opus-5` | Input | — | Per 1M tokens | 199.64 | 2.412207 |
| `claude-opus-5` | Output | — | Per 1M tokens | 998.16 | 12.060549 |
| `claude-opus-5-5` | Cache write (1h) | — | Per 1M tokens | 307.58 | 3.716422 |
| `claude-opus-5-5` | Cache write | — | Per 1M tokens | 192.24 | 2.322794 |
| `claude-opus-5-5` | Cache read | — | Per 1M tokens | 7.69 | 0.092917 |
| `claude-opus-5-5` | Input | — | Per 1M tokens | 153.79 | 1.858211 |
| `claude-opus-5-5` | Output | — | Per 1M tokens | 768.95 | 9.291055 |
| `claude-sonnet-5` | Cache write (1h) | — | Per 1M tokens | 169.00 | 2.041990 |
| `claude-sonnet-5` | Cache write | — | Per 1M tokens | 99.82 | 1.206103 |
| `claude-sonnet-5` | Cache read | — | Per 1M tokens | 7.99 | 0.096541 |
| `claude-sonnet-5` | Input | — | Per 1M tokens | 79.86 | 0.964931 |
| `claude-sonnet-5` | Output | — | Per 1M tokens | 399.27 | 4.824292 |
| `claude-sonnet-5-5` | Cache write (1h) | — | Per 1M tokens | 153.79 | 1.858211 |
| `claude-sonnet-5-5` | Cache write | — | Per 1M tokens | 96.12 | 1.161397 |
| `claude-sonnet-5-5` | Cache read | — | Per 1M tokens | 3.84 | 0.046398 |
| `claude-sonnet-5-5` | Input | — | Per 1M tokens | 76.90 | 0.929166 |
| `claude-sonnet-5-5` | Output | — | Per 1M tokens | 384.48 | 4.645588 |
| `deepseek-v4-pro` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `deepseek-v4-pro` | Cache read | — | Per 1M tokens | 1.51 | 0.018245 |
| `deepseek-v4-pro` | Input | — | Per 1M tokens | 45.18 | 0.545900 |
| `deepseek-v4-pro` | Output | — | Per 1M tokens | 135.53 | 1.637579 |
| `deepseek-v4.1-flash` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `deepseek-v4.1-flash` | Cache read | — | Per 1M tokens | 0.21 | 0.002537 |
| `deepseek-v4.1-flash` | Input | — | Per 1M tokens | 10.27 | 0.124090 |
| `deepseek-v4.1-flash` | Output | — | Per 1M tokens | 41.07 | 0.496240 |
| `gemini-4-argon` | Cache read | — | Per 1M tokens | 6.59 | 0.079626 |
| `gemini-4-argon` | Input | — | Per 1M tokens | 131.82 | 1.592752 |
| `gemini-4-argon` | Output | — | Per 1M tokens | 659.10 | 7.963761 |
| `gemini-4-carbon` | Cache read | — | Per 1M tokens | 6.59 | 0.079626 |
| `gemini-4-carbon` | Input | — | Per 1M tokens | 131.82 | 1.592752 |
| `gemini-4-carbon` | Output | — | Per 1M tokens | 659.10 | 7.963761 |
| `gemini-4-hydrogen` | Cache read | — | Per 1M tokens | 2.47 | 0.029844 |
| `gemini-4-hydrogen` | Input | — | Per 1M tokens | 49.43 | 0.597252 |
| `gemini-4-hydrogen` | Output | — | Per 1M tokens | 247.16 | 2.986380 |
| `gemini-4-neon` | Cache read | — | Per 1M tokens | 4.94 | 0.059689 |
| `gemini-4-neon` | Input | — | Per 1M tokens | 98.87 | 1.194625 |
| `gemini-4-neon` | Output | — | Per 1M tokens | 494.33 | 5.972881 |
| `glm-5.1` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `glm-5.1` | Cache read | — | Per 1M tokens | 17.80 | 0.215074 |
| `glm-5.1` | Input | — | Per 1M tokens | 95.83 | 1.157893 |
| `glm-5.1` | Output | — | Per 1M tokens | 301.16 | 3.638850 |
| `glm-5.2` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `glm-5.2` | Cache read | — | Per 1M tokens | 17.80 | 0.215074 |
| `glm-5.2` | Input | — | Per 1M tokens | 95.83 | 1.157893 |
| `glm-5.2` | Output | — | Per 1M tokens | 301.16 | 3.638850 |
| `glm-5.3` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `glm-5.3` | Cache read | — | Per 1M tokens | 17.80 | 0.215074 |
| `glm-5.3` | Input | — | Per 1M tokens | 95.83 | 1.157893 |
| `glm-5.3` | Output | — | Per 1M tokens | 301.16 | 3.638850 |
| `glm-5.3-flash` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `glm-5.3-flash` | Cache read | — | Per 1M tokens | 3.08 | 0.037215 |
| `glm-5.3-flash` | Input | — | Per 1M tokens | 15.39 | 0.185954 |
| `glm-5.3-flash` | Output | — | Per 1M tokens | 51.28 | 0.619605 |
| `glm-5.3-flashx` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `glm-5.3-flashx` | Cache read | — | Per 1M tokens | 5.14 | 0.062105 |
| `glm-5.3-flashx` | Input | — | Per 1M tokens | 25.33 | 0.306057 |
| `glm-5.3-flashx` | Output | — | Per 1M tokens | 85.56 | 1.033803 |
| `gpt-5.6-sol` | Cache write | — | Per 1M tokens | 131.19 | 1.585140 |
| `gpt-5.6-sol` | Cache read | — | Per 1M tokens | 10.50 | 0.126869 |
| `gpt-5.6-sol` | Input | — | Per 1M tokens | 104.95 | 1.268088 |
| `gpt-5.6-sol` | Output | — | Per 1M tokens | 524.75 | 6.340440 |
| `gpt-5.6-terra` | Cache write | — | Per 1M tokens | 65.60 | 0.792630 |
| `gpt-5.6-terra` | Cache read | — | Per 1M tokens | 5.25 | 0.063435 |
| `gpt-5.6-terra` | Input | — | Per 1M tokens | 52.48 | 0.634104 |
| `gpt-5.6-terra` | Output | — | Per 1M tokens | 314.85 | 3.804264 |
| `gpt-6-astra` | Cache write | — | Per 1M tokens | 327.97 | 3.962790 |
| `gpt-6-astra` | Cache read | — | Per 1M tokens | 26.24 | 0.317052 |
| `gpt-6-astra` | Input | — | Per 1M tokens | 262.38 | 3.170280 |
| `gpt-6-astra` | Output | — | Per 1M tokens | 1311.87 | 15.851039 |
| `gpt-6.2-astra` | Cache write | — | Per 1M tokens | 274.63 | 3.318294 |
| `gpt-6.2-astra` | Cache read | — | Per 1M tokens | 10.99 | 0.132790 |
| `gpt-6.2-astra` | Input | — | Per 1M tokens | 219.70 | 2.654587 |
| `gpt-6.2-astra` | Output | — | Per 1M tokens | 1098.50 | 13.272936 |
| `gpt-6.2-sol` | Cache write | — | Per 1M tokens | 68.66 | 0.829604 |
| `gpt-6.2-sol` | Cache read | — | Per 1M tokens | 2.75 | 0.033228 |
| `gpt-6.2-sol` | Input | — | Per 1M tokens | 54.93 | 0.663707 |
| `gpt-6.2-sol` | Output | — | Per 1M tokens | 274.63 | 3.318294 |
| `grok-4.5` | Cache write | — | Per 1M tokens | 205.12 | 2.478420 |
| `grok-4.5` | Cache read | — | Per 1M tokens | 30.77 | 0.371787 |
| `grok-4.5` | Input | — | Per 1M tokens | 205.12 | 2.478420 |
| `grok-4.5` | Output | — | Per 1M tokens | 615.36 | 7.435260 |
| `grok-4.7` | Cache read | — | Per 1M tokens | 16.48 | 0.199124 |
| `grok-4.7` | Input | — | Per 1M tokens | 65.91 | 0.796376 |
| `grok-4.7` | Output | — | Per 1M tokens | 197.73 | 2.389128 |
| `kimi-k2.6` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `kimi-k2.6` | Cache read | — | Per 1M tokens | 10.96 | 0.132427 |
| `kimi-k2.6` | Input | — | Per 1M tokens | 65.03 | 0.785743 |
| `kimi-k2.6` | Output | — | Per 1M tokens | 273.78 | 3.308024 |
| `kimi-k2.7-code` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `kimi-k2.7-code` | Cache read | — | Per 1M tokens | 13.01 | 0.157197 |
| `kimi-k2.7-code` | Input | — | Per 1M tokens | 65.03 | 0.785743 |
| `kimi-k2.7-code` | Output | — | Per 1M tokens | 273.78 | 3.308024 |
| `kimi-k3` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `kimi-k3` | Cache read | — | Per 1M tokens | 20.54 | 0.248180 |
| `kimi-k3` | Input | — | Per 1M tokens | 205.34 | 2.481078 |
| `kimi-k3` | Output | — | Per 1M tokens | 1026.68 | 12.405150 |
| `kimi-k3.1-pro` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `kimi-k3.1-pro` | Cache read | — | Per 1M tokens | 13.69 | 0.165413 |
| `kimi-k3.1-pro` | Input | — | Per 1M tokens | 136.89 | 1.654012 |
| `kimi-k3.1-pro` | Output | — | Per 1M tokens | 684.45 | 8.270060 |
| `kimi-k3.1-pro-highspeed` | Cache write | — | Per 1M tokens | 0.00 | 0.000000 |
| `kimi-k3.1-pro-highspeed` | Cache read | — | Per 1M tokens | 13.69 | 0.165413 |
| `kimi-k3.1-pro-highspeed` | Input | — | Per 1M tokens | 273.78 | 3.308024 |
| `kimi-k3.1-pro-highspeed` | Output | — | Per 1M tokens | 1368.90 | 16.540120 |
| `qwen3.8-max` | Cache write | — | Per 1M tokens | 157.91 | 1.907992 |
| `qwen3.8-max` | Cache read | — | Per 1M tokens | 15.80 | 0.190908 |
| `qwen3.8-max` | Input | — | Per 1M tokens | 126.33 | 1.526418 |
| `qwen3.8-max` | Output | — | Per 1M tokens | 378.99 | 4.579253 |
| `qwen4-max` | Cache write | — | Per 1M tokens | 135.81 | 1.640963 |
| `qwen4-max` | Cache read | — | Per 1M tokens | 5.44 | 0.065730 |
| `qwen4-max` | Input | — | Per 1M tokens | 108.65 | 1.312794 |
| `qwen4-max` | Output | — | Per 1M tokens | 325.93 | 3.938141 |

## Image models

| Model ID | Mode | Quality | Billing unit | RUB (₽) | USD ≈ ($) |
| --- | --- | --- | --- | ---: | ---: |
| `gpt-image-2` | Standard | 1K | Per image | 1.93 | 0.023320 |
| `gpt-image-2` | Standard | 2K | Per image | 1.93 | 0.023320 |
| `gpt-image-2` | Standard | 4K | Per image | 2.57 | 0.031053 |
| `gpt-image-2.5-flare` | Standard | 1K | Per image | 1.65 | 0.019937 |
| `gpt-image-2.5-flare` | Standard | 2K | Per image | 1.65 | 0.019937 |
| `gpt-image-2.5-flare` | Standard | 4K | Per image | 2.20 | 0.026582 |
| `gpt-image-2.5-sunburst` | Standard | 1K | Per image | 1.93 | 0.023320 |
| `gpt-image-2.5-sunburst` | Standard | 2K | Per image | 1.93 | 0.023320 |
| `gpt-image-2.5-sunburst` | Standard | 4K | Per image | 2.57 | 0.031053 |
| `gpt-image-2.6-flare` | Standard | 1K | Per image | 1.65 | 0.019937 |
| `gpt-image-2.6-flare` | Standard | 2K | Per image | 1.65 | 0.019937 |
| `gpt-image-2.6-flare` | Standard | 4K | Per image | 1.65 | 0.019937 |
| `gpt-image-2.6-sunburst` | Standard | 1K | Per image | 1.65 | 0.019937 |
| `gpt-image-2.6-sunburst` | Standard | 2K | Per image | 1.65 | 0.019937 |
| `gpt-image-2.6-sunburst` | Standard | 4K | Per image | 1.65 | 0.019937 |
| `muse-image-2` | Standard | 1K | Per image | 1.50 | 0.018124 |
| `muse-image-2` | Standard | 2K | Per image | 1.50 | 0.018124 |
| `nano-banana-2` | Standard | 1K | Per image | 2.50 | 0.030207 |
| `nano-banana-2` | Standard | 2K | Per image | 2.50 | 0.030207 |
| `nano-banana-2` | Standard | 4K | Per image | 2.50 | 0.030207 |
| `nano-banana-2-lite` | Standard | 1K | Per image | 1.30 | 0.015708 |
| `nano-banana-2.1` | Standard | 1K | Per image | 2.00 | 0.024166 |
| `nano-banana-2.1` | Standard | 2K | Per image | 2.00 | 0.024166 |
| `nano-banana-2.1` | Standard | 4K | Per image | 2.50 | 0.030207 |
| `nano-banana-3` | Standard | 1K | Per image | 2.42 | 0.029240 |
| `nano-banana-3` | Standard | 2K | Per image | 2.42 | 0.029240 |
| `nano-banana-3` | Standard | 4K | Per image | 3.02 | 0.036490 |
| `nano-banana-3` | Standard | 8K | Per image | 4.00 | 0.048331 |
| `nano-banana-pro` | Standard | 1K | Per image | 3.65 | 0.044102 |
| `nano-banana-pro` | Standard | 2K | Per image | 3.65 | 0.044102 |
| `nano-banana-pro` | Standard | 4K | Per image | 3.65 | 0.044102 |
| `seedream-5.0-flash` | Standard | 1K | Per image | 0.99 | 0.011962 |
| `seedream-5.0-flash` | Standard | 2K | Per image | 0.99 | 0.011962 |
| `seedream-5.0-pro` | Standard | 1K | Per image | 3.50 | 0.042290 |
| `seedream-5.0-pro` | Standard | 2K | Per image | 3.50 | 0.042290 |
| `seedream-5.5` | Standard | 1K | Per image | 2.28 | 0.027549 |
| `seedream-5.5` | Standard | 2K | Per image | 3.99 | 0.048210 |
| `seedream-5.5` | Reference | — | Per reference image | 0.91 | 0.010995 |

## Video models

| Model ID | Mode | Quality | Billing unit | RUB (₽) | USD ≈ ($) |
| --- | --- | --- | --- | ---: | ---: |
| `gemini-omni-1.2-flash` | Standard | 1080p | Per second | 2.36 | 0.028515 |
| `gemini-omni-1.2-flash` | Standard | 4k | Per second | 5.49 | 0.066334 |
| `gemini-omni-1.2-flash` | Standard | 720p | Per second | 2.36 | 0.028515 |
| `grok-imagine-video-1.5` | Standard | 1080p | Per second | 25.64 | 0.309803 |
| `grok-imagine-video-1.5` | Standard | 480p | Per second | 8.21 | 0.099200 |
| `grok-imagine-video-1.5` | Standard | 720p | Per second | 14.36 | 0.173509 |
| `happywan` | Standard | 1080p | Per second | 12.252500 | 0.148044 |
| `happywan` | Standard | 480p | Per second | 3.063125 | 0.037011 |
| `happywan` | Standard | 720p | Per second | 6.126250 | 0.074022 |
| `kling-4.0` | Standard | 1080p | Per second | 19.06 | 0.230298 |
| `kling-4.0` | Standard | 720p | Per second | 12.74 | 0.153935 |
| `kling-4.0` | Video input | 1080p | Per second | 11.44 | 0.138227 |
| `kling-4.0` | Video input | 720p | Per second | 7.64 | 0.092312 |
| `kling-4.5-preview` | Standard | 1080p | Per second | 20.49 | 0.247576 |
| `kling-4.5-preview` | Standard | 480p | Per second | 5.10 | 0.061622 |
| `minimax-h3` | Standard | 2k | Per second | 7.03 | 0.084942 |
| `minimax-h3` | Standard | 768p | Per second | 4.28 | 0.051714 |
| `seedance-2.0` | Standard | 1080p | Per second | 37.90 | 0.457937 |
| `seedance-2.0` | Standard | 480p | Per second | 8.80 | 0.106328 |
| `seedance-2.0` | Standard | 720p | Per second | 16.11 | 0.194654 |
| `seedance-2.5` | Standard | 1080p | Per second | 57.13 | 0.690289 |
| `seedance-2.5` | Standard | 480p | Per second | 12.00 | 0.144993 |
| `seedance-2.5` | Standard | 720p | Per second | 23.80 | 0.287570 |
| `seedance-2.5` | Edit | 1080p | Per second | 42.73 | 0.516297 |
| `seedance-2.5` | Edit | 480p | Per second | 9.78 | 0.118170 |
| `seedance-2.5` | Edit | 720p | Per second | 18.83 | 0.227519 |
| `seedance-2.5-flash` | Standard | 480p | Per second | 6.53 | 0.078901 |
| `seedance-2.5-flash` | Standard | 720p | Per second | 14.72 | 0.177859 |
| `seedance-2.5-flash` | Video input | 480p | Per second | 4.00 | 0.048331 |
| `seedance-2.5-flash` | Video input | 720p | Per second | 9.03 | 0.109108 |
| `seedance-2.6` | Standard | 1080p | Per second | 68.77 | 0.830933 |
| `seedance-2.6` | Standard | 4k | Per second | 111.67 | 1.349284 |
| `seedance-2.6` | Standard | 720p | Per second | 27.95 | 0.337714 |
| `seedance-2.6` | Video input | 1080p | Per second | 41.34 | 0.499502 |
| `seedance-2.6` | Video input | 4k | Per second | 68.77 | 0.830933 |
| `seedance-2.6` | Video input | 720p | Per second | 16.77 | 0.202628 |
| `seedance-2.6-flash` | Standard | 1080p | Per second | 22.49 | 0.271742 |
| `seedance-2.6-flash` | Standard | 720p | Per second | 11.22 | 0.135569 |
| `seedance-2.6-flash` | Video input | 1080p | Per second | 13.39 | 0.161788 |
| `seedance-2.6-flash` | Video input | 720p | Per second | 6.69 | 0.080834 |
| `wan-3` | Standard | 1080p | Per second | 16.48 | 0.199124 |
| `wan-3` | Standard | 480p | Per second | 4.18 | 0.050506 |
| `wan-3` | Standard | 720p | Per second | 8.24 | 0.099562 |
| `wan-3-prime` | Standard | 1080p | Per second | 23.07 | 0.278750 |
| `wan-3-prime` | Standard | 480p | Per second | 5.61 | 0.067784 |
| `wan-3-prime` | Standard | 720p | Per second | 12.09 | 0.146081 |
