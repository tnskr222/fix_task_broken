There is an Apache-style access log at /app/access.log.

Generate a JSON report at /app/report.json.

Success criteria:

1. Create a valid JSON file at /app/report.json.
2. Include a field named total_requests containing the total number of log entries in the access log.
3. Include a field named unique_ips containing the number of distinct client IP addresses in the access log.
4. Include a field named top_path containing the most frequently requested path in the access log.