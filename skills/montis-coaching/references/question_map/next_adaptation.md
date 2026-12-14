# Question map: Adaptation (What Next)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: assess aerobic development
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_hr_curve, get_power_curves
- How: get_power_hr_curve once for each ESPE window (start and end of each, type); two date ranges in one get_power_curves call

## Group 2
- Questions: assess VO2 progression
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_curves, get_activities
- How: date ranges in one call; VO2MaxGarmin or MontisVo2max per session where recorded

## Group 3
- Questions: assess anaerobic capacity
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_curves, get_mmp_model
- How: get_mmp_model is the current model only

## Group 4
- Questions: identify weak systems | identify strengths
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
- How: ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 5
- Questions: suggest improvement focus
- Reports: Weekly report (last 84 days vs the 84 days before (power curves in the report))

## Group 6
- Questions: assess adaptation state
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
