# Metric definitions

Evaluate each app independently. Define its eligible customer population before calculating metrics. For calling apps using the example configuration, exclude bots and creators from customer counts and caller populations.

## Revenue and registrations

- **Revenue:** gross successful, positive production purchases. Prefer payment completion time for the daily report. If another revenue source uses payment creation time, label it explicitly and reconcile the totals before comparing them.
- **Registrations:** unique eligible customers registered within the reporting calendar day.
- **Signup-day first-purchase conversion:** eligible customers whose first successful, positive production purchase completed on the same local calendar day as registration, divided by eligible registrations that day. The example target is strictly above 25%; exactly 25% does not qualify. Report registration-plus-24-hour conversion separately and label incomplete windows provisional.

## Calls

- **Connection rate:** confirmed media-connected attempts divided by all eligible call attempts. Evaluate audio and video separately, and show random and individual calls separately. Retain upgraded call legs. Acceptance and ended status alone are not proof of media connection. The example target is strictly above 50%; exactly 50% does not qualify.
- **Average talk time:** recorded duration divided by the number of completed, confirmed media-connected calls. Include short calls and upgraded legs; exclude failed, unconnected, and ongoing attempts. The example targets are strictly above 150 seconds for audio and 100 seconds for video. No eligible completed calls means unavailable.
- Show unclassified call attempts separately so they are not silently discarded or assigned to a category.

## Revenue per user

- **ARPPU:** gross successful, positive production purchase revenue divided by unique eligible paying customers in the same period, using payment completion time. Include new and returning payers and all their repeat purchases. The example daily target is strictly above INR 450. No payers means unavailable.
- **ARPU:** select and label the active-user definition per app. For the example calling app, use unique eligible callers with at least one recorded call attempt during the period, including failed attempts. Divide the period's eligible purchase revenue by that count. Do not quietly replace this with registrations or app opens. No active users means unavailable. No default ARPU target is configured.

## D3 app-open retention

Unique eligible customers with a recorded app open on exactly the third local calendar day after registration, divided by the full registration-day cohort. Count each customer once and wait for the complete D3 calendar day before a final verdict. An empty cohort or missing open evidence means unavailable.

The example target is at least 4%, including exactly 4%. Keep this separate from call or message activity retention and rolling three-day returns. Document how each backend records an app open; a heartbeat-based implementation must state its inactivity threshold.

## Creator payouts and repeat activity

- **Net payout share** is net creator withdrawals recorded as paid divided by gross completed purchase revenue for the same local day. Include the rupee or other local-currency amount and count. Prefer the settlement timestamp. Label any reporting-date or notification-time substitute.
- **Gross payout share** uses the withdrawal amount before deductions on those paid records. **Earnings share** uses money credited to creator balances on the earning date. A creator can earn one day and withdraw another. The period share is the sum of amounts divided by the sum of revenue. With zero revenue the share is unavailable.
- **Repeat calls** count the share of signup-day callers who complete another eligible call on local days 1–7 after signup. Report returns to any creator and returns to the original creator separately. For **repeat purchases**, follow first-time buyers from their first purchase date and count each buyer who buys again on days 1–7. Only use cohorts with all seven follow-up days observed.
- **D1-only purchase conversion** uses first purchases on the next local calendar day. Cumulative conversion through D1 includes both D0 and D1 first buyers. Registration plus 24 hours uses elapsed time from each registration. All three use the full eligible registration cohort as denominator.

## Dates, comparisons, and recommendations

Use explicit dates and the configured app timezone. Include source timestamps and show when a saved report is stale. Never relabel an older report as yesterday's report. Compare this week's completed weekdays with the corresponding weekdays from the prior week; show the prior full-week total only as a separately labeled number. Missing observations are not zero revenue.

Recommendations should name the metric, its denominator, the gap to the app's target, and a practical investigation. Do not present a suspected cause as an established fact. Track payer counts alongside ARPPU, and do not interpret a higher average caused by losing smaller payers as growth.
