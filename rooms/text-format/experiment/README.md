# Reproduce the experiment

Install the pinned dependency with `python -m pip install -r requirements.txt`.
Place the Hugging Face `tokenizer.json` files for [Xenova/gpt-4o](https://huggingface.co/Xenova/gpt-4o) and optionally [Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B) at `/opt/tok/gpt-4o/tokenizer.json` and `/opt/tok/qwen2.5/tokenizer.json`. Alternatively set `TOKENIZER_ROOT` to a directory containing those two subdirectories. Then run `python run.py` from this directory. No API key or network is used by the script.

The exact measured files have SHA-256 hashes `43a3ad4618a6a938f8c2614154ea10c31ad53a62d5683ae0b0e6133575cef07e` (GPT-4o) and `c0382117ea329cdf097041132f6d735924b697924d6f6fc3945713e96ce87539` (Qwen). The script counts text only, without special tokens, system instructions or API framing.

The facts file contains original paired English and Portuguese statements. The six unabridged forms are generated from it, as is the English abbreviation; the check looks for each complete statement (after applying the same abbreviation rule for that form). It catches omissions and literal changes but is not an independent semantic or quality assessment. The renderings intentionally retain natural-language statements inside structured formats; other schemas or prose can yield different counts.
