# Results

Measured 2026-12-17 with Python `tokenizers` 0.22.2, using `Tokenizer.from_file` and `add_special_tokens=False`. Percentages are changes relative to English prose. The tokenizer files and checksums are documented in [the experiment](../experiment/README.md).

## GPT-4o: Xenova/gpt-4o (o200k)

| Form | Tokens | Change vs English prose |
|---|---:|---:|
| Portuguese prose | 75 | +23.0% |
| English prose | 61 | +0.0% |
| Bullets | 69 | +13.1% |
| JSON | 103 | +68.9% |
| YAML | 85 | +39.3% |
| CSV | 81 | +32.8% |
| Abbreviated English | 51 | -16.4% |

## Qwen2.5: Qwen/Qwen2.5-7B

| Form | Tokens | Change vs English prose |
|---|---:|---:|
| Portuguese prose | 89 | +39.1% |
| English prose | 64 | +0.0% |
| Bullets | 72 | +12.5% |
| JSON | 106 | +65.6% |
| YAML | 88 | +37.5% |
| CSV | 84 | +31.2% |
| Abbreviated English | 54 | -15.6% |

The literal fact check reports no missing statements for all seven forms, including the abbreviated form. It is not an independent semantic check or a quality score; see the experiment's limitations.
