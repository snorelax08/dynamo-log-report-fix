There is an Apache-style access log at /app/access.log.

Analyze the log and produce a JSON report at /app/report.json.

Success criteria:

1. Count the total number of requests and store it in the `total_requests` field.
2. Count the number of unique client IP addresses and store it in the `unique_ips` field.
3. Determine the most frequently requested path and store it in the `top_path` field.
4. Write the report as valid JSON to the exact path `/app/report.json`.