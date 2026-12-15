# Question map: Durability (coaching)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: Is my durability improving or am I still decoupling under sustained load? | Is endurance resilience improving compared with recent weeks? | Has durability progressed or plateaued?
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_activities, get_power_curves, get_power_hr_curve
- How: get_activities decoupling and icu_efficiency_factor over both blocks; get_power_curves with two date ranges (and -kj0/-kj1 for Ride) in one call; get_power_hr_curve with start and end per block

## Group 2
- Questions: Did aerobic stability hold across longer sessions this week?
- Reports: Weekly report (last 7 days)
- Tools: get_activities, search_activities
- How: get_activities for this week's long sessions (decoupling, moving_time); search_activities with `ids: <those sessions> rows: t,w,spd,hr,dec` for their intervals, in one call

## Group 3
- Questions: Is decoupling suggesting durability strain or normal fatigue? | Are endurance sessions reinforcing durability or exposing drift? | Is decoupling revealing durability limits or expected fatigue?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: decoupling and moving_time per session over the same period

## Group 4
- Questions: Am I able to maintain output late in sessions or drifting early? | Am I maintaining control across extended efforts? | Am I sustaining steady output late in longer sessions? | Am I finishing longer efforts with the same control I started with? | Am I maintaining aerobic efficiency late in workouts?
- Reports: Weekly report (last 7 days)
- Tools: get_activities, search_activities, get_activity_power_curve, get_activity_pace_curve, analyze_activity_terrain_execution
- How: decoupling is itself the late-vs-early figure (second half against first half) for every session in one get_activities call (fields decoupling, moving_time); the weekly durability block sums it (mean/max, high_drift_sessions_7d, long_sessions_7d, state); for the long sessions, search_activities with `ids: <the long sessions> rows: w,spd,gap,dec` in one call: interval watts/pace and dec in order; rides: get_activity_power_curve kj0/kj1 for power after the athlete's kJ levels; runs: interval GAP in order or terrain execution segments in route order

## Group 5
- Questions: Is pacing stability improving across longer rides? | Is pacing stability improving under fatigue?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities, search_activities
- How: variability index is Montis's pacing-stability measure (the Lab labels a session steady or stochastic from it) and the reports carry it as mean_variability_index_7d and _90d; filter get_activities to the long rides (moving_time) and compare icu_variability_index and decoupling across the period; search_activities with `ids: <the chosen rides> rows: w` for interval watts in order on chosen rides, in one call

## Group 6
- Questions: Am I holding efficiency deeper into sessions than before?
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_activities, get_power_curves
- How: decoupling (second half against first half) per session over both blocks in get_activities; season report: mean_decoupling_90d (Endurance Decay 90d), durability state 90d against the 7-day overlay; rides: get_power_curves two date ranges with -kj0/-kj1 in one call; efficiency: icu_efficiency_factor per session and mean_efficiency_factor_90d

## Group 7
- Questions: Are longer efforts showing better stability than previous blocks? | Are longer rides showing improved efficiency across time? | Are long efforts becoming easier to sustain?
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_activities, get_power_curves, get_power_hr_curve
- How: get_activities with each block's dates: moving_time and type to pick the long sessions, then decoupling and icu_efficiency_factor of those sessions, earlier block vs recent; get_power_curves with both blocks' date ranges (and -kj0/-kj1 for Ride) in one call; get_power_hr_curve once per block (start and end of each)

## Group 8
- Questions: Is fatigue affecting pacing earlier than expected?
- Reports: Weekly report (last 7 days)
- Tools: search_activities, get_event, get_activities
- How: expected = the planned workout (paired_event_id -> get_event steps and targets; compliance; both from get_activities) and the athlete's own earlier sessions of that workout; read interval watts/pace and dec in order against the plan's steps: search_activities with `ids: <this session and those earlier sessions> rows: t,w,spd,dec` in one call; the engine's 5% drift line (high_drift_sessions, the Lab's drift flag) marks drift

## Group 9
- Questions: Is aerobic durability keeping pace with training load? | Is durability responding to recent training stimulus? | Is durability developing in line with training volume?
- Reports: Season report (this 90-day block)
- Tools: get_activities
- How: decoupling with icu_training_load and moving_time per session; season weekly rows give the load

## Group 10
- Questions: Are endurance adaptations appearing in session stability?
- Reports: Weekly report, Season report (this 90-day block, earlier weeks vs recent weeks)
- Tools: get_activities, get_power_hr_curve
- How: get_activities decoupling, icu_efficiency_factor and moving_time per session across the block, oldest to newest, earlier weeks vs recent weeks; get_power_hr_curve once for the earlier part and once for the recent part of the block (start, end, type)

## Group 11
- Questions: Is endurance resilience strengthening across the block?
- Reports: Season report (this 90-day block)
- Tools: get_activities
- How: decoupling per session across the block, oldest to newest

## Group 12
- Questions: Is fatigue resistance improving across extended sessions?
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_curves, get_activities
- How: rides: the report's fatigue_resistance block (state, trend, overall vs previous retention, retention_change_pp, primary_limiter, after_kj) for the last 85 days against the 85 before; older blocks: get_power_curves Ride with date ranges plus -kj0/-kj1; the condition is the athlete's kJ levels in sport settings (Montis lets them set these in Athlete Profile); runs and other sports: durability state and mean decoupling 7d vs 90d, and per-session decoupling
