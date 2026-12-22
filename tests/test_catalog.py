import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class CatalogContractTests(unittest.TestCase):
    def test_public_artifacts_exist_and_are_machine_readable(self):
        for path in ('apis.json', 'data/models.json', 'openapi/neironych-api.json'):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file(), path)
                self.assertIsInstance(json.loads((ROOT / path).read_text()), dict)

    def test_catalog_matches_openapi_operations(self):
        dataset = json.loads((ROOT / 'data/models.json').read_text())
        spec = json.loads((ROOT / 'openapi/neironych-api.json').read_text())
        self.assertEqual(spec['openapi'], '3.1.0')
        self.assertEqual(len(dataset['models']), len({m['id'] for m in dataset['models']}))
        for model in dataset['models']:
            self.assertIn(model['endpoint'], spec['paths'])
            self.assertTrue(model['rates'])
            for rate in model['rates']:
                self.assertIsInstance(rate['price_rub'], str)
            for example in model['examples']:
                self.assertIn(example['path'], spec['paths'])
                self.assertEqual(example['body']['model'], model['id'])

    def test_examples_validate_against_their_request_schema(self):
        import jsonschema
        spec = json.loads((ROOT / 'openapi/neironych-api.json').read_text())
        dataset = json.loads((ROOT / 'data/models.json').read_text())
        def expand(value):
            if isinstance(value, dict):
                if '$ref' in value:
                    found = spec
                    for segment in value['$ref'][2:].split('/'):
                        found = found[segment]
                    return expand(found)
                return {k: expand(v) for k, v in value.items()}
            if isinstance(value, list):
                return [expand(v) for v in value]
            return value
        for m in dataset['models']:
            for e in m['examples']:
                with self.subTest(model=m['id'], path=e['path']):
                    schema = spec['paths'][e['path']]['post']['requestBody']['content']['application/json']['schema']
                    jsonschema.Draft202012Validator(expand(schema)).validate(e['body'])

    def test_generator_uses_public_fields_and_never_accepts_signed_urls(self):
        import sys
        sys.path.insert(0, str(ROOT / 'scripts'))
        from build_models import build_document, parse_agent_card
        card = '''# Model guide
Model ID: demo
POST /v1/images/generations

## Контракт
- Проверь доступность через каталог.
- Храни ключ безопасно.
- Заголовки: ключ и формат.
- n=1.

## Примеры JSON
POST /v1/images/generations
```json
{"model":"demo","prompt":"cup"}
```

## Обработка ответа
HTTP 200
'''
        listed = {'object': 'list', 'data':[{'id':'demo','hidden_metadata':'not for export'}]}
        tariffs = [{'model_slug':'demo','model_name':'Demo','modality':'image','mode':'default','resolution':'1k','price_rub':'1.50','billing_unit':'generation','unrecognized':'not for export'}]
        result = build_document(listed, tariffs, {'demo':card}, retrieved='fixture')
        self.assertEqual(result['models'][0]['rates'][0]['price_rub'], '1.50')
        self.assertNotIn('not for export', json.dumps(result))
        self.assertEqual(result['models'][0]['examples'][0]['body']['model'], 'demo')
        with self.assertRaises(ValueError):
            build_document(listed, [], {'demo':card}, retrieved='fixture')
        with self.assertRaises(ValueError):
            parse_agent_card('demo', card.replace('"cup"','"https://unknown.example.com/ref?signature=secret"'))
        with self.assertRaises(ValueError):
            parse_agent_card('demo', card.replace('"demo"','"different-model"'))
        with self.assertRaises(ValueError):
            build_document(listed, tariffs+tariffs, {'demo':card}, retrieved='fixture')

    def test_openapi_index_and_snapshot_cross_validation(self):
        import sys
        sys.path.insert(0, str(ROOT / 'scripts'))
        from validate import validate
        validate(ROOT)
