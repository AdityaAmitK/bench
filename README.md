# Workflow Bench

[Public leaderboard](https://bench.adityakinjawadekar.com) · [Prompt](candidate-56.txt)

One response covers nine tasks in software engineering, coordination and data analysis. Scoring is deterministic. Each published row represents a single attempt, so ties and small differences say little about reliability. This measures decisions on supplied evidence, not live tool use. All examples are fictional.

## Run

Use a fresh session. Give the model only the contents of candidate-56.txt or permit a single read of that file. No other tools, hints, retries or prior results. Save the first final response verbatim to a local file outside the repository. Invalidate runs that access other inputs.

With Python 3, run the following commands from the checkout.

```sh
python3 workflow.py score 56 < /path/to/reply.txt
python3 record.py "Model name" medium < /path/to/reply.txt
```

The second command adds a local leaderboard row and refuses duplicates. Review results.json before publishing. Keep raw replies private. Serve index.html, candidate-56.txt and results.json together on a static HTTP server. The site has no backend.

Generate additional cases with `python3 workflow.py prompt 57` and grade with the same seed. Keep other seeds separate from the seed 56 leaderboard. Varying the seed changes letter assignments, numbers and IDs within the same task templates. The public key makes this unsuitable as a secret holdout.

## Scoring

Code review 15, async JavaScript 10, SQL 12, release planning 15, agent routing 15, ticket brief 8, deployment status 10, ledger 10, strategy analysis 5.

Invalid JSON, duplicate or incorrect keys and wrong value types score zero. Exact positions earn credit. Wrong array length zeros that section. Ticket order must match exactly. Prohibited release or routing choices or a live sale zero the task and cap the total at 60. See workflow.py for exact rules.
