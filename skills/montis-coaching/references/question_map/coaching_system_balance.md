# Question map: System balance (coaching)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: Where is my current limiting factor — durability, repeatability, or neural load? | Which system currently constrains performance most? | Which system currently limits progression?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- How: the reports put the three on one footing: durability state and drift bands, W' depletion bands, high-intensity-days bands (green/amber/red each); the question engine picks the dominant signal across durability, repeatability, neural density, fatigue and load (report action 'reflection', signal); add ESPE system_status per energy system (incl. aerobic_durability), Ride rank_weakest, fatigue_resistance primary_limiter, and event readiness limiting_factors

## Group 2
- Questions: Is aerobic durability limiting performance?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- How: durability state 7d and 90d, mean decoupling and its band, ESPE system_status.aerobic_durability, aerobic_durability_ratio and durability_gradient, Ride fatigue_resistance state/primary_limiter, event readiness limiting_factors ('Durability drift'); the question engine's dominant signal says whether durability leads

## Group 3
- Questions: Is anaerobic repeatability becoming a constraint?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- How: W' depletion bands (mean/max, high depletion sessions 7d and 90d), w_prime_divergence_7d against the expected 0.30, ESPE system_status.anaerobic and 1m delta; the question engine's dominant signal says whether repeatability leads

## Group 4
- Questions: Is neural load dominating the training profile? | Is any system being neglected? | Is any system receiving insufficient stimulus?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: icu_zone_times, icu_joules_above_ftp per session

## Group 5
- Questions: Which physiological system needs the most development? | Is system balance improving across the block? | Is system development balanced across demands? | Is one system progressing faster than the others? | Which capacity is improving most clearly? | Is the current emphasis producing balanced development? | Are multiple systems progressing together? | Is the weakest system improving? | Is system balance improving across recent weeks?
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_curves
- How: several date ranges in one call for more windows; ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 6
- Questions: Is training emphasizing the correct system? | Are system adaptations aligned with the training phase?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)

## Group 7
- Questions: Is physiological balance evolving as expected?
- Reports: Weekly report, Season report (last 7 days and this 90-day block; last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_curves
- How: the same reports' ESPE windows (previous vs current); several date ranges in one get_power_curves call for more windows; ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 8
- Questions: Is the training stimulus aligned with the limiting factor? | Is training addressing the primary performance constraint?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities, get_calendar
- How: read the limiter as above (dominant signal, PI bands, ESPE system_status / rank_weakest / fatigue resistance primary_limiter), then the stimulus: the week's zone split and polarisation, session types from get_activities icu_zone_times, ESPE system_guidance (which stimulus the state calls for), ADE adaptation_focus and event_demand, and the planned sessions in get_calendar

## Group 9
- Questions: Is system balance shifting across training phases? | Is physiological balance improving over time? | Is system balance supporting long-term development?
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_power_curves
- How: several date ranges in one call; ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating
