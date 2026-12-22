# Нейроныч — каталог API текста, фото и видео + SDK

[English](README.md) · [Документация API](https://api.xn--e1aikcel5c5a.online/docs) · [Каталог и тарифы](https://api.xn--e1aikcel5c5a.online/prices) · [Кабинет и ключи](https://api.xn--e1aikcel5c5a.online/cabinet)

Единый HTTPS API для текста, изображений и видео. В репозитории находятся клиентские инструменты, примеры и публичные контракты для интеграторов, без серверной реализации.

## Машиночитаемые контракты

| Файл | Назначение |
| --- | --- |
| [APIs.json](apis.json) | Индекс API для инструментов и ИИ-агентов |
| [OpenAPI 3.1](openapi/neironych-api.json) | 16 документированных операций; импорт в Postman, Insomnia или генерация клиента |
| [Каталог моделей](data/models.json) | Доступные ID, типы, ограничения, примеры JSON, тарифы и время получения данных |

Цены передаются в рублях в виде десятичных строк. Публичный тариф не обязательно совпадает с тарифом вашего аккаунта. Перед платным запросом проверьте актуальные возможности и доступность модели. OpenAPI описывает общие контракты, а ограничения конкретных моделей приведены в каталоге и документации.

```bash
# Бесплатные публичные запросы без API-ключа.
curl --fail https://api.xn--e1aikcel5c5a.online/v1/models
curl --fail https://api.xn--e1aikcel5c5a.online/api/v1/catalog/pricing

# Посмотреть тарифы на видео из сохранённого каталога.
jq -r '.models[] | select(.category=="video") | .id as $id | .rates[] | [$id,.mode,.resolution,.price_rub,.billing_unit] | @tsv' data/models.json
```

- [Быстрый старт](examples/api-quickstart/README.ru.md): открытый каталог и офлайн-примеры.
- [Python SDK](sdk/python): синхронный и асинхронный клиент для Python 3.12+.
- [TypeScript SDK](sdk/typescript): Node.js 22+.
- [n8n](sdk/n8n): ручные, неактивные шаблоны, включая получение публичных цен.

Оба SDK поддерживают Chat Completions, Responses, Messages, Gemini JSON, генерацию и редактирование фото, асинхронные видео, загрузочные билеты, публичные и персональные тарифы и баланс. SSE доступен для Chat Completions, Responses и Messages.

## Обновление каталога и проверки

```bash
python scripts/build_models.py            # только публичные GET, без генераций
python scripts/build_models.py --check    # проверка изменений без записи
python -m pip install -r scripts/requirements-catalog.txt
python scripts/validate.py
python -m openapi_spec_validator openapi/neironych-api.json
python -m unittest discover -s tests -v
```

Сборщик сверяет публичные ID, цены и документированные примеры. При расхождениях он останавливается, не перезаписывая данные. При добавлении или изменении публичной модели обновите снимок, проверьте изменения контракта и тесты SDK. Для генерации сохраняйте исходный JSON и ключ идемпотентности; не запускайте повторно платную задачу с новым ключом при таймауте. Не передавайте API-ключ на адрес временной загрузки или скачивания. Тесты не создают платных запросов; пакеты пока не опубликованы в PyPI/npm.

Лицензия [MIT](LICENSE). У сторонних зависимостей свои лицензии.
