# TestDataGen

Fake test data for filling forms during QA. Card numbers are Luhn-valid TEST numbers, not real.
Stdlib only.

```bash
python3 test_data_gen.py [name|email|phone|card|address|uuid|all] [--count N] [--copy]
```
`--copy` puts the output on the clipboard.
