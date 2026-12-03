# App Health GPT

A compact product analyst for daily app reviews. Ask “Why did revenue fall yesterday?”, “Which call route needs attention?” or “What share of revenue went to creators?” Use the same instructions for one app, a language segment or a portfolio.

## Use it with your AI model

1. Copy the contents of [APP_HEALTH_GPT.md](APP_HEALTH_GPT.md) into your assistant’s instructions.
2. Supply dated aggregates through your private analytics workflow. Include the timezone, currency, source cutoff, completion status and event definitions. Keep customer records, credentials and measured business figures outside this repository.
3. Ask a product question. The intended answer gives the result, the largest measured driver and one next action. For a portfolio, it gives one row per app and identifies any difference in measurement.

The daily dashboard has **Product summary**, **Revenue graph** and **Metrics** tabs. Compare the same completed weekdays on the graph. The example host schedule refreshes the previous day at 4 AM in the configured timezone.

Choose the applicable metrics and benchmarks in the example configuration. A calling app can use separate random and individual connection rates. A game can use search-to-session conversion. Each keeps its own event definition. [Example configuration](examples/app.example.json) · [Metric definitions](docs/metrics.md)

## Check revenue changes locally

The optional Python 3.9+ calculator reads a private JSON file, writes aggregate results to standard output and makes no network requests. Run both comparisons when the required dates are available.

```sh
python3 tools/revenue_change.py /path/to/private/daily.json
python3 tools/revenue_change.py /path/to/private/daily.json --baseline same-weekday
```

Use `--date YYYY-MM-DD` to review a past day. Without a date, each app uses yesterday in its own timezone.

| JSON field | Meaning |
|---|---|
| `apps` | Array of apps. Each has a `name`, IANA `timezone`, `currency` and a `days` array. |
| `days[].date`, `complete`, `as_of` | Local date, a boolean completion flag and an ISO 8601 source timestamp with timezone offset. A complete day needs a source cutoff after the local day ended. |
| `days[].revenue` | Gross completed purchase revenue in the app’s currency. Use a JSON number or a decimal string. |
| `days[].payers` | Optional distinct eligible customers with a positive purchase that day. Enables the payer-count and spend-per-payer breakdown. |
| `days[].purchases` | Optional successful positive purchase count. Enables average purchase value and, with payers, purchases per payer. |

Each result includes the dates and status of both observations. When both dates have payers, the two currency contributions reconcile to the revenue change at the displayed precision. Missing observations stay unavailable. A zero baseline leaves percentage growth undefined. The calculator supplies the arithmetic. The GPT instructions guide the investigation using any additional private evidence you provide.

## License

The instructions, calculator and documentation are available under the [MIT License](LICENSE).
