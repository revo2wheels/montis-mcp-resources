# Question map: Activity Analysis (What Next)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: analyze last activity
- Tools: get_activities, get_activity, get_activity_power_curve, get_activity_hr_curve, get_activity_pace_curve, get_activity_segments, get_activity_interval_stats, get_event
- How: get_activities to find the id; the rest for that one activity; get_event with paired_event_id for planned vs done

## Group 2
- Questions: analyze training block
- Reports: Season report (this 90-day block)

## Group 3
- Questions: analyze performance trends
- Reports: Season report, Summary report (last 365 days (summary))
- Tools: get_power_curves
- How: several date ranges in one call

## Group 4
- Questions: compare recent weeks
- Reports: Season report, Weekly report (weekly rows of the last 105 days (season))
- How: a named earlier week: weekly report with a start date

## Group 5
- Questions: compare training phases
- Reports: Season report, Summary report (last 365 days (summary))
