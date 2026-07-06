There is an Apache-style access log located at `/app/access.log`.

Analyze the log and produce a JSON report at:

`/app/report.json`

Success criteria:

1. Count the total number of requests.
2. Count the number of unique client IP addresses.
3. Determine the most frequently requested path.
4. Write the results as valid JSON to `/app/report.json`.
5. The output file must contain only the computed report and must be valid JSON.