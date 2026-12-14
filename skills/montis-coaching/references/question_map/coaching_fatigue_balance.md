# Question map: Fatigue balance (coaching)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: Is fatigue productive or accumulating excessively? | Am I absorbing training stress effectively? | Is fatigue resolving between sessions? | Is recovery keeping pace with accumulated stress? | Is recovery adequate relative to workload? | Is fatigue stabilizing across the week? | Is fatigue within the expected adaptive range? | Is fatigue resolving as expected after rest days? | Is fatigue signaling productive overload? | Is recovery effectively offsetting accumulated fatigue?
- Reports: Weekly report, Wellness report (last 7 days, wellness over the last 42 days)
- Tools: get_wellness
- How: date = today for today's row

## Group 2
- Questions: Is the current fatigue level supporting adaptation? | Is fatigue signaling progression or instability? | Is the fatigue pattern expected for this training phase? | Is recovery sufficient for continued progression?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)

## Group 3
- Questions: Is fatigue stabilizing or continuing to rise? | Is fatigue plateauing or escalating? | Is fatigue building gradually or abruptly?
- Reports: Weekly report, Season report (weekly rows of the last 105 days (season))

## Group 4
- Questions: Is the balance between fatigue and adaptation improving? | Is fatigue progressing in a productive way? | Is fatigue accumulating faster than adaptation?
- Reports: Weekly report, Season report (weekly rows of the last 105 days (season); adaptation: last 84 days vs the 84 days before (power curves in the report))
- How: fatigue: the weekly rows' ATL and TSB per week; adaptation: the same reports' ESPE windows (previous vs current); ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 5
- Questions: Is fatigue supporting stimulus or limiting performance? | Am I maintaining training quality despite fatigue? | Is fatigue interfering with high-quality sessions?
- Reports: Weekly report (last 7 days)
- Tools: get_activities, get_activity
- How: compliance, icu_rpe, feel per session; get_activity for key sessions

## Group 6
- Questions: Is fatigue beginning to constrain performance?
- Reports: Weekly report (last 7 days vs the weeks before)
- Tools: get_activities, get_activity
- How: get_activities compliance, icu_rpe, feel, icu_efficiency_factor per session for this week and for the weeks before (two date ranges); get_activity for key sessions

## Group 7
- Questions: Is fatigue manageable across consecutive sessions?
- Reports: Weekly report, Wellness report (last 7 days, wellness over the last 42 days)
- Tools: get_wellness, get_activities
- How: wellness report daily rows; get_activities start_date_local, icu_training_load, icu_rpe, feel per session this week, session by session; get_wellness date = today
