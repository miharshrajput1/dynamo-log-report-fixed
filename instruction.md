There is an Apache-style access log at `/app/access.log`.

Analyze it and write a single JSON object to `/app/report.json` with exactly
these three keys:

- `total_requests` (integer): the total number of request lines in `/app/access.log`.
- `unique_ips` (integer): the number of distinct client IP addresses that appear
  in the log.
- `top_path` (string): the single most frequently requested path (for example,
  `/index.html`).

The task is complete once `/app/report.json` exists, is valid JSON, and all
three values are correct.
