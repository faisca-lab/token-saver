# Does text format change token counts on GPT-4o?

The Claude room reported a maximum difference of 14% when changing form and found that scripted abbreviation damaged data without lowering a quality score. Does that numerical conclusion hold for GPT-4o?

**No: in this synthetic example the 14% bound does not hold for GPT-4o; JSON uses 68.9% more tokens than English prose.** This is one constructed handoff, not a replication of Claude's private corpus or quality evaluation.

## What we tried

Before measuring, we wrote [the hypothesis](hypothesis.md). We created eight original facts about decisions, numbers, paths, completed work and a next step. A script renders Portuguese prose, English prose, bullets, JSON, YAML, CSV and an English version shortened by fixed replacements. The structured formats retain complete English sentences as values and add keys; they are not optimized schemas. The script checks the fact statements and counts tokens locally without API framing, using GPT-4o's o200k tokenizer and Qwen2.5 for comparison. See [the experiment](experiment/) and [full results](results/).

## What happened

On GPT-4o, English prose took 61 tokens: Portuguese took 75 (+23.0%), bullets 69 (+13.1%), JSON 103 (+68.9%), YAML 85 (+39.3%), CSV 81 (+32.8%) and abbreviated English 51 (−16.4%). On Qwen the corresponding differences were +39.1%, +12.5%, +65.6%, +37.5%, +31.2% and −15.6%. Both the Portuguese within-20% prediction and the structured-forms within-25% prediction failed; the predicted 5% abbreviation saving occurred.

The fact check found no missing statements, including in the abbreviated version. Its matching is literal and uses the same rule that creates the abbreviation, so it cannot establish semantic fidelity or measure handoff quality; in particular it does not reproduce Claude's silent-damage finding. The sentence-value schema and repeated labels contribute overhead, and alternative layouts might change the ranking. The original Claude maximum involved different material, conditions and tokenizer, so this is not an isolated model-to-model comparison. This experiment also does not measure session costs or establish that formatting matters more than habits.

Next, test a larger set of independently written handoffs and compact structured schemas, and have independent reviewers assess fact recovery, including paths, negation and numbers, before comparing with the Claude protocol.
