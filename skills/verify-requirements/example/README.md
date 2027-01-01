# Example: a bill splitter

A finished small project. Run the skill's script from this folder:

```
python3 ../scripts/verify.py status
```

`verification/records.jsonl` holds two reviews of each requirement by Claude Sonnet 5.6, each in a fresh session
without tools. In the first round the code passed and all three tests failed review. For example, both fairness cases
left exactly one cent over, so code that gives the whole remainder to one person would have passed them. The tests
were extended and the second round passed. These reviews replaced an earlier set, made before we changed the
reviewer's instructions. We also left out one round in between, in which REQ-003 failed again because no test used the
smallest accepted values. The commit is null because the reviews were made outside git.
