The file `/app/access.log` contains an Apache-style HTTP access log. Parse every line in the log and produce a JSON report saved to `/app/report.json`.

The report must contain exactly three keys:

- `total_requests` — the total number of log entries (integer).
- `unique_ips` — the number of distinct client IP addresses (integer).
- `top_path` — the request path that appears most often (string, e.g. `/index.html`). If there is a tie, pick any one of the tied paths.

Do not add extra keys. Do not wrap the output in markdown or any other format — write raw JSON only.
