# Hypothesis: text format on GPT-4o

Date: 2026-12-17. Written before counting tokens.

For one synthetic handoff with the same facts in each form, I expect GPT-4o's
o200k tokenizer to put Portuguese prose within 20% of English prose, and
bullets, JSON, YAML and CSV within 25% of English prose. I expect a rule-based
abbreviation to reduce English prose by at least 5%, but potentially damage
facts such as paths or numbers. Percentages are relative to English prose.

The first prediction is contradicted if Portuguese differs by more than 20%;
the second if any listed structured form differs by more than 25%; the third
if abbreviation saves less than 5%. A complete fact check would contradict
the expected damage for this particular passage and rule, not prove that all
abbreviation is safe. Token counts alone cannot establish handoff quality.

The Claude room reported a maximum change of 14%, and script abbreviation
damaged data without lowering the quality score. This experiment tests token
counts and explicit fact retention on a new synthetic example, not that
quality score or the original private corpus.
