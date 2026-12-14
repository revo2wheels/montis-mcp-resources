# Question map: how to read reports and ask for a period

## What each report covers
- Weekly: the last 7 days, or the 7 days from `start`. Performance Intelligence: 7-day figures (90-day only when the week has none). The current week adds the events ahead and `future_forecast`.
- Season: the 90-day block with a 7-day overlay, one figure per window, not a series.
- Weekly and season: weekly rows (`phases`: tss, hours, ctl, atl, tsb) for 105 days, the only series. Energy System Progression (`energy_system_progression`, Ride and Run only): the power curve of the last 84 days against the 84 days before, the only built-in two-window comparison; for rides it holds `fatigue_resistance` (power kept after the kJ levels).
- Summary: one window from `start` to `end`, at least 90 days, 365 by default, with weekly rows. No power-curve comparison.
- Wellness: daily rows, last 42 days.
- A cached report equals a new run. For another period, run the report or tool for it.

## How to ask for a period
- run_weekly with `start` (the week's first day). run_summary with `start` and `end`. run_season and run_wellness take no dates.
- get_activities with `oldest`, `newest` and `fields` (comma-separated), one row per session:
  - load: start_date_local, type, moving_time, icu_training_load, icu_ctl, icu_atl
  - intensity: icu_intensity, icu_zone_times, icu_joules_above_ftp, interval_summary
  - W′: icu_max_wbal_depletion, icu_rolling_w_prime, icu_w_prime
  - drift and efficiency: decoupling (second half against first), icu_efficiency_factor, icu_variability_index
  - fitness: icu_rolling_ftp, icu_rolling_cp
  - how it felt, plan match: icu_rpe, session_rpe, feel, compliance, paired_event_id
  - fuelling: carbs_used, carbs_ingested
- get_power_curves with `type` and `curves`: several date ranges in ONE call, comma-separated, each `r.YYYY-MM-DD.YYYY-MM-DD` (per block or month). Ride only: add `-kj0` or `-kj1` to a range for the curve after the kJ levels. get_pace_curves takes the same `curves`.
- get_power_hr_curve with `start`, `end`, `type`: one range per call, once per period.
- get_activity with `activity_id`, one session per call. Per interval, in order: t, w, hr, dec, j_af (kJ above FTP), wbal_s and wbal_e (W′ balance at start and end), gap on runs.
- get_wellness with `date`: one day per call. get_calendar with `start` and `end`.
- Call a tool again with other inputs when needed, never with the same inputs.

## Last rules
- Read everything the entry names before answering.
- Say which periods were compared.
- If a named reading is empty or not logged, say so plainly; do not estimate it.
