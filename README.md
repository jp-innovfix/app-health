# App Health

A shared product-health review format for apps. Each app supplies its own metrics and benchmarks; the report turns them into a short daily review.

## Three report tabs

1. **Product manager focus** — the most important metric gaps, supporting numbers, and suggested investigations. Separate evidence from possible causes.
2. **Revenue graph** — this week versus last week, with a comparison of the same completed weekdays.
3. **Metrics** — registrations, signup-day purchase conversion, call connections, average talk time, ARPU, ARPPU, and D3 app-open retention where applicable.

Use a neutral report background, readable text, and small status highlights. Keep the tabs clear and easy to switch. Tickets are outside this review's scope.

## Use with any app

Copy [`examples/app.example.json`](examples/app.example.json), give the app a name, and set the metrics and targets that apply. Calling metrics can be disabled for apps without calls. Benchmarks are app-specific: the example calling-app thresholds are starting values, not universal industry standards.

Read [`docs/metrics.md`](docs/metrics.md) before connecting data. Every report must include its timezone, reporting date, source timestamp, freshness, and completion status. Show missing data as unavailable, never as zero.

For a scheduled deployment, the host application should collect and save the previous complete day's report at **4:00 AM Asia/Kolkata**. This repository does not install a scheduler or connect to production data.

## Public repository scope

This repository contains the reusable review format and example configuration only. It contains no production records, live app reports, private application source, host addresses, or credentials. Keep production configuration and report storage in the application that runs the review.
