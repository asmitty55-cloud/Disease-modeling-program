# model_outputs_bundle.md

Generated: 2026-07-06T14:19:37

This bundle was created for code review / continuation in chat.

Project root:

```text
C:\Users\AndrewNsmith\Documents\Disease modeling program
```



==========================================================================================
## FILE: data/models/springdale/delia.json
==========================================================================================

```json
{
  "model": "delia_radicum",
  "common_name": "Cabbage root maggot",
  "scientific_name": "Delia radicum",
  "crop": "cabbage",
  "status": "confirmed_active_infestation",
  "risk": "confirmed_active_infestation",
  "activity": "early adult emergence possible",
  "season_start_rule": "March 1",
  "season_start_date": "2026-03-01",
  "first_weather_date_used": "2026-03-01",
  "latest_weather_date": "2026-07-02",
  "seasonal_weather_coverage_complete": true,
  "base_temp_c": 4.0,
  "current_cumulative_dd": 200.791,
  "current_cumulative_dd_base4c": 200.791,
  "current_cumulative_dd_base43f": 139.472,
  "spring_emergence_status": {
    "stage": "first emergence",
    "activity": "early adult emergence possible",
    "risk": "early_emergence"
  },
  "generation_status": {
    "generation_stage": "before 1st generation adult threshold",
    "current_generation": 0,
    "last_generation_event": null,
    "next_generation_event": {
      "dd": 300,
      "generation": 1,
      "label": "1st generation adults",
      "short_label": "Gen 1 adults"
    },
    "next_generation_dd_remaining": 160.5
  },
  "threshold_reference_lines": [
    {
      "dd": 161,
      "label": "First emergence / ~1%",
      "short_label": "~1%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 204,
      "label": "~25% adult emergence",
      "short_label": "25%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 251,
      "label": "~50% / peak spring flight",
      "short_label": "50% / peak",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 304,
      "label": "~75% adult emergence",
      "short_label": "75%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 387,
      "label": "~95% adult emergence",
      "short_label": "95%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    }
  ],
  "generation_threshold_reference_lines": [
    {
      "dd": 300,
      "generation": 1,
      "label": "1st generation adults",
      "short_label": "Gen 1 adults"
    },
    {
      "dd": 1476,
      "generation": 2,
      "label": "2nd generation peak / egg laying",
      "short_label": "Gen 2 peak"
    },
    {
      "dd": 2652,
      "generation": 3,
      "label": "3rd generation peak / egg laying",
      "short_label": "Gen 3 peak"
    }
  ],
  "threshold_crossings": [
    {
      "date": "2026-06-27",
      "track": "spring_emergence_base4c",
      "dd": 161,
      "label": "First emergence / ~1%"
    }
  ],
  "threshold_reference_note": "Reference lines show approximate Delia radicum/cabbage root maggot adult emergence thresholds in degree-days. They are displayed for timing interpretation and should be used with field scouting.",
  "advisory": "Confirmed active cabbage root maggot larval feeding/root damage has been observed at this site. Use degree-days as timing support only; do not interpret a low or pre-threshold model value as absence of infestation. Scout affected plantings and consider transplant-source risk, crop stage, and label-compliant management options.",
  "timeline": [
    {
      "date": "2026-03-01",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-02",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-03",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-04",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-05",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-06",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-07",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-08",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-09",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-10",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-11",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-12",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-13",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-14",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-15",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-16",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-17",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-18",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-19",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-20",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-21",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-22",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-23",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-24",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-25",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-26",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-27",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-28",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-29",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-30",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-31",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-01",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-02",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-03",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-04",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-05",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-06",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-07",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-08",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-09",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-10",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-11",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-12",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-13",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-14",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-15",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-16",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-17",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-18",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-19",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-20",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-21",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-22",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-23",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-24",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-25",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-26",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-27",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-28",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-29",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-30",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-01",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-02",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-03",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-04",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-05",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-06",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-07",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-08",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-09",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-10",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-11",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-12",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-13",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-14",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-15",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-16",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-17",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-18",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-19",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-20",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-21",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-22",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-23",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-24",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-25",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-26",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-27",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-28",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-29",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-30",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-31",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-06-01",
      "daily_dd_base4c": 1.325,
      "daily_dd_base43f": 0.473,
      "daily_dd": 1.325,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 1.325,
      "cumulative_dd_base43f": 0.473,
      "cumulative_dd": 1.325,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 299.5,
      "type": "observed"
    },
    {
      "date": "2026-06-02",
      "daily_dd_base4c": 3.604,
      "daily_dd_base43f": 2.289,
      "daily_dd": 3.604,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 4.929,
      "cumulative_dd_base43f": 2.762,
      "cumulative_dd": 4.929,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 297.2,
      "type": "observed"
    },
    {
      "date": "2026-06-03",
      "daily_dd_base4c": 4.385,
      "daily_dd_base43f": 2.885,
      "daily_dd": 4.385,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 9.314,
      "cumulative_dd_base43f": 5.647,
      "cumulative_dd": 9.314,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 294.4,
      "type": "observed"
    },
    {
      "date": "2026-06-04",
      "daily_dd_base4c": 10.117,
      "daily_dd_base43f": 8.021,
      "daily_dd": 10.117,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 19.431,
      "cumulative_dd_base43f": 13.668,
      "cumulative_dd": 19.431,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 286.3,
      "type": "observed"
    },
    {
      "date": "2026-06-05",
      "daily_dd_base4c": 4.175,
      "daily_dd_base43f": 2.278,
      "daily_dd": 4.175,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 23.606,
      "cumulative_dd_base43f": 15.946,
      "cumulative_dd": 23.606,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 284.1,
      "type": "observed"
    },
    {
      "date": "2026-06-06",
      "daily_dd_base4c": 7.603,
      "daily_dd_base43f": 6.032,
      "daily_dd": 7.603,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 31.209,
      "cumulative_dd_base43f": 21.978,
      "cumulative_dd": 31.209,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 278.0,
      "type": "observed"
    },
    {
      "date": "2026-06-07",
      "daily_dd_base4c": 3.33,
      "daily_dd_base43f": 1.224,
      "daily_dd": 3.33,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 34.539,
      "cumulative_dd_base43f": 23.202,
      "cumulative_dd": 34.539,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 276.8,
      "type": "observed"
    },
    {
      "date": "2026-06-08",
      "daily_dd_base4c": 2.668,
      "daily_dd_base43f": 1.18,
      "daily_dd": 2.668,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 37.207,
      "cumulative_dd_base43f": 24.382,
      "cumulative_dd": 37.207,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 275.6,
      "type": "observed"
    },
    {
      "date": "2026-06-09",
      "daily_dd_base4c": 9.375,
      "daily_dd_base43f": 7.507,
      "daily_dd": 9.375,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 46.582,
      "cumulative_dd_base43f": 31.889,
      "cumulative_dd": 46.582,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 268.1,
      "type": "observed"
    },
    {
      "date": "2026-06-10",
      "daily_dd_base4c": 7.85,
      "daily_dd_base43f": 5.739,
      "daily_dd": 7.85,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 54.432,
      "cumulative_dd_base43f": 37.628,
      "cumulative_dd": 54.432,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 262.4,
      "type": "observed"
    },
    {
      "date": "2026-06-11",
      "daily_dd_base4c": 6.061,
      "daily_dd_base43f": 4.026,
      "daily_dd": 6.061,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 60.493,
      "cumulative_dd_base43f": 41.654,
      "cumulative_dd": 60.493,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 258.3,
      "type": "observed"
    },
    {
      "date": "2026-06-12",
      "daily_dd_base4c": 2.358,
      "daily_dd_base43f": 1.318,
      "daily_dd": 2.358,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 62.851,
      "cumulative_dd_base43f": 42.972,
      "cumulative_dd": 62.851,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 257.0,
      "type": "observed"
    },
    {
      "date": "2026-06-13",
      "daily_dd_base4c": 3.994,
      "daily_dd_base43f": 2.486,
      "daily_dd": 3.994,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 66.845,
      "cumulative_dd_base43f": 45.458,
      "cumulative_dd": 66.845,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 254.5,
      "type": "observed"
    },
    {
      "date": "2026-06-14",
      "daily_dd_base4c": 6.435,
      "daily_dd_base43f": 4.367,
      "daily_dd": 6.435,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 73.28,
      "cumulative_dd_base43f": 49.825,
      "cumulative_dd": 73.28,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 250.2,
      "type": "observed"
    },
    {
      "date": "2026-06-15",
      "daily_dd_base4c": 8.115,
      "daily_dd_base43f": 6.063,
      "daily_dd": 8.115,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 81.395,
      "cumulative_dd_base43f": 55.888,
      "cumulative_dd": 81.395,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 244.1,
      "type": "observed"
    },
    {
      "date": "2026-06-16",
      "daily_dd_base4c": 6.313,
      "daily_dd_base43f": 4.202,
      "daily_dd": 6.313,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 87.708,
      "cumulative_dd_base43f": 60.09,
      "cumulative_dd": 87.708,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 239.9,
      "type": "observed"
    },
    {
      "date": "2026-06-17",
      "daily_dd_base4c": 4.472,
      "daily_dd_base43f": 2.361,
      "daily_dd": 4.472,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 92.18,
      "cumulative_dd_base43f": 62.451,
      "cumulative_dd": 92.18,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 237.5,
      "type": "observed"
    },
    {
      "date": "2026-06-18",
      "daily_dd_base4c": 8.814,
      "daily_dd_base43f": 6.703,
      "daily_dd": 8.814,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 100.994,
      "cumulative_dd_base43f": 69.154,
      "cumulative_dd": 100.994,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 230.8,
      "type": "observed"
    },
    {
      "date": "2026-06-19",
      "daily_dd_base4c": 5.866,
      "daily_dd_base43f": 3.755,
      "daily_dd": 5.866,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 106.86,
      "cumulative_dd_base43f": 72.909,
      "cumulative_dd": 106.86,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 227.1,
      "type": "observed"
    },
    {
      "date": "2026-06-20",
      "daily_dd_base4c": 5.348,
      "daily_dd_base43f": 3.237,
      "daily_dd": 5.348,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 112.208,
      "cumulative_dd_base43f": 76.146,
      "cumulative_dd": 112.208,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 223.9,
      "type": "observed"
    },
    {
      "date": "2026-06-21",
      "daily_dd_base4c": 5.44,
      "daily_dd_base43f": 3.329,
      "daily_dd": 5.44,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 117.648,
      "cumulative_dd_base43f": 79.475,
      "cumulative_dd": 117.648,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 220.5,
      "type": "observed"
    },
    {
      "date": "2026-06-22",
      "daily_dd_base4c": 7.985,
      "daily_dd_base43f": 5.874,
      "daily_dd": 7.985,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 125.633,
      "cumulative_dd_base43f": 85.349,
      "cumulative_dd": 125.633,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 214.7,
      "type": "observed"
    },
    {
      "date": "2026-06-23",
      "daily_dd_base4c": 11.232,
      "daily_dd_base43f": 9.195,
      "daily_dd": 11.232,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 136.865,
      "cumulative_dd_base43f": 94.544,
      "cumulative_dd": 136.865,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 205.5,
      "type": "observed"
    },
    {
      "date": "2026-06-24",
      "daily_dd_base4c": 6.252,
      "daily_dd_base43f": 4.141,
      "daily_dd": 6.252,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 143.117,
      "cumulative_dd_base43f": 98.685,
      "cumulative_dd": 143.117,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 201.3,
      "type": "observed"
    },
    {
      "date": "2026-06-25",
      "daily_dd_base4c": 6.645,
      "daily_dd_base43f": 4.534,
      "daily_dd": 6.645,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 149.762,
      "cumulative_dd_base43f": 103.219,
      "cumulative_dd": 149.762,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 196.8,
      "type": "observed"
    },
    {
      "date": "2026-06-26",
      "daily_dd_base4c": 6.967,
      "daily_dd_base43f": 4.856,
      "daily_dd": 6.967,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 156.729,
      "cumulative_dd_base43f": 108.075,
      "cumulative_dd": 156.729,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 191.9,
      "type": "observed"
    },
    {
      "date": "2026-06-27",
      "daily_dd_base4c": 7.123,
      "daily_dd_base43f": 5.012,
      "daily_dd": 7.123,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 163.852,
      "cumulative_dd_base43f": 113.087,
      "cumulative_dd": 163.852,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 186.9,
      "type": "observed"
    },
    {
      "date": "2026-06-28",
      "daily_dd_base4c": 7.378,
      "daily_dd_base43f": 5.267,
      "daily_dd": 7.378,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 171.23,
      "cumulative_dd_base43f": 118.354,
      "cumulative_dd": 171.23,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 181.6,
      "type": "observed"
    },
    {
      "date": "2026-06-29",
      "daily_dd_base4c": 7.654,
      "daily_dd_base43f": 5.543,
      "daily_dd": 7.654,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 178.884,
      "cumulative_dd_base43f": 123.897,
      "cumulative_dd": 178.884,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 176.1,
      "type": "observed"
    },
    {
      "date": "2026-06-30",
      "daily_dd_base4c": 7.607,
      "daily_dd_base43f": 5.497,
      "daily_dd": 7.607,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 186.491,
      "cumulative_dd_base43f": 129.394,
      "cumulative_dd": 186.491,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 170.6,
      "type": "observed"
    },
    {
      "date": "2026-07-01",
      "daily_dd_base4c": 7.09,
      "daily_dd_base43f": 4.979,
      "daily_dd": 7.09,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 193.581,
      "cumulative_dd_base43f": 134.373,
      "cumulative_dd": 193.581,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 165.6,
      "type": "observed"
    },
    {
      "date": "2026-07-02",
      "daily_dd_base4c": 7.21,
      "daily_dd_base43f": 5.099,
      "daily_dd": 7.21,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 200.791,
      "cumulative_dd_base43f": 139.472,
      "cumulative_dd": 200.791,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 160.5,
      "type": "observed"
    }
  ],
  "data_quality": {
    "status": "warning",
    "season_start_date": "2026-03-01",
    "first_weather_date_used": "2026-03-01",
    "latest_weather_date": "2026-07-02",
    "seasonal_weather_coverage_complete": true,
    "seasonal_hourly_records": 2976,
    "usable_temperature_records": 768,
    "missing_temperature_records": 2208,
    "backfilled_temperature_records": 768,
    "temperature_gapfill_method_tally": {
      "exact_hour_spatial_idw": 600,
      "target_same_hour_recent_mean": 168
    },
    "notes": [
      "Delia degree-day accumulation starts on March 1: 2026-03-01.",
      "Spring emergence track uses base 4.0\u00b0C.",
      "Generation-stage track uses base 43\u00b0F / 6.111\u00b0C.",
      "Hourly degree-days are calculated as max(temp_c - base_temp_c, 0) / 24 and summed by day.",
      "Backfilled or estimated temperature values are included in DD accumulation but flagged in timeline and data quality.",
      "2208 seasonal hourly record(s) still lack usable temperature and were excluded from DD accumulation.",
      "768 seasonal hourly temperature value(s) were backfilled or estimated and are flagged."
    ],
    "days_with_backfilled_temperature": 32,
    "seasonal_weather": {
      "status": "ok",
      "download_status": "ok",
      "download_error": null,
      "source_url": "https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8400301_2026_P1H.csv",
      "season_start_date": "2026-03-01",
      "first_record_date": "2026-03-01",
      "last_record_date": "2026-07-02",
      "seasonal_records_downloaded": 2976,
      "current_records_merged": 720,
      "merged_records": 2976,
      "coverage_complete_from_march_1": true,
      "notes": [
        "Seasonal weather is used for Delia degree-day accumulation.",
        "Current weather records are merged by normalized hour key as fallback/refresh records.",
        "Seasonal ECCC records are preferred over overlapping current records.",
        "Temperature gapfill is applied later by network_gapfill.py.",
        "If coverage_complete_from_march_1 is false, Delia seasonal DD remains incomplete."
      ]
    },
    "temperature_gapfill": {
      "station_id": "badger_aut",
      "status": "ok",
      "model_scope": "delia",
      "filled_temp_hours": 768,
      "visited_missing_temp_rows": 2976,
      "unparseable_missing_temp_rows": 0,
      "remaining_missing_temp_after_backfill": 2208,
      "method": "tiered_temperature_gapfill",
      "method_order": [
        "observed_target_temp",
        "exact_hour_spatial_idw",
        "target_same_hour_recent_mean",
        "donor_same_hour_recent_idw"
      ],
      "method_tally": {
        "exact_hour_spatial_idw": 600,
        "target_same_hour_recent_mean": 168,
        "donor_same_hour_recent_idw": 0
      },
      "max_distance_km": 250,
      "max_donors": 3,
      "bias_lookback_hours": 168,
      "temporal_lookback_days": 7,
      "idw_power": 2,
      "target_diagnostics": {
        "record_count": 2976,
        "hour_map_count": 2976,
        "parse_failures": 0,
        "usable_temp_records": 0,
        "first_hour": "2026-03-01T00",
        "last_hour": "2026-07-02T23"
      },
      "donor_station_ids_loaded_once": [
        "cormack_rcs",
        "deerlake",
        "terra_nova_nat_park_cs",
        "winterland_branch_hill"
      ],
      "donor_diagnostics": {
        "cormack_rcs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 720,
          "matching_target_missing_hours_with_temp": 600
        },
        "deerlake": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 551,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 720,
          "matching_target_missing_hours_with_temp": 551
        },
        "terra_nova_nat_park_cs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 720,
          "matching_target_missing_hours_with_temp": 600
        },
        "winterland_branch_hill": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 720,
          "matching_target_missing_hours_with_temp": 600
        }
      },
      "examples": [
        {
          "datetime": "2026-06-01T00:00:00",
          "filled_temp_c": 0.18,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": -0.5,
              "bias_c": 0.0,
              "adjusted_temp_c": -0.5,
              "source_datetime": "2026-06-01T00:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 0.7,
              "bias_c": 0.0,
              "adjusted_temp_c": 0.7,
              "source_datetime": "2026-06-01T00:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 0.7,
              "bias_c": 0.0,
              "adjusted_temp_c": 0.7,
              "source_datetime": "2026-06-01T00:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T01:00:00",
          "filled_temp_c": -0.37,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": -1.4,
              "bias_c": 0.68,
              "adjusted_temp_c": -0.72,
              "source_datetime": "2026-06-01T01:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 0.0,
              "bias_c": -0.52,
              "adjusted_temp_c": -0.52,
              "source_datetime": "2026-06-01T01:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 1.4,
              "bias_c": -0.52,
              "adjusted_temp_c": 0.88,
              "source_datetime": "2026-06-01T01:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T02:00:00",
          "filled_temp_c": -0.6,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": -2.0,
              "bias_c": 0.855,
              "adjusted_temp_c": -1.145,
              "source_datetime": "2026-06-01T02:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": -0.1,
              "bias_c": -0.445,
              "adjusted_temp_c": -0.545,
              "source_datetime": "2026-06-01T02:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 1.8,
              "bias_c": -1.145,
              "adjusted_temp_c": 0.655,
              "source_datetime": "2026-06-01T02:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T03:00:00",
          "filled_temp_c": -0.73,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": -2.0,
              "bias_c": 1.037,
              "adjusted_temp_c": -0.963,
              "source_datetime": "2026-06-01T03:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": -0.5,
              "bias_c": -0.463,
              "adjusted_temp_c": -0.963,
              "source_datetime": "2026-06-01T03:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 2.0,
              "bias_c": -1.563,
              "adjusted_temp_c": 0.437,
              "source_datetime": "2026-06-01T03:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T04:00:00",
          "filled_temp_c": -1.11,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": -2.6,
              "bias_c": 1.095,
              "adjusted_temp_c": -1.505,
              "source_datetime": "2026-06-01T04:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": -0.8,
              "bias_c": -0.405,
              "adjusted_temp_c": -1.205,
              "source_datetime": "2026-06-01T04:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 2.0,
              "bias_c": -1.855,
              "adjusted_temp_c": 0.145,
              "source_datetime": "2026-06-01T04:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T05:00:00",
          "filled_temp_c": 0.17,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": -1.1,
              "bias_c": 1.174,
              "adjusted_temp_c": 0.074,
              "source_datetime": "2026-06-01T05:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 0.7,
              "bias_c": -0.386,
              "adjusted_temp_c": 0.314,
              "source_datetime": "2026-06-01T05:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 2.2,
              "bias_c": -2.106,
              "adjusted_temp_c": 0.094,
              "source_datetime": "2026-06-01T05:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T06:00:00",
          "filled_temp_c": 2.36,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 2.4,
              "bias_c": 1.19,
              "adjusted_temp_c": 3.59,
              "source_datetime": "2026-06-01T06:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 2.1,
              "bias_c": -0.41,
              "adjusted_temp_c": 1.69,
              "source_datetime": "2026-06-01T06:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 2.9,
              "bias_c": -2.093,
              "adjusted_temp_c": 0.807,
              "source_datetime": "2026-06-01T06:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T07:00:00",
          "filled_temp_c": 3.93,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 4.5,
              "bias_c": 1.014,
              "adjusted_temp_c": 5.514,
              "source_datetime": "2026-06-01T07:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 3.5,
              "bias_c": -0.314,
              "adjusted_temp_c": 3.186,
              "source_datetime": "2026-06-01T07:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 3.5,
              "bias_c": -1.871,
              "adjusted_temp_c": 1.629,
              "source_datetime": "2026-06-01T07:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T08:00:00",
          "filled_temp_c": 5.27,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 6.2,
              "bias_c": 0.816,
              "adjusted_temp_c": 7.016,
              "source_datetime": "2026-06-01T08:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 4.5,
              "bias_c": -0.221,
              "adjusted_temp_c": 4.279,
              "source_datetime": "2026-06-01T08:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 4.7,
              "bias_c": -1.584,
              "adjusted_temp_c": 3.116,
              "source_datetime": "2026-06-01T08:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T09:00:00",
          "filled_temp_c": 5.15,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 6.2,
              "bias_c": 0.622,
              "adjusted_temp_c": 6.822,
              "source_datetime": "2026-06-01T09:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 3.9,
              "bias_c": -0.111,
              "adjusted_temp_c": 3.789,
              "source_datetime": "2026-06-01T09:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 5.4,
              "bias_c": -1.344,
              "adjusted_temp_c": 4.056,
              "source_datetime": "2026-06-01T09:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T10:00:00",
          "filled_temp_c": 7.69,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 8.6,
              "bias_c": 0.455,
              "adjusted_temp_c": 9.055,
              "source_datetime": "2026-06-01T10:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 7.0,
              "bias_c": 0.025,
              "adjusted_temp_c": 7.025,
              "source_datetime": "2026-06-01T10:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 7.0,
              "bias_c": -1.235,
              "adjusted_temp_c": 5.765,
              "source_datetime": "2026-06-01T10:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T11:00:00",
          "filled_temp_c": 7.88,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 8.2,
              "bias_c": 0.331,
              "adjusted_temp_c": 8.531,
              "source_datetime": "2026-06-01T11:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 8.0,
              "bias_c": 0.085,
              "adjusted_temp_c": 8.085,
              "source_datetime": "2026-06-01T11:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 6.8,
              "bias_c": -1.06,
              "adjusted_temp_c": 5.74,
              "source_datetime": "2026-06-01T11:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T12:00:00",
          "filled_temp_c": 8.13,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 9.5,
              "bias_c": 0.277,
              "adjusted_temp_c": 9.777,
              "source_datetime": "2026-06-01T12:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 7.3,
              "bias_c": 0.068,
              "adjusted_temp_c": 7.368,
              "source_datetime": "2026-06-01T12:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 6.6,
              "bias_c": -0.882,
              "adjusted_temp_c": 5.718,
              "source_datetime": "2026-06-01T12:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T13:00:00",
          "filled_temp_c": 8.0,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 9.4,
              "bias_c": 0.15,
              "adjusted_temp_c": 9.55,
              "source_datetime": "2026-06-01T13:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 7.2,
              "bias_c": 0.127,
              "adjusted_temp_c": 7.327,
              "source_datetime": "2026-06-01T13:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 6.3,
              "bias_c": -0.696,
              "adjusted_temp_c": 5.604,
              "source_datetime": "2026-06-01T13:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T14:00:00",
          "filled_temp_c": 7.99,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 9.4,
              "bias_c": 0.039,
              "adjusted_temp_c": 9.439,
              "source_datetime": "2026-06-01T14:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 7.4,
              "bias_c": 0.175,
              "adjusted_temp_c": 7.575,
              "source_datetime": "2026-06-01T14:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 5.8,
              "bias_c": -0.525,
              "adjusted_temp_c": 5.275,
              "source_datetime": "2026-06-01T14:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T15:00:00",
          "filled_temp_c": 7.6,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 9.1,
              "bias_c": -0.057,
              "adjusted_temp_c": 9.043,
              "source_datetime": "2026-06-01T15:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 7.0,
              "bias_c": 0.203,
              "adjusted_temp_c": 7.203,
              "source_datetime": "2026-06-01T15:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 5.2,
              "bias_c": -0.344,
              "adjusted_temp_c": 4.856,
              "source_datetime": "2026-06-01T15:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T16:00:00",
          "filled_temp_c": 6.85,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 8.1,
              "bias_c": -0.147,
              "adjusted_temp_c": 7.952,
              "source_datetime": "2026-06-01T16:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 6.2,
              "bias_c": 0.228,
              "adjusted_temp_c": 6.428,
              "source_datetime": "2026-06-01T16:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 5.2,
              "bias_c": -0.172,
              "adjusted_temp_c": 5.027,
              "source_datetime": "2026-06-01T16:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T17:00:00",
          "filled_temp_c": 6.01,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 7.0,
              "bias_c": -0.212,
              "adjusted_temp_c": 6.788,
              "source_datetime": "2026-06-01T17:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 5.5,
              "bias_c": 0.252,
              "adjusted_temp_c": 5.752,
              "source_datetime": "2026-06-01T17:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 4.7,
              "bias_c": -0.065,
              "adjusted_temp_c": 4.635,
              "source_datetime": "2026-06-01T17:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T18:00:00",
          "filled_temp_c": 4.97,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 5.9,
              "bias_c": -0.256,
              "adjusted_temp_c": 5.644,
              "source_datetime": "2026-06-01T18:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 4.2,
              "bias_c": 0.267,
              "adjusted_temp_c": 4.467,
              "source_datetime": "2026-06-01T18:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 4.4,
              "bias_c": 0.011,
              "adjusted_temp_c": 4.411,
              "source_datetime": "2026-06-01T18:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T19:00:00",
          "filled_temp_c": 4.26,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "deerlake",
              "donor_name": "Deer Lake A",
              "distance_km": 100.091,
              "raw_temp_c": 5.1,
              "bias_c": -0.291,
              "adjusted_temp_c": 4.809,
              "source_datetime": "2026-06-01T19:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 104.272,
              "raw_temp_c": 3.6,
              "bias_c": 0.293,
              "adjusted_temp_c": 3.893,
              "source_datetime": "2026-06-01T19:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "terra_nova_nat_park_cs",
              "donor_name": "Terra Nova Nat Park CS",
              "distance_km": 159.975,
              "raw_temp_c": 3.7,
              "bias_c": 0.041,
              "adjusted_temp_c": 3.741,
              "source_datetime": "2026-06-01T19:30",
              "method": "exact_hour_spatial"
            }
          ]
        }
      ],
      "not_filled_examples": [
        {
          "datetime": "2026-03-01T00:00:00",
          "hour_key": "2026-03-01T00",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T01:00:00",
          "hour_key": "2026-03-01T01",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T02:00:00",
          "hour_key": "2026-03-01T02",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T03:00:00",
          "hour_key": "2026-03-01T03",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T04:00:00",
          "hour_key": "2026-03-01T04",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T05:00:00",
          "hour_key": "2026-03-01T05",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T06:00:00",
          "hour_key": "2026-03-01T06",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T07:00:00",
          "hour_key": "2026-03-01T07",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T08:00:00",
          "hour_key": "2026-03-01T08",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T09:00:00",
          "hour_key": "2026-03-01T09",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T10:00:00",
          "hour_key": "2026-03-01T10",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T11:00:00",
          "hour_key": "2026-03-01T11",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T12:00:00",
          "hour_key": "2026-03-01T12",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T13:00:00",
          "hour_key": "2026-03-01T13",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T14:00:00",
          "hour_key": "2026-03-01T14",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T15:00:00",
          "hour_key": "2026-03-01T15",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T16:00:00",
          "hour_key": "2026-03-01T16",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T17:00:00",
          "hour_key": "2026-03-01T17",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T18:00:00",
          "hour_key": "2026-03-01T18",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T19:00:00",
          "hour_key": "2026-03-01T19",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        }
      ],
      "notes": [
        "Only temp_c was backfilled.",
        "Every filled hourly value is flagged with quality_flags and a gapfill metadata object.",
        "RH, dew point, precipitation amount, wind, weather text, and wetness inputs were not filled.",
        "Exact-hour spatial gapfill is preferred. If all nearby stations are also missing for the same hour, a same-hour recent temperature estimate is used and explicitly flagged.",
        "Temporal estimates should be interpreted as operational imputation for temperature-based model continuity, not as observed weather."
      ]
    },
    "temperature_gapfill_note": "Missing temp_c values are backfilled as standard using tiered temperature-only gapfill. Backfilled or estimated temperature hours are flagged and graphed separately."
  },
  "site_or_station_id": "springdale",
  "site_or_station_name": "Springdale",
  "site_or_station_type": "production_site",
  "weather_station_id": "badger_aut",
  "weather_station_name": "Badger (AUT)",
  "weather_station_distance_km": 59.2,
  "weather_station_selection": {
    "status": "ok",
    "method": "nearest_eligible",
    "model": "delia",
    "selected_station_id": "badger_aut",
    "selected_station_name": "Badger (AUT)",
    "distance_km": 59.2,
    "candidate_stations": [
      {
        "station_id": "badger_aut",
        "name": "Badger (AUT)",
        "distance_km": 59.2,
        "eligible": true,
        "reasons": []
      },
      {
        "station_id": "cormack_rcs",
        "name": "Cormack RCS",
        "distance_km": 98.2,
        "eligible": true,
        "reasons": []
      },
      {
        "station_id": "deerlake",
        "name": "Deer Lake A",
        "distance_km": 101.3,
        "eligible": true,
        "reasons": []
      },
      {
        "station_id": "gander",
        "name": "Gander Intl A",
        "distance_km": 125.3,
        "eligible": false,
        "reasons": [
          "update_not_enabled",
          "model_not_supported"
        ]
      },
      {
        "station_id": "terra_nova_nat_park_cs",
        "name": "Terra Nova Nat Park CS",
        "distance_km": 184.9,
        "eligible": false,
        "reasons": [
          "outside_max_distance"
        ]
      },
      {
        "station_id": "winterland_branch_hill",
        "name": "Winterland Branch Hill",
        "distance_km": 268.3,
        "eligible": false,
        "reasons": [
          "outside_max_distance"
        ]
      },
      {
        "station_id": "stjohns_area",
        "name": "St. John's Area",
        "distance_km": 327.2,
        "eligible": false,
        "reasons": [
          "outside_max_distance",
          "update_not_enabled",
          "model_not_supported"
        ]
      }
    ]
  },
  "selected_model": "delia",
  "production_site": {
    "id": "springdale",
    "name": "Springdale",
    "type": "production_site",
    "province": "NL",
    "lat": 49.499,
    "lon": -56.064,
    "enabled": true,
    "models_supported": [
      "delia",
      "blight"
    ],
    "weather_station_selection": {
      "method": "nearest_eligible",
      "max_distance_km": 175,
      "require_enabled": true,
      "require_update_enabled": true,
      "require_model_supported": true
    },
    "forecast_station_selection": {
      "method": "use_selected_weather_station"
    },
    "notes": "Production site of concern. Weather station is selected automatically from the nearest eligible station with usable model support. Temperature gaps are backfilled from nearby eligible stations and flagged. RH, dew point, and precipitation are not fabricated."
  },
  "field_observations": [
    {
      "id": "springdale_delia_confirmed_2026_06_29",
      "model": "delia",
      "date": "2026-06-29",
      "location": "Springdale",
      "site_id": "springdale",
      "station_proxy": "badger_aut",
      "observation_type": "larva_root_damage",
      "species": "Delia radicum",
      "common_name": "Cabbage root maggot",
      "confirmed": true,
      "severity": "confirmed_larval_feeding",
      "plant_stage": "transplant",
      "transplants_recently_introduced": true,
      "transplant_origin_risk": "suspected_unconfirmed",
      "notes": "Plant pulled June 29; damaged plug roots/chewed stem observed; cabbage root maggot larva seen in chewed stem/root zone before retreating. Delia radicum adults were also observed on traps in Springdale the prior week.",
      "interpretation": "Confirmed active infestation/root damage. Degree-day model should be interpreted as timing support, not absence/presence confirmation."
    }
  ],
  "field_observation_override": {
    "active": true,
    "model": "delia",
    "site_id": "springdale",
    "date": "2026-06-29",
    "observation_type": "larva_root_damage",
    "severity": "confirmed_larval_feeding",
    "confirmed": true,
    "station_proxy": "badger_aut",
    "summary": "Confirmed active Delia infestation/root damage in Springdale.",
    "warnings": [
      "Confirmed active Delia infestation/root damage has been recorded for this production site.",
      "The degree-day model should be interpreted as timing support, not as absence/presence confirmation.",
      "Management interpretation should prioritize the confirmed field finding, crop stage, transplant history, scouting, and label guidance."
    ],
    "observation": {
      "id": "springdale_delia_confirmed_2026_06_29",
      "model": "delia",
      "date": "2026-06-29",
      "location": "Springdale",
      "site_id": "springdale",
      "station_proxy": "badger_aut",
      "observation_type": "larva_root_damage",
      "species": "Delia radicum",
      "common_name": "Cabbage root maggot",
      "confirmed": true,
      "severity": "confirmed_larval_feeding",
      "plant_stage": "transplant",
      "transplants_recently_introduced": true,
      "transplant_origin_risk": "suspected_unconfirmed",
      "notes": "Plant pulled June 29; damaged plug roots/chewed stem observed; cabbage root maggot larva seen in chewed stem/root zone before retreating. Delia radicum adults were also observed on traps in Springdale the prior week.",
      "interpretation": "Confirmed active infestation/root damage. Degree-day model should be interpreted as timing support, not absence/presence confirmation."
    }
  },
  "forecast": {
    "status": "available",
    "record_count": 24,
    "start": "2026-07-03T14:00",
    "end": "2026-07-04T13:00",
    "model": "delia",
    "forecast_type": "temperature_dd_projection",
    "outlook": "Forecast temperatures project the next Delia threshold (first_generation_peak at 220 DD) around 2026-07-04.",
    "next_threshold": {
      "name": "first_generation_peak",
      "dd": 220
    },
    "projected_next_threshold_date": "2026-07-04",
    "projected_dd_added": 29.7,
    "projected_cumulative_dd_end": 230.49,
    "timeline": [
      {
        "date": "2026-07-03",
        "type": "forecast",
        "forecast_daily_dd": 16.6,
        "forecast_hourly_dd_experimental": 7.08,
        "projected_cumulative_dd": 217.39,
        "tmin_c": 18.0,
        "tmax_c": 24.0,
        "valid_hour_count": 10
      },
      {
        "date": "2026-07-04",
        "type": "forecast",
        "forecast_daily_dd": 13.1,
        "forecast_hourly_dd_experimental": 7.27,
        "projected_cumulative_dd": 230.49,
        "tmin_c": 15.0,
        "tmax_c": 20.0,
        "valid_hour_count": 14
      }
    ]
  }
}
```


==========================================================================================
## FILE: data/models/springdale/blight.json
==========================================================================================

```json
{
  "model": "blight",
  "model_version": "interim_blight_v2_wetness_decay",
  "common_name": "Potato late blight",
  "station_id": "springdale",
  "method": "Smith Period plus RH/precipitation/dewpoint wetness proxy with risk decay",
  "status": "high",
  "risk": "high",
  "current_risk_index": 70,
  "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
  "data_quality": {
    "status": "warning",
    "skipped_weather_rows": 120,
    "notes": [
      "This is an interim potato late blight model pending local validation.",
      "Wetness is estimated from RH, precipitation, dewpoint spread, and weather text where available.",
      "Risk index may decline after dry/unfavourable days; it is not a fungicide recommendation by itself.",
      "Use field scouting, crop susceptibility, local disease presence, and label guidance before management action.",
      "Temperature-only network/temporal gapfill was applied where temp_c was missing.",
      "RH, dew point, precipitation amount, weather text, and wetness inputs were not backfilled or fabricated.",
      "If RH or other moisture inputs are missing, late blight risk may remain incomplete for those hours/days.",
      "HRDPS blight forecast attached. Forecast threat is weather-favourability guidance, not disease confirmation.",
      "Humidex is not used as a direct blight predictor; HRDPS RH/dew point/precipitation/temperature/wind fields are preferred.",
      "HRDPS blight forecast attached. Forecast threat is weather-favourability guidance, not disease confirmation.",
      "HRDPS RH/dew point/precipitation/temperature/wind fields are used for late blight forecast context."
    ],
    "days_with_backfilled_temperature": 0,
    "temperature_gapfill": {
      "station_id": "badger_aut",
      "status": "ok",
      "model_scope": "blight",
      "filled_temp_hours": 120,
      "visited_missing_temp_rows": 120,
      "unparseable_missing_temp_rows": 0,
      "remaining_missing_temp_after_backfill": 0,
      "method": "tiered_temperature_gapfill",
      "method_order": [
        "observed_target_temp",
        "exact_hour_spatial_idw",
        "target_same_hour_recent_mean",
        "donor_same_hour_recent_idw"
      ],
      "method_tally": {
        "exact_hour_spatial_idw": 0,
        "target_same_hour_recent_mean": 120,
        "donor_same_hour_recent_idw": 0
      },
      "max_distance_km": 250,
      "max_donors": 3,
      "bias_lookback_hours": 168,
      "temporal_lookback_days": 7,
      "idw_power": 2,
      "target_diagnostics": {
        "record_count": 720,
        "hour_map_count": 720,
        "parse_failures": 0,
        "usable_temp_records": 600,
        "first_hour": "2026-06-01T00",
        "last_hour": "2026-06-30T23"
      },
      "donor_station_ids_loaded_once": [
        "cormack_rcs",
        "deerlake",
        "terra_nova_nat_park_cs",
        "winterland_branch_hill"
      ],
      "donor_diagnostics": {
        "cormack_rcs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "deerlake": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 551,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "terra_nova_nat_park_cs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "winterland_branch_hill": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        }
      },
      "examples": [
        {
          "datetime": "2026-06-26T00:30",
          "filled_temp_c": 8.49,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.486,
              "raw_temp_c": 8.486,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T00:00:00",
                  "temp_c": 8.9
                },
                {
                  "datetime": "2026-06-24T00:00:00",
                  "temp_c": 11.5
                },
                {
                  "datetime": "2026-06-23T00:00:00",
                  "temp_c": 4.7
                },
                {
                  "datetime": "2026-06-22T00:00:00",
                  "temp_c": 5.8
                },
                {
                  "datetime": "2026-06-21T00:00:00",
                  "temp_c": 8.0
                },
                {
                  "datetime": "2026-06-20T00:00:00",
                  "temp_c": 11.5
                },
                {
                  "datetime": "2026-06-19T00:00:00",
                  "temp_c": 9.0
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T01:30",
          "filled_temp_c": 7.97,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.971,
              "raw_temp_c": 7.971,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T01:00:00",
                  "temp_c": 8.6
                },
                {
                  "datetime": "2026-06-24T01:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-23T01:00:00",
                  "temp_c": 3.6
                },
                {
                  "datetime": "2026-06-22T01:00:00",
                  "temp_c": 5.6
                },
                {
                  "datetime": "2026-06-21T01:00:00",
                  "temp_c": 7.4
                },
                {
                  "datetime": "2026-06-20T01:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-19T01:00:00",
                  "temp_c": 8.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T02:30",
          "filled_temp_c": 7.39,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.386,
              "raw_temp_c": 7.386,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T02:00:00",
                  "temp_c": 8.5
                },
                {
                  "datetime": "2026-06-24T02:00:00",
                  "temp_c": 10.8
                },
                {
                  "datetime": "2026-06-23T02:00:00",
                  "temp_c": 2.4
                },
                {
                  "datetime": "2026-06-22T02:00:00",
                  "temp_c": 5.4
                },
                {
                  "datetime": "2026-06-21T02:00:00",
                  "temp_c": 6.9
                },
                {
                  "datetime": "2026-06-20T02:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-19T02:00:00",
                  "temp_c": 6.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T03:30",
          "filled_temp_c": 7.2,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.2,
              "raw_temp_c": 7.2,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T03:00:00",
                  "temp_c": 8.1
                },
                {
                  "datetime": "2026-06-24T03:00:00",
                  "temp_c": 10.2
                },
                {
                  "datetime": "2026-06-23T03:00:00",
                  "temp_c": 2.1
                },
                {
                  "datetime": "2026-06-22T03:00:00",
                  "temp_c": 5.4
                },
                {
                  "datetime": "2026-06-21T03:00:00",
                  "temp_c": 6.4
                },
                {
                  "datetime": "2026-06-20T03:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-19T03:00:00",
                  "temp_c": 7.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T04:30",
          "filled_temp_c": 7.17,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.171,
              "raw_temp_c": 7.171,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T04:00:00",
                  "temp_c": 7.8
                },
                {
                  "datetime": "2026-06-24T04:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T04:00:00",
                  "temp_c": 2.3
                },
                {
                  "datetime": "2026-06-22T04:00:00",
                  "temp_c": 5.3
                },
                {
                  "datetime": "2026-06-21T04:00:00",
                  "temp_c": 6.1
                },
                {
                  "datetime": "2026-06-20T04:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-19T04:00:00",
                  "temp_c": 7.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T05:30",
          "filled_temp_c": 7.9,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.9,
              "raw_temp_c": 7.9,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T05:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T05:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T05:00:00",
                  "temp_c": 6.7
                },
                {
                  "datetime": "2026-06-22T05:00:00",
                  "temp_c": 5.2
                },
                {
                  "datetime": "2026-06-21T05:00:00",
                  "temp_c": 6.1
                },
                {
                  "datetime": "2026-06-20T05:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-19T05:00:00",
                  "temp_c": 8.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T06:30",
          "filled_temp_c": 8.71,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.714,
              "raw_temp_c": 8.714,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T06:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-24T06:00:00",
                  "temp_c": 10.2
                },
                {
                  "datetime": "2026-06-23T06:00:00",
                  "temp_c": 10.3
                },
                {
                  "datetime": "2026-06-22T06:00:00",
                  "temp_c": 5.5
                },
                {
                  "datetime": "2026-06-21T06:00:00",
                  "temp_c": 6.5
                },
                {
                  "datetime": "2026-06-20T06:00:00",
                  "temp_c": 11.6
                },
                {
                  "datetime": "2026-06-19T06:00:00",
                  "temp_c": 9.3
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T07:30",
          "filled_temp_c": 9.64,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 9.643,
              "raw_temp_c": 9.643,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T07:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T07:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T07:00:00",
                  "temp_c": 13.0
                },
                {
                  "datetime": "2026-06-22T07:00:00",
                  "temp_c": 6.6
                },
                {
                  "datetime": "2026-06-21T07:00:00",
                  "temp_c": 6.9
                },
                {
                  "datetime": "2026-06-20T07:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-19T07:00:00",
                  "temp_c": 11.4
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T08:30",
          "filled_temp_c": 10.89,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 10.886,
              "raw_temp_c": 10.886,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T08:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-24T08:00:00",
                  "temp_c": 10.7
                },
                {
                  "datetime": "2026-06-23T08:00:00",
                  "temp_c": 16.1
                },
                {
                  "datetime": "2026-06-22T08:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-21T08:00:00",
                  "temp_c": 8.1
                },
                {
                  "datetime": "2026-06-20T08:00:00",
                  "temp_c": 12.4
                },
                {
                  "datetime": "2026-06-19T08:00:00",
                  "temp_c": 13.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T09:30",
          "filled_temp_c": 11.9,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 11.9,
              "raw_temp_c": 11.9,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T09:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T09:00:00",
                  "temp_c": 10.9
                },
                {
                  "datetime": "2026-06-23T09:00:00",
                  "temp_c": 18.1
                },
                {
                  "datetime": "2026-06-22T09:00:00",
                  "temp_c": 9.2
                },
                {
                  "datetime": "2026-06-21T09:00:00",
                  "temp_c": 9.7
                },
                {
                  "datetime": "2026-06-20T09:00:00",
                  "temp_c": 12.9
                },
                {
                  "datetime": "2026-06-19T09:00:00",
                  "temp_c": 14.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T10:30",
          "filled_temp_c": 12.93,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.929,
              "raw_temp_c": 12.929,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T10:00:00",
                  "temp_c": 8.8
                },
                {
                  "datetime": "2026-06-24T10:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-23T10:00:00",
                  "temp_c": 19.8
                },
                {
                  "datetime": "2026-06-22T10:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-21T10:00:00",
                  "temp_c": 10.4
                },
                {
                  "datetime": "2026-06-20T10:00:00",
                  "temp_c": 13.0
                },
                {
                  "datetime": "2026-06-19T10:00:00",
                  "temp_c": 15.4
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T11:30",
          "filled_temp_c": 13.43,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.429,
              "raw_temp_c": 13.429,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T11:00:00",
                  "temp_c": 9.0
                },
                {
                  "datetime": "2026-06-24T11:00:00",
                  "temp_c": 12.2
                },
                {
                  "datetime": "2026-06-23T11:00:00",
                  "temp_c": 20.6
                },
                {
                  "datetime": "2026-06-22T11:00:00",
                  "temp_c": 12.8
                },
                {
                  "datetime": "2026-06-21T11:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-20T11:00:00",
                  "temp_c": 13.8
                },
                {
                  "datetime": "2026-06-19T11:00:00",
                  "temp_c": 13.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T12:30",
          "filled_temp_c": 14.07,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.071,
              "raw_temp_c": 14.071,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T12:00:00",
                  "temp_c": 9.3
                },
                {
                  "datetime": "2026-06-24T12:00:00",
                  "temp_c": 12.3
                },
                {
                  "datetime": "2026-06-23T12:00:00",
                  "temp_c": 21.6
                },
                {
                  "datetime": "2026-06-22T12:00:00",
                  "temp_c": 14.5
                },
                {
                  "datetime": "2026-06-21T12:00:00",
                  "temp_c": 12.8
                },
                {
                  "datetime": "2026-06-20T12:00:00",
                  "temp_c": 14.4
                },
                {
                  "datetime": "2026-06-19T12:00:00",
                  "temp_c": 13.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T13:30",
          "filled_temp_c": 14.59,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.586,
              "raw_temp_c": 14.586,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T13:00:00",
                  "temp_c": 10.5
                },
                {
                  "datetime": "2026-06-24T13:00:00",
                  "temp_c": 12.4
                },
                {
                  "datetime": "2026-06-23T13:00:00",
                  "temp_c": 21.8
                },
                {
                  "datetime": "2026-06-22T13:00:00",
                  "temp_c": 15.8
                },
                {
                  "datetime": "2026-06-21T13:00:00",
                  "temp_c": 13.3
                },
                {
                  "datetime": "2026-06-20T13:00:00",
                  "temp_c": 15.5
                },
                {
                  "datetime": "2026-06-19T13:00:00",
                  "temp_c": 12.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T14:30",
          "filled_temp_c": 14.61,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.614,
              "raw_temp_c": 14.614,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T14:00:00",
                  "temp_c": 10.3
                },
                {
                  "datetime": "2026-06-24T14:00:00",
                  "temp_c": 12.3
                },
                {
                  "datetime": "2026-06-23T14:00:00",
                  "temp_c": 22.9
                },
                {
                  "datetime": "2026-06-22T14:00:00",
                  "temp_c": 16.3
                },
                {
                  "datetime": "2026-06-21T14:00:00",
                  "temp_c": 12.7
                },
                {
                  "datetime": "2026-06-20T14:00:00",
                  "temp_c": 14.9
                },
                {
                  "datetime": "2026-06-19T14:00:00",
                  "temp_c": 12.9
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T15:30",
          "filled_temp_c": 14.6,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.6,
              "raw_temp_c": 14.6,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T15:00:00",
                  "temp_c": 10.5
                },
                {
                  "datetime": "2026-06-24T15:00:00",
                  "temp_c": 12.3
                },
                {
                  "datetime": "2026-06-23T15:00:00",
                  "temp_c": 22.6
                },
                {
                  "datetime": "2026-06-22T15:00:00",
                  "temp_c": 17.9
                },
                {
                  "datetime": "2026-06-21T15:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-20T15:00:00",
                  "temp_c": 14.3
                },
                {
                  "datetime": "2026-06-19T15:00:00",
                  "temp_c": 12.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T16:30",
          "filled_temp_c": 14.0,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.0,
              "raw_temp_c": 14.0,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T16:00:00",
                  "temp_c": 10.9
                },
                {
                  "datetime": "2026-06-24T16:00:00",
                  "temp_c": 12.4
                },
                {
                  "datetime": "2026-06-23T16:00:00",
                  "temp_c": 22.4
                },
                {
                  "datetime": "2026-06-22T16:00:00",
                  "temp_c": 18.7
                },
                {
                  "datetime": "2026-06-21T16:00:00",
                  "temp_c": 9.6
                },
                {
                  "datetime": "2026-06-20T16:00:00",
                  "temp_c": 12.0
                },
                {
                  "datetime": "2026-06-19T16:00:00",
                  "temp_c": 12.0
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T17:30",
          "filled_temp_c": 13.59,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.586,
              "raw_temp_c": 13.586,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T17:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-24T17:00:00",
                  "temp_c": 12.2
                },
                {
                  "datetime": "2026-06-23T17:00:00",
                  "temp_c": 21.6
                },
                {
                  "datetime": "2026-06-22T17:00:00",
                  "temp_c": 19.1
                },
                {
                  "datetime": "2026-06-21T17:00:00",
                  "temp_c": 8.5
                },
                {
                  "datetime": "2026-06-20T17:00:00",
                  "temp_c": 10.6
                },
                {
                  "datetime": "2026-06-19T17:00:00",
                  "temp_c": 12.1
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T18:30",
          "filled_temp_c": 13.01,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.014,
              "raw_temp_c": 13.014,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T18:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-24T18:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-23T18:00:00",
                  "temp_c": 19.9
                },
                {
                  "datetime": "2026-06-22T18:00:00",
                  "temp_c": 18.6
                },
                {
                  "datetime": "2026-06-21T18:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-20T18:00:00",
                  "temp_c": 9.8
                },
                {
                  "datetime": "2026-06-19T18:00:00",
                  "temp_c": 12.1
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T19:30",
          "filled_temp_c": 12.29,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.286,
              "raw_temp_c": 12.286,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T19:00:00",
                  "temp_c": 11.2
                },
                {
                  "datetime": "2026-06-24T19:00:00",
                  "temp_c": 11.4
                },
                {
                  "datetime": "2026-06-23T19:00:00",
                  "temp_c": 18.0
                },
                {
                  "datetime": "2026-06-22T19:00:00",
                  "temp_c": 17.6
                },
                {
                  "datetime": "2026-06-21T19:00:00",
                  "temp_c": 6.4
                },
                {
                  "datetime": "2026-06-20T19:00:00",
                  "temp_c": 9.2
                },
                {
                  "datetime": "2026-06-19T19:00:00",
                  "temp_c": 12.2
                }
              ]
            }
          ]
        }
      ],
      "not_filled_examples": [],
      "notes": [
        "Only temp_c was backfilled.",
        "Every filled hourly value is flagged with quality_flags and a gapfill metadata object.",
        "RH, dew point, precipitation amount, wind, weather text, and wetness inputs were not filled.",
        "Exact-hour spatial gapfill is preferred. If all nearby stations are also missing for the same hour, a same-hour recent temperature estimate is used and explicitly flagged.",
        "Temporal estimates should be interpreted as operational imputation for temperature-based model continuity, not as observed weather."
      ]
    },
    "hrdps_blight_forecast": {
      "status": "available",
      "source": "eccc_hrdps_geomet_wms",
      "forecast_type": "hrdps_moisture_temperature_blight_projection",
      "record_count": 47,
      "generated_at": "2026-07-06T16:21:47Z",
      "reference_time": "2026-07-06T12:00:00Z",
      "forecast_threat_level": "low_not_favourable",
      "highest_risk_score": 0,
      "data_quality": {
        "status": "available",
        "record_count": 47,
        "temp_records": 47,
        "rh_records": 47,
        "dewpoint_records": 47,
        "precip_increment_records": 47,
        "precip_accum_records": 47,
        "wind_records": 47,
        "layer_diagnostics": {
          "temp_c": {
            "status": "selected",
            "layer_name": "HRDPS.CONTINENTAL_TT",
            "layer_title": "HRDPS.CONTINENTAL - Air temperature at 2m above ground [\u00b0C]",
            "dimensions": {
              "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
              "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
            }
          },
          "rh": {
            "status": "selected",
            "layer_name": "HRDPS.CONTINENTAL_HR",
            "layer_title": "HRDPS.CONTINENTAL - Relative humidity at 2m above ground [%]",
            "dimensions": {
              "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
              "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
            }
          },
          "dewpoint_c": {
            "status": "selected",
            "layer_name": "HRDPS.CONTINENTAL_TD",
            "layer_title": "HRDPS.CONTINENTAL - Dew point temperature at 2m above ground [\u00b0C]",
            "dimensions": {
              "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
              "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
            }
          },
          "precip_accum_mm": {
            "status": "selected",
            "layer_name": "HRDPS.CONTINENTAL_PR",
            "layer_title": "HRDPS.CONTINENTAL - Precipitation accumulation [mm]",
            "dimensions": {
              "time": "2026-07-06T13:00:00Z/2026-07-08T12:00:00Z/PT1H",
              "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
            }
          },
          "wind_speed_kmh": {
            "status": "selected",
            "layer_name": "HRDPS.CONTINENTAL_WSPD",
            "layer_title": "HRDPS.CONTINENTAL - Wind speed at 10m above surface [m/s]",
            "dimensions": {
              "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
              "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
            }
          }
        },
        "notes": [
          "HRDPS forecast is intended for late blight weather-favourability projection.",
          "Risk scoring is a prototype Smith/Hutton-style weather favourability screen, not a locally validated DSS.",
          "HRDPS precipitation is handled as accumulated precipitation; hourly precip_mm is derived by differencing consecutive accumulation values."
        ]
      }
    }
  },
  "thresholds": {
    "rh_wet_threshold_percent": 90,
    "dewpoint_spread_wet_c": 1.0,
    "smith_min_temp_c": 10,
    "smith_rh_hours": 11,
    "min_hours_for_day": 18
  },
  "timeline": [
    {
      "date": "2026-06-01",
      "type": "observed",
      "risk": 1,
      "daily_favourability": 1,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -4.1,
      "tavg_c": 2.32,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 6,
      "advisory": "Some wetness/favourability present. Continue monitoring.",
      "risk_index": 1,
      "risk_change": 1,
      "wet_tavg_c": -1.05,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 4,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 4
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-02",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -7.0,
      "tavg_c": 4.95,
      "rh90_hours": 5,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 5,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": -1,
      "wet_tavg_c": -4.52,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 5
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-03",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -1.3,
      "tavg_c": 9.24,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-04",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 4.0,
      "tavg_c": 15.38,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-05",
      "type": "observed",
      "risk": 3,
      "daily_favourability": 3,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -1.7,
      "tavg_c": 6.42,
      "rh90_hours": 10,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 11,
      "advisory": "Extended wet/humid period occurred. Blight risk remains low-watch; continue monitoring.",
      "risk_index": 3,
      "risk_change": 3,
      "wet_tavg_c": 4.82,
      "precip_hours": 5,
      "precip_total_mm": 2.8,
      "dewpoint_wet_hours": 7,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "precip": 5,
        "rh90": 10,
        "dewpoint_spread": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-06",
      "type": "observed",
      "risk": 4,
      "daily_favourability": 1,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -2.2,
      "tavg_c": 11.3,
      "rh90_hours": 7,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 7,
      "advisory": "Some wetness/favourability present. Continue monitoring.",
      "risk_index": 4,
      "risk_change": 1,
      "wet_tavg_c": -0.66,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 7,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 7,
        "dewpoint_spread": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-07",
      "type": "observed",
      "risk": 8,
      "daily_favourability": 4,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.2,
      "tavg_c": 7.38,
      "rh90_hours": 12,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 14,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 8,
      "risk_change": 4,
      "wet_tavg_c": 6.77,
      "precip_hours": 13,
      "precip_total_mm": 22.6,
      "dewpoint_wet_hours": 11,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "precip": 13,
        "rh90": 12,
        "dewpoint_spread": 11
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-08",
      "type": "observed",
      "risk": 13,
      "daily_favourability": 5,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 2.4,
      "tavg_c": 4.83,
      "rh90_hours": 17,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 17,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 13,
      "risk_change": 5,
      "wet_tavg_c": 4.28,
      "precip_hours": 11,
      "precip_total_mm": 15.7,
      "dewpoint_wet_hours": 15,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 17,
        "precip": 11,
        "dewpoint_spread": 15
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-09",
      "type": "observed",
      "risk": 14,
      "daily_favourability": 1,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -0.7,
      "tavg_c": 11.64,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 6,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 14,
      "risk_change": 1,
      "wet_tavg_c": 1.8,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 6,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 6
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-10",
      "type": "observed",
      "risk": 13,
      "daily_favourability": 0,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 0.9,
      "tavg_c": 10.38,
      "rh90_hours": 4,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 5,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 13,
      "risk_change": -1,
      "wet_tavg_c": 3.92,
      "precip_hours": 1,
      "precip_total_mm": 0.4,
      "dewpoint_wet_hours": 1,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 4,
        "dewpoint_spread": 1,
        "precip": 1
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-11",
      "type": "observed",
      "risk": 19,
      "daily_favourability": 6,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.9,
      "tavg_c": 10.65,
      "rh90_hours": 15,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 15,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 19,
      "risk_change": 6,
      "wet_tavg_c": 9.95,
      "precip_hours": 10,
      "precip_total_mm": 5.6,
      "dewpoint_wet_hours": 10,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 15,
        "dewpoint_spread": 10,
        "precip": 10
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-12",
      "type": "observed",
      "risk": 20,
      "daily_favourability": 1,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -1.9,
      "tavg_c": 4.68,
      "rh90_hours": 7,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 7,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 20,
      "risk_change": 1,
      "wet_tavg_c": 1.97,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 6,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 7,
        "dewpoint_spread": 6
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-13",
      "type": "observed",
      "risk": 21,
      "daily_favourability": 1,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -3.8,
      "tavg_c": 5.08,
      "rh90_hours": 8,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 8,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 21,
      "risk_change": 1,
      "wet_tavg_c": -1.19,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 7,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 8,
        "dewpoint_spread": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-14",
      "type": "observed",
      "risk": 22,
      "daily_favourability": 1,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 4.6,
      "tavg_c": 9.94,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 6,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 22,
      "risk_change": 1,
      "wet_tavg_c": 4.97,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 4,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 4
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-15",
      "type": "observed",
      "risk": 21,
      "daily_favourability": 0,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -0.2,
      "tavg_c": 12.58,
      "rh90_hours": 4,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 4,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 21,
      "risk_change": -1,
      "wet_tavg_c": 1.38,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 2,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 4,
        "dewpoint_spread": 2
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-16",
      "type": "observed",
      "risk": 25,
      "daily_favourability": 4,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 8.1,
      "tavg_c": 13.32,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 8,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 25,
      "risk_change": 4,
      "wet_tavg_c": 10.59,
      "precip_hours": 6,
      "precip_total_mm": 6.4,
      "dewpoint_wet_hours": 4,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "precip": 6,
        "dewpoint_spread": 4
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-17",
      "type": "observed",
      "risk": 32,
      "daily_favourability": 7,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 7.6,
      "tavg_c": 10.19,
      "rh90_hours": 17,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 17,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 32,
      "risk_change": 7,
      "wet_tavg_c": 9.42,
      "precip_hours": 6,
      "precip_total_mm": 6.4,
      "dewpoint_wet_hours": 14,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 17,
        "precip": 6,
        "dewpoint_spread": 14
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-18",
      "type": "observed",
      "risk": 35,
      "daily_favourability": 3,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 8.4,
      "tavg_c": 13.83,
      "rh90_hours": 10,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 10,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 35,
      "risk_change": 3,
      "wet_tavg_c": 9.32,
      "precip_hours": 1,
      "precip_total_mm": 0.2,
      "dewpoint_wet_hours": 8,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 10,
        "dewpoint_spread": 8,
        "precip": 1
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-19",
      "type": "observed",
      "risk": 43,
      "daily_favourability": 8,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.6,
      "tavg_c": 11.38,
      "rh90_hours": 20,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 20,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 43,
      "risk_change": 8,
      "wet_tavg_c": 10.89,
      "precip_hours": 12,
      "precip_total_mm": 16.1,
      "dewpoint_wet_hours": 19,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 20,
        "dewpoint_spread": 19,
        "precip": 12
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-20",
      "type": "observed",
      "risk": 51,
      "daily_favourability": 8,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 8.3,
      "tavg_c": 11.56,
      "rh90_hours": 24,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 24,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 51,
      "risk_change": 8,
      "wet_tavg_c": 11.56,
      "precip_hours": 9,
      "precip_total_mm": 13.2,
      "dewpoint_wet_hours": 24,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 24,
        "precip": 9,
        "dewpoint_spread": 24
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-21",
      "type": "observed",
      "risk": 54,
      "daily_favourability": 3,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.8,
      "tavg_c": 8.37,
      "rh90_hours": 15,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 15,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 54,
      "risk_change": 3,
      "wet_tavg_c": 6.68,
      "precip_hours": 1,
      "precip_total_mm": 0.3,
      "dewpoint_wet_hours": 14,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 15,
        "dewpoint_spread": 14,
        "precip": 1
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-22",
      "type": "observed",
      "risk": 56,
      "daily_favourability": 2,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.2,
      "tavg_c": 10.94,
      "rh90_hours": 10,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 10,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 56,
      "risk_change": 2,
      "wet_tavg_c": 5.97,
      "precip_hours": 1,
      "precip_total_mm": 0.4,
      "dewpoint_wet_hours": 7,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 10,
        "precip": 1,
        "dewpoint_spread": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-23",
      "type": "observed",
      "risk": 57,
      "daily_favourability": 1,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 2.1,
      "tavg_c": 14.35,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 6,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 57,
      "risk_change": 1,
      "wet_tavg_c": 3.63,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 5,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 5
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-24",
      "type": "observed",
      "risk": 65,
      "daily_favourability": 8,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 9.3,
      "tavg_c": 11.12,
      "rh90_hours": 21,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 21,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 65,
      "risk_change": 8,
      "wet_tavg_c": 11.12,
      "precip_hours": 21,
      "precip_total_mm": 57.4,
      "dewpoint_wet_hours": 21,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 21,
        "precip": 21,
        "dewpoint_spread": 21
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-25",
      "type": "observed",
      "risk": 70,
      "daily_favourability": 5,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 1.8,
      "tavg_c": 8.37,
      "rh90_hours": 17,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 17,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 70,
      "risk_change": 5,
      "wet_tavg_c": 7.36,
      "precip_hours": 2,
      "precip_total_mm": 0.7,
      "dewpoint_wet_hours": 15,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 17,
        "dewpoint_spread": 15,
        "precip": 2
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    }
  ],
  "site_or_station_id": "springdale",
  "site_or_station_name": "Springdale",
  "site_or_station_type": "production_site",
  "weather_station_id": "badger_aut",
  "weather_station_name": "Badger (AUT)",
  "weather_station_distance_km": 59.2,
  "weather_station_selection": {
    "status": "ok",
    "method": "nearest_eligible",
    "model": "blight",
    "selected_station_id": "badger_aut",
    "selected_station_name": "Badger (AUT)",
    "distance_km": 59.2,
    "candidate_stations": [
      {
        "station_id": "badger_aut",
        "name": "Badger (AUT)",
        "distance_km": 59.2,
        "eligible": true,
        "reasons": []
      },
      {
        "station_id": "cormack_rcs",
        "name": "Cormack RCS",
        "distance_km": 98.2,
        "eligible": true,
        "reasons": []
      },
      {
        "station_id": "deerlake",
        "name": "Deer Lake A",
        "distance_km": 101.3,
        "eligible": true,
        "reasons": []
      },
      {
        "station_id": "gander",
        "name": "Gander Intl A",
        "distance_km": 125.3,
        "eligible": false,
        "reasons": [
          "update_not_enabled",
          "model_not_supported"
        ]
      },
      {
        "station_id": "terra_nova_nat_park_cs",
        "name": "Terra Nova Nat Park CS",
        "distance_km": 184.9,
        "eligible": false,
        "reasons": [
          "outside_max_distance"
        ]
      },
      {
        "station_id": "winterland_branch_hill",
        "name": "Winterland Branch Hill",
        "distance_km": 268.3,
        "eligible": false,
        "reasons": [
          "outside_max_distance"
        ]
      },
      {
        "station_id": "stjohns_area",
        "name": "St. John's Area",
        "distance_km": 327.2,
        "eligible": false,
        "reasons": [
          "outside_max_distance",
          "update_not_enabled",
          "model_not_supported"
        ]
      }
    ]
  },
  "selected_model": "blight",
  "production_site": {
    "id": "springdale",
    "name": "Springdale",
    "type": "production_site",
    "province": "NL",
    "lat": 49.499,
    "lon": -56.064,
    "enabled": true,
    "models_supported": [
      "delia",
      "blight"
    ],
    "weather_station_selection": {
      "method": "nearest_eligible",
      "max_distance_km": 175,
      "require_enabled": true,
      "require_update_enabled": true,
      "require_model_supported": true
    },
    "forecast_station_selection": {
      "method": "use_selected_weather_station"
    },
    "notes": "Production site of concern. Weather station is selected automatically from the nearest eligible station with usable model support. Temperature gaps are backfilled from nearby eligible stations and flagged. RH, dew point, and precipitation are not fabricated."
  },
  "forecast": {
    "status": "available",
    "source": "eccc_hrdps_geomet_wms",
    "forecast_type": "hrdps_moisture_temperature_blight_projection",
    "generated_at": "2026-07-06T16:21:47Z",
    "reference_time": "2026-07-06T12:00:00Z",
    "record_count": 47,
    "start": "2026-07-06T14:00:00",
    "end": "2026-07-08T12:00:00",
    "outlook": "HRDPS forecast does not currently indicate a strong late-blight-favourable period in the forecast window.",
    "outlook_code": "low_not_favourable",
    "highest_risk_score": 0,
    "forecast_threat_level": "low_not_favourable",
    "high_risk_dates": [],
    "watch_dates": [],
    "timeline": [
      {
        "date": "2026-07-06",
        "type": "forecast",
        "forecast_hour_count": 10,
        "valid_temp_hours": 10,
        "valid_rh_hours": 10,
        "valid_precip_hours": 10,
        "rh90_hours": 0,
        "wet_hours_proxy": 0,
        "favourable_hours": 0,
        "precip_total_mm": 0.003,
        "precip_accum_end_mm": 0.003,
        "risk_score": 0,
        "risk_level": "low_not_favourable",
        "tmin_c": 18.12,
        "tmax_c": 20.69,
        "tmean_c": 19.48,
        "smith_period_day": false,
        "two_day_smith_like_period": false
      },
      {
        "date": "2026-07-07",
        "type": "forecast",
        "forecast_hour_count": 24,
        "valid_temp_hours": 24,
        "valid_rh_hours": 24,
        "valid_precip_hours": 24,
        "rh90_hours": 0,
        "wet_hours_proxy": 0,
        "favourable_hours": 0,
        "precip_total_mm": 0.0,
        "precip_accum_end_mm": 0.003,
        "risk_score": 0,
        "risk_level": "low_not_favourable",
        "tmin_c": 12.22,
        "tmax_c": 26.39,
        "tmean_c": 19.24,
        "smith_period_day": false,
        "two_day_smith_like_period": false
      },
      {
        "date": "2026-07-08",
        "type": "forecast",
        "forecast_hour_count": 13,
        "valid_temp_hours": 13,
        "valid_rh_hours": 13,
        "valid_precip_hours": 13,
        "rh90_hours": 0,
        "wet_hours_proxy": 0,
        "favourable_hours": 0,
        "precip_total_mm": 0.0,
        "precip_accum_end_mm": 0.003,
        "risk_score": 0,
        "risk_level": "low_not_favourable",
        "tmin_c": 15.93,
        "tmax_c": 22.28,
        "tmean_c": 18.27,
        "smith_period_day": false,
        "two_day_smith_like_period": false
      }
    ],
    "hourly_records": [
      {
        "datetime": "2026-07-06T14:00:00",
        "forecast_hour": 0,
        "temp_c": 18.9,
        "rh": 59.4,
        "dewpoint_c": 10.83,
        "precip_accum_mm": 0.0,
        "precip_mm": 0.0,
        "wind_speed_kmh": 24.8,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": null,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-06T15:00:00",
        "forecast_hour": 1,
        "temp_c": 20.22,
        "rh": 57.2,
        "dewpoint_c": 11.47,
        "precip_accum_mm": 0.0,
        "precip_mm": 0.0,
        "wind_speed_kmh": 24.6,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.0,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-06T16:00:00",
        "forecast_hour": 2,
        "temp_c": 20.49,
        "rh": 61.3,
        "dewpoint_c": 12.81,
        "precip_accum_mm": 0.002,
        "precip_mm": 0.002,
        "wind_speed_kmh": 19.9,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.0,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-06T17:00:00",
        "forecast_hour": 3,
        "temp_c": 18.54,
        "rh": 60.5,
        "dewpoint_c": 10.76,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.001,
        "wind_speed_kmh": 18.8,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.002,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-06T18:00:00",
        "forecast_hour": 4,
        "temp_c": 18.12,
        "rh": 61.8,
        "dewpoint_c": 10.67,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 13.1,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-06T19:00:00",
        "forecast_hour": 5,
        "temp_c": 20.57,
        "rh": 54.4,
        "dewpoint_c": 11.07,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 12.3,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-06T20:00:00",
        "forecast_hour": 6,
        "temp_c": 20.69,
        "rh": 52.5,
        "dewpoint_c": 10.66,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 7.7,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-06T21:00:00",
        "forecast_hour": 7,
        "temp_c": 19.27,
        "rh": 59.4,
        "dewpoint_c": 11.18,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 6.3,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-06T22:00:00",
        "forecast_hour": 8,
        "temp_c": 18.67,
        "rh": 62.3,
        "dewpoint_c": 11.3,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 1.7,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-06T23:00:00",
        "forecast_hour": 9,
        "temp_c": 19.32,
        "rh": 57.1,
        "dewpoint_c": 10.62,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 7.7,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T00:00:00",
        "forecast_hour": 10,
        "temp_c": 17.47,
        "rh": 63.7,
        "dewpoint_c": 10.51,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 10.7,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T01:00:00",
        "forecast_hour": 11,
        "temp_c": 15.49,
        "rh": 73.0,
        "dewpoint_c": 10.66,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 11.9,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T02:00:00",
        "forecast_hour": 12,
        "temp_c": 14.41,
        "rh": 86.5,
        "dewpoint_c": 12.19,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 10.4,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T03:00:00",
        "forecast_hour": 13,
        "temp_c": 13.47,
        "rh": 89.3,
        "dewpoint_c": 11.73,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 9.7,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T04:00:00",
        "forecast_hour": 14,
        "temp_c": 12.67,
        "rh": 87.6,
        "dewpoint_c": 10.67,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 12.9,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T05:00:00",
        "forecast_hour": 15,
        "temp_c": 12.28,
        "rh": 88.0,
        "dewpoint_c": 10.35,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 15.5,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T06:00:00",
        "forecast_hour": 16,
        "temp_c": 12.22,
        "rh": 89.2,
        "dewpoint_c": 10.49,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 16.3,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T07:00:00",
        "forecast_hour": 17,
        "temp_c": 12.3,
        "rh": 88.4,
        "dewpoint_c": 10.44,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 15.4,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T08:00:00",
        "forecast_hour": 18,
        "temp_c": 12.25,
        "rh": 88.1,
        "dewpoint_c": 10.34,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 16.7,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T09:00:00",
        "forecast_hour": 19,
        "temp_c": 12.95,
        "rh": 83.2,
        "dewpoint_c": 10.19,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 15.1,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T10:00:00",
        "forecast_hour": 20,
        "temp_c": 15.22,
        "rh": 73.1,
        "dewpoint_c": 10.43,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 17.5,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T11:00:00",
        "forecast_hour": 21,
        "temp_c": 17.62,
        "rh": 66.3,
        "dewpoint_c": 11.25,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 18.9,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T12:00:00",
        "forecast_hour": 22,
        "temp_c": 20.0,
        "rh": 60.0,
        "dewpoint_c": 12.0,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 20.0,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T13:00:00",
        "forecast_hour": 23,
        "temp_c": 22.21,
        "rh": 53.5,
        "dewpoint_c": 12.34,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 20.0,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T14:00:00",
        "forecast_hour": 24,
        "temp_c": 23.85,
        "rh": 49.3,
        "dewpoint_c": 12.6,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 20.4,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T15:00:00",
        "forecast_hour": 25,
        "temp_c": 24.93,
        "rh": 47.7,
        "dewpoint_c": 13.05,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 19.1,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T16:00:00",
        "forecast_hour": 26,
        "temp_c": 25.76,
        "rh": 44.2,
        "dewpoint_c": 12.66,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 17.6,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T17:00:00",
        "forecast_hour": 27,
        "temp_c": 26.39,
        "rh": 35.1,
        "dewpoint_c": 9.75,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 18.3,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T18:00:00",
        "forecast_hour": 28,
        "temp_c": 26.17,
        "rh": 35.0,
        "dewpoint_c": 9.52,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 17.1,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T19:00:00",
        "forecast_hour": 29,
        "temp_c": 25.95,
        "rh": 38.0,
        "dewpoint_c": 10.53,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 17.1,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T20:00:00",
        "forecast_hour": 30,
        "temp_c": 25.62,
        "rh": 36.8,
        "dewpoint_c": 9.76,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 16.7,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T21:00:00",
        "forecast_hour": 31,
        "temp_c": 25.15,
        "rh": 35.7,
        "dewpoint_c": 8.9,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 16.3,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T22:00:00",
        "forecast_hour": 32,
        "temp_c": 24.36,
        "rh": 37.5,
        "dewpoint_c": 8.95,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 14.6,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-07T23:00:00",
        "forecast_hour": 33,
        "temp_c": 23.12,
        "rh": 41.6,
        "dewpoint_c": 9.37,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 13.7,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T00:00:00",
        "forecast_hour": 34,
        "temp_c": 21.16,
        "rh": 48.9,
        "dewpoint_c": 10.0,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 13.9,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T01:00:00",
        "forecast_hour": 35,
        "temp_c": 19.57,
        "rh": 55.7,
        "dewpoint_c": 10.47,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 15.0,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T02:00:00",
        "forecast_hour": 36,
        "temp_c": 18.71,
        "rh": 56.9,
        "dewpoint_c": 10.0,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 13.5,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T03:00:00",
        "forecast_hour": 37,
        "temp_c": 17.87,
        "rh": 62.0,
        "dewpoint_c": 10.49,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 15.7,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T04:00:00",
        "forecast_hour": 38,
        "temp_c": 17.53,
        "rh": 64.2,
        "dewpoint_c": 10.67,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 17.3,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T05:00:00",
        "forecast_hour": 39,
        "temp_c": 17.06,
        "rh": 65.9,
        "dewpoint_c": 10.63,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 17.7,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T06:00:00",
        "forecast_hour": 40,
        "temp_c": 16.44,
        "rh": 69.3,
        "dewpoint_c": 10.8,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 17.4,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T07:00:00",
        "forecast_hour": 41,
        "temp_c": 16.09,
        "rh": 67.9,
        "dewpoint_c": 10.16,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 18.6,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T08:00:00",
        "forecast_hour": 42,
        "temp_c": 15.93,
        "rh": 66.4,
        "dewpoint_c": 9.67,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 19.2,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T09:00:00",
        "forecast_hour": 43,
        "temp_c": 16.56,
        "rh": 63.0,
        "dewpoint_c": 9.48,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 18.4,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T10:00:00",
        "forecast_hour": 44,
        "temp_c": 18.09,
        "rh": 57.1,
        "dewpoint_c": 9.46,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 18.4,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T11:00:00",
        "forecast_hour": 45,
        "temp_c": 20.17,
        "rh": 50.8,
        "dewpoint_c": 9.66,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 18.3,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      },
      {
        "datetime": "2026-07-08T12:00:00",
        "forecast_hour": 46,
        "temp_c": 22.28,
        "rh": 45.2,
        "dewpoint_c": 9.82,
        "precip_accum_mm": 0.003,
        "precip_mm": 0.0,
        "wind_speed_kmh": 19.0,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": [
          "temp_c_missing_from_multi_query",
          "rh_missing_from_multi_query",
          "dewpoint_c_missing_from_multi_query",
          "precip_accum_mm_missing_from_multi_query",
          "wind_speed_kmh_missing_from_multi_query"
        ],
        "precip_accum_previous_mm": 0.003,
        "precip_increment_method": "difference_from_hrdps_accumulation"
      }
    ],
    "data_quality": {
      "status": "available",
      "record_count": 47,
      "temp_records": 47,
      "rh_records": 47,
      "dewpoint_records": 47,
      "precip_increment_records": 47,
      "precip_accum_records": 47,
      "wind_records": 47,
      "layer_diagnostics": {
        "temp_c": {
          "status": "selected",
          "layer_name": "HRDPS.CONTINENTAL_TT",
          "layer_title": "HRDPS.CONTINENTAL - Air temperature at 2m above ground [\u00b0C]",
          "dimensions": {
            "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
            "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
          }
        },
        "rh": {
          "status": "selected",
          "layer_name": "HRDPS.CONTINENTAL_HR",
          "layer_title": "HRDPS.CONTINENTAL - Relative humidity at 2m above ground [%]",
          "dimensions": {
            "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
            "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
          }
        },
        "dewpoint_c": {
          "status": "selected",
          "layer_name": "HRDPS.CONTINENTAL_TD",
          "layer_title": "HRDPS.CONTINENTAL - Dew point temperature at 2m above ground [\u00b0C]",
          "dimensions": {
            "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
            "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
          }
        },
        "precip_accum_mm": {
          "status": "selected",
          "layer_name": "HRDPS.CONTINENTAL_PR",
          "layer_title": "HRDPS.CONTINENTAL - Precipitation accumulation [mm]",
          "dimensions": {
            "time": "2026-07-06T13:00:00Z/2026-07-08T12:00:00Z/PT1H",
            "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
          }
        },
        "wind_speed_kmh": {
          "status": "selected",
          "layer_name": "HRDPS.CONTINENTAL_WSPD",
          "layer_title": "HRDPS.CONTINENTAL - Wind speed at 10m above surface [m/s]",
          "dimensions": {
            "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
            "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
          }
        }
      },
      "notes": [
        "HRDPS forecast is intended for late blight weather-favourability projection.",
        "Risk scoring is a prototype Smith/Hutton-style weather favourability screen, not a locally validated DSS.",
        "HRDPS precipitation is handled as accumulated precipitation; hourly precip_mm is derived by differencing consecutive accumulation values."
      ]
    },
    "limitations": [
      "Prototype forecast; not yet locally validated for Newfoundland potato late blight decisions.",
      "Uses HRDPS point-extracted gridded forecast values.",
      "Late blight risk assumes inoculum may be present; weather favourability alone does not confirm disease presence.",
      "RH, dew point, precipitation and wetness availability depend on layer discovery and GetFeatureInfo support.",
      "HRDPS accumulated precipitation is converted to approximate hourly precipitation increments for blight wetness scoring."
    ]
  },
  "previous_non_hrdps_forecast": {
    "status": "available",
    "record_count": 24,
    "start": "2026-07-03T14:00",
    "end": "2026-07-04T13:00",
    "model": "blight",
    "forecast_type": "not_available_from_citypage_source",
    "outlook": "Blight forecast is not enabled from ECCC Citypage forecast data because relative humidity, dew point, and precipitation amount are not available in this forecast source.",
    "timeline": []
  },
  "forecast_source_preference": {
    "preferred_blight_forecast_source": "eccc_hrdps_geomet_wms",
    "reason": "Late blight forecast requires moisture-relevant forecast inputs such as RH/dew point/precipitation/wetness proxy plus temperature.",
    "attached_at": "2026-07-06T16:37:16Z"
  }
}
```


==========================================================================================
## FILE: data/forecast_blight/springdale/hrdps_blight_forecast.json
==========================================================================================

```json
{
  "target_id": "springdale",
  "source": "eccc_hrdps_geomet_wms",
  "status": "available",
  "forecast_type": "hrdps_moisture_temperature_blight_projection",
  "generated_at": "2026-07-06T16:21:47Z",
  "reference_time": "2026-07-06T12:00:00Z",
  "lat": 49.499,
  "lon": -56.064,
  "forecast_hours_requested": 48,
  "forecast_hour_records": 47,
  "outlook": "low_not_favourable",
  "records": [
    {
      "datetime": "2026-07-06T14:00:00",
      "forecast_hour": 0,
      "temp_c": 18.9,
      "rh": 59.4,
      "dewpoint_c": 10.83,
      "precip_accum_mm": 0.0,
      "precip_mm": 0.0,
      "wind_speed_kmh": 24.8,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": null,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-06T15:00:00",
      "forecast_hour": 1,
      "temp_c": 20.22,
      "rh": 57.2,
      "dewpoint_c": 11.47,
      "precip_accum_mm": 0.0,
      "precip_mm": 0.0,
      "wind_speed_kmh": 24.6,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.0,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-06T16:00:00",
      "forecast_hour": 2,
      "temp_c": 20.49,
      "rh": 61.3,
      "dewpoint_c": 12.81,
      "precip_accum_mm": 0.002,
      "precip_mm": 0.002,
      "wind_speed_kmh": 19.9,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.0,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-06T17:00:00",
      "forecast_hour": 3,
      "temp_c": 18.54,
      "rh": 60.5,
      "dewpoint_c": 10.76,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.001,
      "wind_speed_kmh": 18.8,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.002,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-06T18:00:00",
      "forecast_hour": 4,
      "temp_c": 18.12,
      "rh": 61.8,
      "dewpoint_c": 10.67,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 13.1,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-06T19:00:00",
      "forecast_hour": 5,
      "temp_c": 20.57,
      "rh": 54.4,
      "dewpoint_c": 11.07,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 12.3,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-06T20:00:00",
      "forecast_hour": 6,
      "temp_c": 20.69,
      "rh": 52.5,
      "dewpoint_c": 10.66,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 7.7,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-06T21:00:00",
      "forecast_hour": 7,
      "temp_c": 19.27,
      "rh": 59.4,
      "dewpoint_c": 11.18,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 6.3,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-06T22:00:00",
      "forecast_hour": 8,
      "temp_c": 18.67,
      "rh": 62.3,
      "dewpoint_c": 11.3,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 1.7,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-06T23:00:00",
      "forecast_hour": 9,
      "temp_c": 19.32,
      "rh": 57.1,
      "dewpoint_c": 10.62,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 7.7,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T00:00:00",
      "forecast_hour": 10,
      "temp_c": 17.47,
      "rh": 63.7,
      "dewpoint_c": 10.51,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 10.7,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T01:00:00",
      "forecast_hour": 11,
      "temp_c": 15.49,
      "rh": 73.0,
      "dewpoint_c": 10.66,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 11.9,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T02:00:00",
      "forecast_hour": 12,
      "temp_c": 14.41,
      "rh": 86.5,
      "dewpoint_c": 12.19,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 10.4,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T03:00:00",
      "forecast_hour": 13,
      "temp_c": 13.47,
      "rh": 89.3,
      "dewpoint_c": 11.73,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 9.7,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T04:00:00",
      "forecast_hour": 14,
      "temp_c": 12.67,
      "rh": 87.6,
      "dewpoint_c": 10.67,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 12.9,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T05:00:00",
      "forecast_hour": 15,
      "temp_c": 12.28,
      "rh": 88.0,
      "dewpoint_c": 10.35,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 15.5,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T06:00:00",
      "forecast_hour": 16,
      "temp_c": 12.22,
      "rh": 89.2,
      "dewpoint_c": 10.49,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 16.3,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T07:00:00",
      "forecast_hour": 17,
      "temp_c": 12.3,
      "rh": 88.4,
      "dewpoint_c": 10.44,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 15.4,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T08:00:00",
      "forecast_hour": 18,
      "temp_c": 12.25,
      "rh": 88.1,
      "dewpoint_c": 10.34,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 16.7,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T09:00:00",
      "forecast_hour": 19,
      "temp_c": 12.95,
      "rh": 83.2,
      "dewpoint_c": 10.19,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 15.1,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T10:00:00",
      "forecast_hour": 20,
      "temp_c": 15.22,
      "rh": 73.1,
      "dewpoint_c": 10.43,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 17.5,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T11:00:00",
      "forecast_hour": 21,
      "temp_c": 17.62,
      "rh": 66.3,
      "dewpoint_c": 11.25,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 18.9,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T12:00:00",
      "forecast_hour": 22,
      "temp_c": 20.0,
      "rh": 60.0,
      "dewpoint_c": 12.0,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 20.0,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T13:00:00",
      "forecast_hour": 23,
      "temp_c": 22.21,
      "rh": 53.5,
      "dewpoint_c": 12.34,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 20.0,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T14:00:00",
      "forecast_hour": 24,
      "temp_c": 23.85,
      "rh": 49.3,
      "dewpoint_c": 12.6,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 20.4,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T15:00:00",
      "forecast_hour": 25,
      "temp_c": 24.93,
      "rh": 47.7,
      "dewpoint_c": 13.05,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 19.1,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T16:00:00",
      "forecast_hour": 26,
      "temp_c": 25.76,
      "rh": 44.2,
      "dewpoint_c": 12.66,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 17.6,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T17:00:00",
      "forecast_hour": 27,
      "temp_c": 26.39,
      "rh": 35.1,
      "dewpoint_c": 9.75,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 18.3,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T18:00:00",
      "forecast_hour": 28,
      "temp_c": 26.17,
      "rh": 35.0,
      "dewpoint_c": 9.52,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 17.1,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T19:00:00",
      "forecast_hour": 29,
      "temp_c": 25.95,
      "rh": 38.0,
      "dewpoint_c": 10.53,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 17.1,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T20:00:00",
      "forecast_hour": 30,
      "temp_c": 25.62,
      "rh": 36.8,
      "dewpoint_c": 9.76,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 16.7,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T21:00:00",
      "forecast_hour": 31,
      "temp_c": 25.15,
      "rh": 35.7,
      "dewpoint_c": 8.9,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 16.3,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T22:00:00",
      "forecast_hour": 32,
      "temp_c": 24.36,
      "rh": 37.5,
      "dewpoint_c": 8.95,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 14.6,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-07T23:00:00",
      "forecast_hour": 33,
      "temp_c": 23.12,
      "rh": 41.6,
      "dewpoint_c": 9.37,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 13.7,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T00:00:00",
      "forecast_hour": 34,
      "temp_c": 21.16,
      "rh": 48.9,
      "dewpoint_c": 10.0,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 13.9,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T01:00:00",
      "forecast_hour": 35,
      "temp_c": 19.57,
      "rh": 55.7,
      "dewpoint_c": 10.47,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 15.0,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T02:00:00",
      "forecast_hour": 36,
      "temp_c": 18.71,
      "rh": 56.9,
      "dewpoint_c": 10.0,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 13.5,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T03:00:00",
      "forecast_hour": 37,
      "temp_c": 17.87,
      "rh": 62.0,
      "dewpoint_c": 10.49,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 15.7,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T04:00:00",
      "forecast_hour": 38,
      "temp_c": 17.53,
      "rh": 64.2,
      "dewpoint_c": 10.67,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 17.3,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T05:00:00",
      "forecast_hour": 39,
      "temp_c": 17.06,
      "rh": 65.9,
      "dewpoint_c": 10.63,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 17.7,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T06:00:00",
      "forecast_hour": 40,
      "temp_c": 16.44,
      "rh": 69.3,
      "dewpoint_c": 10.8,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 17.4,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T07:00:00",
      "forecast_hour": 41,
      "temp_c": 16.09,
      "rh": 67.9,
      "dewpoint_c": 10.16,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 18.6,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T08:00:00",
      "forecast_hour": 42,
      "temp_c": 15.93,
      "rh": 66.4,
      "dewpoint_c": 9.67,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 19.2,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T09:00:00",
      "forecast_hour": 43,
      "temp_c": 16.56,
      "rh": 63.0,
      "dewpoint_c": 9.48,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 18.4,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T10:00:00",
      "forecast_hour": 44,
      "temp_c": 18.09,
      "rh": 57.1,
      "dewpoint_c": 9.46,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 18.4,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T11:00:00",
      "forecast_hour": 45,
      "temp_c": 20.17,
      "rh": 50.8,
      "dewpoint_c": 9.66,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 18.3,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    },
    {
      "datetime": "2026-07-08T12:00:00",
      "forecast_hour": 46,
      "temp_c": 22.28,
      "rh": 45.2,
      "dewpoint_c": 9.82,
      "precip_accum_mm": 0.003,
      "precip_mm": 0.0,
      "wind_speed_kmh": 19.0,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": [
        "temp_c_missing_from_multi_query",
        "rh_missing_from_multi_query",
        "dewpoint_c_missing_from_multi_query",
        "precip_accum_mm_missing_from_multi_query",
        "wind_speed_kmh_missing_from_multi_query"
      ],
      "precip_accum_previous_mm": 0.003,
      "precip_increment_method": "difference_from_hrdps_accumulation"
    }
  ],
  "timeline": [
    {
      "date": "2026-07-06",
      "type": "forecast",
      "forecast_hour_count": 10,
      "valid_temp_hours": 10,
      "valid_rh_hours": 10,
      "valid_precip_hours": 10,
      "rh90_hours": 0,
      "wet_hours_proxy": 0,
      "favourable_hours": 0,
      "precip_total_mm": 0.003,
      "precip_accum_end_mm": 0.003,
      "risk_score": 0,
      "risk_level": "low_not_favourable",
      "tmin_c": 18.12,
      "tmax_c": 20.69,
      "tmean_c": 19.48,
      "smith_period_day": false,
      "two_day_smith_like_period": false
    },
    {
      "date": "2026-07-07",
      "type": "forecast",
      "forecast_hour_count": 24,
      "valid_temp_hours": 24,
      "valid_rh_hours": 24,
      "valid_precip_hours": 24,
      "rh90_hours": 0,
      "wet_hours_proxy": 0,
      "favourable_hours": 0,
      "precip_total_mm": 0.0,
      "precip_accum_end_mm": 0.003,
      "risk_score": 0,
      "risk_level": "low_not_favourable",
      "tmin_c": 12.22,
      "tmax_c": 26.39,
      "tmean_c": 19.24,
      "smith_period_day": false,
      "two_day_smith_like_period": false
    },
    {
      "date": "2026-07-08",
      "type": "forecast",
      "forecast_hour_count": 13,
      "valid_temp_hours": 13,
      "valid_rh_hours": 13,
      "valid_precip_hours": 13,
      "rh90_hours": 0,
      "wet_hours_proxy": 0,
      "favourable_hours": 0,
      "precip_total_mm": 0.0,
      "precip_accum_end_mm": 0.003,
      "risk_score": 0,
      "risk_level": "low_not_favourable",
      "tmin_c": 15.93,
      "tmax_c": 22.28,
      "tmean_c": 18.27,
      "smith_period_day": false,
      "two_day_smith_like_period": false
    }
  ],
  "raw_samples": {
    "temp_c": {
      "layer": "HRDPS.CONTINENTAL_TT",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_TT'\n  Feature 0: \n    x = '-56.06556'\n    y = '49.502149'\n    value_0 = '20.490015'\n    value_list = '20.490015'\n    class = '20 25'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 20.490015,
      "normalized_value": 20.49,
      "query_method": "single_layer_fallback_after_multi_missing"
    },
    "rh": {
      "layer": "HRDPS.CONTINENTAL_HR",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_HR'\n  Feature 0: \n    x = '-56.06556'\n    y = '49.502149'\n    value_0 = '61.337868'\n    value_list = '61.337868'\n    class = '60 - 65'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 61.337868,
      "normalized_value": 61.3,
      "query_method": "single_layer_fallback_after_multi_missing"
    },
    "dewpoint_c": {
      "layer": "HRDPS.CONTINENTAL_TD",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_TD'\n  Feature 0: \n    x = '-56.06556'\n    y = '49.502149'\n    value_0 = '12.806757'\n    value_list = '12.806757'\n    class = '12 - 14'\n    red = '154'\n    green = '195'\n    blue = '185'\n",
      "parsed_value": 12.806757,
      "normalized_value": 12.81,
      "query_method": "single_layer_fallback_after_multi_missing"
    },
    "precip_accum_mm": {
      "layer": "HRDPS.CONTINENTAL_PR",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_PR'\n  Feature 0: \n    x = '-56.06556'\n    y = '49.502149'\n    value_0 = '0.0020399999'\n    value_list = '0.0020399999'\n    class = '0.0'\n    red = '0'\n    green = '0'\n    blue = '0'\n",
      "parsed_value": 0.0020399999,
      "normalized_value": 0.002,
      "query_method": "single_layer_fallback_after_multi_missing"
    },
    "wind_speed_kmh": {
      "layer": "HRDPS.CONTINENTAL_WSPD",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_WSPD'\n  Feature 0: \n    x = '-56.06556'\n    y = '49.502149'\n    value_0 = '5.5213075'\n    value_list = '5.5213075'\n    class = '10 - 15 kts'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 5.5213075,
      "normalized_value": 19.9,
      "query_method": "single_layer_fallback_after_multi_missing"
    }
  },
  "data_quality": {
    "status": "available",
    "record_count": 47,
    "temp_records": 47,
    "rh_records": 47,
    "dewpoint_records": 47,
    "precip_increment_records": 47,
    "precip_accum_records": 47,
    "wind_records": 47,
    "layer_diagnostics": {
      "temp_c": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_TT",
        "layer_title": "HRDPS.CONTINENTAL - Air temperature at 2m above ground [\u00b0C]",
        "dimensions": {
          "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
          "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
        }
      },
      "rh": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_HR",
        "layer_title": "HRDPS.CONTINENTAL - Relative humidity at 2m above ground [%]",
        "dimensions": {
          "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
          "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
        }
      },
      "dewpoint_c": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_TD",
        "layer_title": "HRDPS.CONTINENTAL - Dew point temperature at 2m above ground [\u00b0C]",
        "dimensions": {
          "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
          "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
        }
      },
      "precip_accum_mm": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_PR",
        "layer_title": "HRDPS.CONTINENTAL - Precipitation accumulation [mm]",
        "dimensions": {
          "time": "2026-07-06T13:00:00Z/2026-07-08T12:00:00Z/PT1H",
          "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
        }
      },
      "wind_speed_kmh": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_WSPD",
        "layer_title": "HRDPS.CONTINENTAL - Wind speed at 10m above surface [m/s]",
        "dimensions": {
          "time": "2026-07-06T12:00:00Z/2026-07-08T12:00:00Z/PT1H",
          "reference_time": "2026-07-05T06:00:00Z/2026-07-06T12:00:00Z/PT6H"
        }
      }
    },
    "notes": [
      "HRDPS forecast is intended for late blight weather-favourability projection.",
      "Risk scoring is a prototype Smith/Hutton-style weather favourability screen, not a locally validated DSS.",
      "HRDPS precipitation is handled as accumulated precipitation; hourly precip_mm is derived by differencing consecutive accumulation values."
    ]
  },
  "limitations": [
    "Prototype forecast; not yet locally validated for Newfoundland potato late blight decisions.",
    "Uses HRDPS point-extracted gridded forecast values.",
    "Late blight risk assumes inoculum may be present; weather favourability alone does not confirm disease presence.",
    "RH, dew point, precipitation and wetness availability depend on layer discovery and GetFeatureInfo support.",
    "HRDPS accumulated precipitation is converted to approximate hourly precipitation increments for blight wetness scoring."
  ]
}
```


==========================================================================================
## FILE: data/models/deerlake/delia.json
==========================================================================================

```json
{
  "model": "delia_radicum",
  "common_name": "Cabbage root maggot",
  "scientific_name": "Delia radicum",
  "crop": "cabbage",
  "status": "increasing spring flight",
  "risk": "moderate",
  "activity": "adult activity increasing",
  "season_start_rule": "March 1",
  "season_start_date": "2026-03-01",
  "first_weather_date_used": "2026-03-01",
  "latest_weather_date": "2026-07-05",
  "seasonal_weather_coverage_complete": true,
  "base_temp_c": 4.0,
  "current_cumulative_dd": 213.413,
  "current_cumulative_dd_base4c": 213.413,
  "current_cumulative_dd_base43f": 146.667,
  "spring_emergence_status": {
    "stage": "increasing spring flight",
    "activity": "adult activity increasing",
    "risk": "moderate"
  },
  "generation_status": {
    "generation_stage": "before 1st generation adult threshold",
    "current_generation": 0,
    "last_generation_event": null,
    "next_generation_event": {
      "dd": 300,
      "generation": 1,
      "label": "1st generation adults",
      "short_label": "Gen 1 adults"
    },
    "next_generation_dd_remaining": 153.3
  },
  "threshold_reference_lines": [
    {
      "dd": 161,
      "label": "First emergence / ~1%",
      "short_label": "~1%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 204,
      "label": "~25% adult emergence",
      "short_label": "25%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 251,
      "label": "~50% / peak spring flight",
      "short_label": "50% / peak",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 304,
      "label": "~75% adult emergence",
      "short_label": "75%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 387,
      "label": "~95% adult emergence",
      "short_label": "95%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    }
  ],
  "generation_threshold_reference_lines": [
    {
      "dd": 300,
      "generation": 1,
      "label": "1st generation adults",
      "short_label": "Gen 1 adults"
    },
    {
      "dd": 1476,
      "generation": 2,
      "label": "2nd generation peak / egg laying",
      "short_label": "Gen 2 peak"
    },
    {
      "dd": 2652,
      "generation": 3,
      "label": "3rd generation peak / egg laying",
      "short_label": "Gen 3 peak"
    }
  ],
  "threshold_crossings": [
    {
      "date": "2026-06-28",
      "track": "spring_emergence_base4c",
      "dd": 161,
      "label": "First emergence / ~1%"
    },
    {
      "date": "2026-07-04",
      "track": "spring_emergence_base4c",
      "dd": 204,
      "label": "~25% adult emergence"
    }
  ],
  "threshold_reference_note": "Reference lines show approximate Delia radicum/cabbage root maggot adult emergence thresholds in degree-days. They are displayed for timing interpretation and should be used with field scouting.",
  "advisory": "Cabbage root maggot / Delia radicum seasonal DD from March 1: 213.4 DD base 4\u00b0C for spring emergence timing, and 146.7 DD base 43\u00b0F for generation-stage timing. Spring emergence stage: increasing spring flight. Generation stage: before 1st generation adult threshold. Use with field scouting, traps, crop stage, and confirmed observations.",
  "timeline": [
    {
      "date": "2026-03-01",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-02",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-03",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-04",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-05",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-06",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-07",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-08",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-09",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-10",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-11",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-12",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-13",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-14",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-15",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-16",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-17",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-18",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-19",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-20",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-21",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-22",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-23",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-24",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-25",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-26",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-27",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-28",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-29",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-30",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-03-31",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-01",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-02",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-03",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-04",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-05",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-06",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-07",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-08",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-09",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-10",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-11",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-12",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-13",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-14",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-15",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-16",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-17",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-18",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-19",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-20",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-21",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-22",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-23",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-24",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-25",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-26",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-27",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-28",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-29",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-04-30",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-01",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-02",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-03",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-04",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-05",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-06",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-07",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-08",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-09",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-10",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-11",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-12",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-13",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-14",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-15",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-16",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-17",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-18",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-19",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-20",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-21",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-22",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-23",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-24",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-25",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-26",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-27",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-28",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-29",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-30",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-05-31",
      "daily_dd_base4c": 0.0,
      "daily_dd_base43f": 0.0,
      "daily_dd": 0.0,
      "temperature_observation_count": 0,
      "missing_temperature_count": 24,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.0,
      "cumulative_dd_base43f": 0.0,
      "cumulative_dd": 0.0,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-06-01",
      "daily_dd_base4c": 1.005,
      "daily_dd_base43f": 0.298,
      "daily_dd": 1.005,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 1.005,
      "cumulative_dd_base43f": 0.298,
      "cumulative_dd": 1.005,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 299.7,
      "type": "observed"
    },
    {
      "date": "2026-06-02",
      "daily_dd_base4c": 3.44,
      "daily_dd_base43f": 2.168,
      "daily_dd": 3.44,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 4.445,
      "cumulative_dd_base43f": 2.466,
      "cumulative_dd": 4.445,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 297.5,
      "type": "observed"
    },
    {
      "date": "2026-06-03",
      "daily_dd_base4c": 3.629,
      "daily_dd_base43f": 2.117,
      "daily_dd": 3.629,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 8.074,
      "cumulative_dd_base43f": 4.583,
      "cumulative_dd": 8.074,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 295.4,
      "type": "observed"
    },
    {
      "date": "2026-06-04",
      "daily_dd_base4c": 9.378,
      "daily_dd_base43f": 7.325,
      "daily_dd": 9.378,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 17.452,
      "cumulative_dd_base43f": 11.908,
      "cumulative_dd": 17.452,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 288.1,
      "type": "observed"
    },
    {
      "date": "2026-06-05",
      "daily_dd_base4c": 3.673,
      "daily_dd_base43f": 1.941,
      "daily_dd": 3.673,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 21.125,
      "cumulative_dd_base43f": 13.849,
      "cumulative_dd": 21.125,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 286.2,
      "type": "observed"
    },
    {
      "date": "2026-06-06",
      "daily_dd_base4c": 7.296,
      "daily_dd_base43f": 5.606,
      "daily_dd": 7.296,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 28.421,
      "cumulative_dd_base43f": 19.455,
      "cumulative_dd": 28.421,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 280.5,
      "type": "observed"
    },
    {
      "date": "2026-06-07",
      "daily_dd_base4c": 2.6,
      "daily_dd_base43f": 0.527,
      "daily_dd": 2.6,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 31.021,
      "cumulative_dd_base43f": 19.982,
      "cumulative_dd": 31.021,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 280.0,
      "type": "observed"
    },
    {
      "date": "2026-06-08",
      "daily_dd_base4c": 2.457,
      "daily_dd_base43f": 1.248,
      "daily_dd": 2.457,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 33.478,
      "cumulative_dd_base43f": 21.23,
      "cumulative_dd": 33.478,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 278.8,
      "type": "observed"
    },
    {
      "date": "2026-06-09",
      "daily_dd_base4c": 9.866,
      "daily_dd_base43f": 8.046,
      "daily_dd": 9.866,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 43.344,
      "cumulative_dd_base43f": 29.276,
      "cumulative_dd": 43.344,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 270.7,
      "type": "observed"
    },
    {
      "date": "2026-06-10",
      "daily_dd_base4c": 7.788,
      "daily_dd_base43f": 5.677,
      "daily_dd": 7.788,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 51.132,
      "cumulative_dd_base43f": 34.953,
      "cumulative_dd": 51.132,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 265.0,
      "type": "observed"
    },
    {
      "date": "2026-06-11",
      "daily_dd_base4c": 5.613,
      "daily_dd_base43f": 3.691,
      "daily_dd": 5.613,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 56.745,
      "cumulative_dd_base43f": 38.644,
      "cumulative_dd": 56.745,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 261.4,
      "type": "observed"
    },
    {
      "date": "2026-06-12",
      "daily_dd_base4c": 2.068,
      "daily_dd_base43f": 1.153,
      "daily_dd": 2.068,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 58.813,
      "cumulative_dd_base43f": 39.797,
      "cumulative_dd": 58.813,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 260.2,
      "type": "observed"
    },
    {
      "date": "2026-06-13",
      "daily_dd_base4c": 3.717,
      "daily_dd_base43f": 2.199,
      "daily_dd": 3.717,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 62.53,
      "cumulative_dd_base43f": 41.996,
      "cumulative_dd": 62.53,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 258.0,
      "type": "observed"
    },
    {
      "date": "2026-06-14",
      "daily_dd_base4c": 6.382,
      "daily_dd_base43f": 4.393,
      "daily_dd": 6.382,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 68.912,
      "cumulative_dd_base43f": 46.389,
      "cumulative_dd": 68.912,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 253.6,
      "type": "observed"
    },
    {
      "date": "2026-06-15",
      "daily_dd_base4c": 8.125,
      "daily_dd_base43f": 6.05,
      "daily_dd": 8.125,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 77.037,
      "cumulative_dd_base43f": 52.439,
      "cumulative_dd": 77.037,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 247.6,
      "type": "observed"
    },
    {
      "date": "2026-06-16",
      "daily_dd_base4c": 5.694,
      "daily_dd_base43f": 3.583,
      "daily_dd": 5.694,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 82.731,
      "cumulative_dd_base43f": 56.022,
      "cumulative_dd": 82.731,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 244.0,
      "type": "observed"
    },
    {
      "date": "2026-06-17",
      "daily_dd_base4c": 4.334,
      "daily_dd_base43f": 2.223,
      "daily_dd": 4.334,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 87.065,
      "cumulative_dd_base43f": 58.245,
      "cumulative_dd": 87.065,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 241.8,
      "type": "observed"
    },
    {
      "date": "2026-06-18",
      "daily_dd_base4c": 8.964,
      "daily_dd_base43f": 6.853,
      "daily_dd": 8.964,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 96.029,
      "cumulative_dd_base43f": 65.098,
      "cumulative_dd": 96.029,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 234.9,
      "type": "observed"
    },
    {
      "date": "2026-06-19",
      "daily_dd_base4c": 5.329,
      "daily_dd_base43f": 3.218,
      "daily_dd": 5.329,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 101.358,
      "cumulative_dd_base43f": 68.316,
      "cumulative_dd": 101.358,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 231.7,
      "type": "observed"
    },
    {
      "date": "2026-06-20",
      "daily_dd_base4c": 4.252,
      "daily_dd_base43f": 2.145,
      "daily_dd": 4.252,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 105.61,
      "cumulative_dd_base43f": 70.461,
      "cumulative_dd": 105.61,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 229.5,
      "type": "observed"
    },
    {
      "date": "2026-06-21",
      "daily_dd_base4c": 4.798,
      "daily_dd_base43f": 2.716,
      "daily_dd": 4.798,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 110.408,
      "cumulative_dd_base43f": 73.177,
      "cumulative_dd": 110.408,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 226.8,
      "type": "observed"
    },
    {
      "date": "2026-06-22",
      "daily_dd_base4c": 7.985,
      "daily_dd_base43f": 5.874,
      "daily_dd": 7.985,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 118.393,
      "cumulative_dd_base43f": 79.051,
      "cumulative_dd": 118.393,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 220.9,
      "type": "observed"
    },
    {
      "date": "2026-06-23",
      "daily_dd_base4c": 11.016,
      "daily_dd_base43f": 8.944,
      "daily_dd": 11.016,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 129.409,
      "cumulative_dd_base43f": 87.995,
      "cumulative_dd": 129.409,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 212.0,
      "type": "observed"
    },
    {
      "date": "2026-06-24",
      "daily_dd_base4c": 6.136,
      "daily_dd_base43f": 4.025,
      "daily_dd": 6.136,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 135.545,
      "cumulative_dd_base43f": 92.02,
      "cumulative_dd": 135.545,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 208.0,
      "type": "observed"
    },
    {
      "date": "2026-06-25",
      "daily_dd_base4c": 6.867,
      "daily_dd_base43f": 4.756,
      "daily_dd": 6.867,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "exact_hour_spatial_idw": 24
      },
      "cumulative_dd_base4c": 142.412,
      "cumulative_dd_base43f": 96.776,
      "cumulative_dd": 142.412,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 203.2,
      "type": "observed"
    },
    {
      "date": "2026-06-26",
      "daily_dd_base4c": 6.626,
      "daily_dd_base43f": 4.515,
      "daily_dd": 6.626,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 149.038,
      "cumulative_dd_base43f": 101.291,
      "cumulative_dd": 149.038,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 198.7,
      "type": "observed"
    },
    {
      "date": "2026-06-27",
      "daily_dd_base4c": 6.811,
      "daily_dd_base43f": 4.7,
      "daily_dd": 6.811,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 155.849,
      "cumulative_dd_base43f": 105.991,
      "cumulative_dd": 155.849,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 194.0,
      "type": "observed"
    },
    {
      "date": "2026-06-28",
      "daily_dd_base4c": 7.177,
      "daily_dd_base43f": 5.066,
      "daily_dd": 7.177,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 163.026,
      "cumulative_dd_base43f": 111.057,
      "cumulative_dd": 163.026,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 188.9,
      "type": "observed"
    },
    {
      "date": "2026-06-29",
      "daily_dd_base4c": 7.517,
      "daily_dd_base43f": 5.406,
      "daily_dd": 7.517,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 170.543,
      "cumulative_dd_base43f": 116.463,
      "cumulative_dd": 170.543,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 183.5,
      "type": "observed"
    },
    {
      "date": "2026-06-30",
      "daily_dd_base4c": 7.451,
      "daily_dd_base43f": 5.34,
      "daily_dd": 7.451,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 177.994,
      "cumulative_dd_base43f": 121.803,
      "cumulative_dd": 177.994,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 178.2,
      "type": "observed"
    },
    {
      "date": "2026-07-01",
      "daily_dd_base4c": 6.94,
      "daily_dd_base43f": 4.829,
      "daily_dd": 6.94,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 184.934,
      "cumulative_dd_base43f": 126.632,
      "cumulative_dd": 184.934,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 173.4,
      "type": "observed"
    },
    {
      "date": "2026-07-02",
      "daily_dd_base4c": 7.055,
      "daily_dd_base43f": 4.944,
      "daily_dd": 7.055,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 191.989,
      "cumulative_dd_base43f": 131.576,
      "cumulative_dd": 191.989,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 168.4,
      "type": "observed"
    },
    {
      "date": "2026-07-03",
      "daily_dd_base4c": 7.082,
      "daily_dd_base43f": 4.971,
      "daily_dd": 7.082,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 199.071,
      "cumulative_dd_base43f": 136.547,
      "cumulative_dd": 199.071,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 163.5,
      "type": "observed"
    },
    {
      "date": "2026-07-04",
      "daily_dd_base4c": 7.147,
      "daily_dd_base43f": 5.036,
      "daily_dd": 7.147,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 206.218,
      "cumulative_dd_base43f": 141.583,
      "cumulative_dd": 206.218,
      "has_backfilled_temperature": true,
      "stage": "increasing spring flight",
      "activity": "adult activity increasing",
      "risk": "moderate",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 158.4,
      "type": "observed"
    },
    {
      "date": "2026-07-05",
      "daily_dd_base4c": 7.195,
      "daily_dd_base43f": 5.084,
      "daily_dd": 7.195,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 213.413,
      "cumulative_dd_base43f": 146.667,
      "cumulative_dd": 213.413,
      "has_backfilled_temperature": true,
      "stage": "increasing spring flight",
      "activity": "adult activity increasing",
      "risk": "moderate",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 153.3,
      "type": "observed"
    }
  ],
  "data_quality": {
    "status": "warning",
    "season_start_date": "2026-03-01",
    "first_weather_date_used": "2026-03-01",
    "latest_weather_date": "2026-07-05",
    "seasonal_weather_coverage_complete": true,
    "seasonal_hourly_records": 3048,
    "usable_temperature_records": 840,
    "missing_temperature_records": 2208,
    "backfilled_temperature_records": 840,
    "temperature_gapfill_method_tally": {
      "exact_hour_spatial_idw": 600,
      "target_same_hour_recent_mean": 240
    },
    "notes": [
      "Delia degree-day accumulation starts on March 1: 2026-03-01.",
      "Spring emergence track uses base 4.0\u00b0C.",
      "Generation-stage track uses base 43\u00b0F / 6.111\u00b0C.",
      "Hourly degree-days are calculated as max(temp_c - base_temp_c, 0) / 24 and summed by day.",
      "Backfilled or estimated temperature values are included in DD accumulation but flagged in timeline and data quality.",
      "2208 seasonal hourly record(s) still lack usable temperature and were excluded from DD accumulation.",
      "840 seasonal hourly temperature value(s) were backfilled or estimated and are flagged."
    ],
    "days_with_backfilled_temperature": 35,
    "seasonal_weather": {
      "status": "ok",
      "download_status": "ok",
      "download_error": null,
      "source_url": "https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8401502_2026_P1H.csv",
      "season_start_date": "2026-03-01",
      "first_record_date": "2026-03-01",
      "last_record_date": "2026-07-05",
      "seasonal_records_downloaded": 3048,
      "current_records_merged": 720,
      "merged_records": 3048,
      "coverage_complete_from_march_1": true,
      "notes": [
        "Seasonal weather is used for Delia degree-day accumulation.",
        "Current weather records are merged by normalized hour key as fallback/refresh records.",
        "Seasonal ECCC records are preferred over overlapping current records.",
        "Temperature gapfill is applied later by network_gapfill.py.",
        "If coverage_complete_from_march_1 is false, Delia seasonal DD remains incomplete."
      ]
    },
    "temperature_gapfill": {
      "station_id": "deerlake",
      "status": "ok",
      "model_scope": "delia",
      "filled_temp_hours": 840,
      "visited_missing_temp_rows": 3048,
      "unparseable_missing_temp_rows": 0,
      "remaining_missing_temp_after_backfill": 2208,
      "method": "tiered_temperature_gapfill",
      "method_order": [
        "observed_target_temp",
        "exact_hour_spatial_idw",
        "target_same_hour_recent_mean",
        "donor_same_hour_recent_idw"
      ],
      "method_tally": {
        "exact_hour_spatial_idw": 600,
        "target_same_hour_recent_mean": 240,
        "donor_same_hour_recent_idw": 0
      },
      "max_distance_km": 250,
      "max_donors": 3,
      "bias_lookback_hours": 168,
      "temporal_lookback_days": 7,
      "idw_power": 2,
      "target_diagnostics": {
        "record_count": 3048,
        "hour_map_count": 3048,
        "parse_failures": 0,
        "usable_temp_records": 0,
        "first_hour": "2026-03-01T00",
        "last_hour": "2026-07-05T23"
      },
      "donor_station_ids_loaded_once": [
        "badger_aut",
        "cormack_rcs",
        "terra_nova_nat_park_cs",
        "winterland_branch_hill"
      ],
      "donor_diagnostics": {
        "badger_aut": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 720,
          "matching_target_missing_hours_with_temp": 600
        },
        "cormack_rcs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 720,
          "matching_target_missing_hours_with_temp": 600
        },
        "terra_nova_nat_park_cs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 720,
          "matching_target_missing_hours_with_temp": 600
        },
        "winterland_branch_hill": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 720,
          "matching_target_missing_hours_with_temp": 600
        }
      },
      "examples": [
        {
          "datetime": "2026-06-01T00:00:00",
          "filled_temp_c": 0.66,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 0.7,
              "bias_c": 0.0,
              "adjusted_temp_c": 0.7,
              "source_datetime": "2026-06-01T00:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": -1.8,
              "bias_c": 0.0,
              "adjusted_temp_c": -1.8,
              "source_datetime": "2026-06-01T00:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T01:00:00",
          "filled_temp_c": -0.02,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 0.0,
              "bias_c": -0.04,
              "adjusted_temp_c": -0.04,
              "source_datetime": "2026-06-01T01:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": -1.3,
              "bias_c": 2.46,
              "adjusted_temp_c": 1.16,
              "source_datetime": "2026-06-01T01:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T02:00:00",
          "filled_temp_c": -0.14,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": -0.1,
              "bias_c": -0.03,
              "adjusted_temp_c": -0.13,
              "source_datetime": "2026-06-01T02:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": -2.4,
              "bias_c": 1.87,
              "adjusted_temp_c": -0.53,
              "source_datetime": "2026-06-01T02:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T03:00:00",
          "filled_temp_c": -0.52,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": -0.5,
              "bias_c": -0.033,
              "adjusted_temp_c": -0.533,
              "source_datetime": "2026-06-01T03:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": -1.7,
              "bias_c": 2.0,
              "adjusted_temp_c": 0.3,
              "source_datetime": "2026-06-01T03:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T04:00:00",
          "filled_temp_c": -0.79,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": -0.8,
              "bias_c": -0.03,
              "adjusted_temp_c": -0.83,
              "source_datetime": "2026-06-01T04:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 0.0,
              "bias_c": 1.795,
              "adjusted_temp_c": 1.795,
              "source_datetime": "2026-06-01T04:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T05:00:00",
          "filled_temp_c": 0.7,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 0.7,
              "bias_c": -0.022,
              "adjusted_temp_c": 0.678,
              "source_datetime": "2026-06-01T05:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 0.9,
              "bias_c": 1.278,
              "adjusted_temp_c": 2.178,
              "source_datetime": "2026-06-01T05:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T06:00:00",
          "filled_temp_c": 2.1,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 2.1,
              "bias_c": -0.018,
              "adjusted_temp_c": 2.082,
              "source_datetime": "2026-06-01T06:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 2.1,
              "bias_c": 1.032,
              "adjusted_temp_c": 3.132,
              "source_datetime": "2026-06-01T06:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T07:00:00",
          "filled_temp_c": 3.5,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 3.5,
              "bias_c": -0.016,
              "adjusted_temp_c": 3.484,
              "source_datetime": "2026-06-01T07:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 3.7,
              "bias_c": 0.884,
              "adjusted_temp_c": 4.584,
              "source_datetime": "2026-06-01T07:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T08:00:00",
          "filled_temp_c": 4.49,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 4.5,
              "bias_c": -0.014,
              "adjusted_temp_c": 4.486,
              "source_datetime": "2026-06-01T08:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 4.3,
              "bias_c": 0.749,
              "adjusted_temp_c": 5.049,
              "source_datetime": "2026-06-01T08:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T09:00:00",
          "filled_temp_c": 3.91,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 3.9,
              "bias_c": -0.013,
              "adjusted_temp_c": 3.887,
              "source_datetime": "2026-06-01T09:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 4.8,
              "bias_c": 0.687,
              "adjusted_temp_c": 5.487,
              "source_datetime": "2026-06-01T09:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T10:00:00",
          "filled_temp_c": 6.98,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 7.0,
              "bias_c": -0.011,
              "adjusted_temp_c": 6.989,
              "source_datetime": "2026-06-01T10:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 5.7,
              "bias_c": 0.529,
              "adjusted_temp_c": 6.229,
              "source_datetime": "2026-06-01T10:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T11:00:00",
          "filled_temp_c": 7.99,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 8.0,
              "bias_c": -0.012,
              "adjusted_temp_c": 7.988,
              "source_datetime": "2026-06-01T11:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 7.2,
              "bias_c": 0.597,
              "adjusted_temp_c": 7.797,
              "source_datetime": "2026-06-01T11:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T12:00:00",
          "filled_temp_c": 7.27,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 7.3,
              "bias_c": -0.012,
              "adjusted_temp_c": 7.288,
              "source_datetime": "2026-06-01T12:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 5.6,
              "bias_c": 0.613,
              "adjusted_temp_c": 6.213,
              "source_datetime": "2026-06-01T12:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T13:00:00",
          "filled_temp_c": 7.16,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 7.2,
              "bias_c": -0.013,
              "adjusted_temp_c": 7.187,
              "source_datetime": "2026-06-01T13:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 5.0,
              "bias_c": 0.695,
              "adjusted_temp_c": 5.695,
              "source_datetime": "2026-06-01T13:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T14:00:00",
          "filled_temp_c": 7.37,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 7.4,
              "bias_c": -0.015,
              "adjusted_temp_c": 7.385,
              "source_datetime": "2026-06-01T14:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 5.6,
              "bias_c": 0.799,
              "adjusted_temp_c": 6.399,
              "source_datetime": "2026-06-01T14:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T15:00:00",
          "filled_temp_c": 6.98,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 7.0,
              "bias_c": -0.016,
              "adjusted_temp_c": 6.984,
              "source_datetime": "2026-06-01T15:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 6.1,
              "bias_c": 0.864,
              "adjusted_temp_c": 6.964,
              "source_datetime": "2026-06-01T15:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T16:00:00",
          "filled_temp_c": 6.18,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 6.2,
              "bias_c": -0.016,
              "adjusted_temp_c": 6.184,
              "source_datetime": "2026-06-01T16:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 5.3,
              "bias_c": 0.865,
              "adjusted_temp_c": 6.165,
              "source_datetime": "2026-06-01T16:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T17:00:00",
          "filled_temp_c": 5.5,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 5.5,
              "bias_c": -0.016,
              "adjusted_temp_c": 5.484,
              "source_datetime": "2026-06-01T17:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 5.6,
              "bias_c": 0.866,
              "adjusted_temp_c": 6.466,
              "source_datetime": "2026-06-01T17:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T18:00:00",
          "filled_temp_c": 4.2,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 4.2,
              "bias_c": -0.016,
              "adjusted_temp_c": 4.184,
              "source_datetime": "2026-06-01T18:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 4.7,
              "bias_c": 0.812,
              "adjusted_temp_c": 5.512,
              "source_datetime": "2026-06-01T18:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-01T19:00:00",
          "filled_temp_c": 3.6,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 3.6,
              "bias_c": -0.015,
              "adjusted_temp_c": 3.585,
              "source_datetime": "2026-06-01T19:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 3.8,
              "bias_c": 0.743,
              "adjusted_temp_c": 4.543,
              "source_datetime": "2026-06-01T19:30",
              "method": "exact_hour_spatial"
            }
          ]
        }
      ],
      "not_filled_examples": [
        {
          "datetime": "2026-03-01T00:00:00",
          "hour_key": "2026-03-01T00",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T01:00:00",
          "hour_key": "2026-03-01T01",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T02:00:00",
          "hour_key": "2026-03-01T02",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T03:00:00",
          "hour_key": "2026-03-01T03",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T04:00:00",
          "hour_key": "2026-03-01T04",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T05:00:00",
          "hour_key": "2026-03-01T05",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T06:00:00",
          "hour_key": "2026-03-01T06",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T07:00:00",
          "hour_key": "2026-03-01T07",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T08:00:00",
          "hour_key": "2026-03-01T08",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T09:00:00",
          "hour_key": "2026-03-01T09",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T10:00:00",
          "hour_key": "2026-03-01T10",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T11:00:00",
          "hour_key": "2026-03-01T11",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T12:00:00",
          "hour_key": "2026-03-01T12",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T13:00:00",
          "hour_key": "2026-03-01T13",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T14:00:00",
          "hour_key": "2026-03-01T14",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T15:00:00",
          "hour_key": "2026-03-01T15",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T16:00:00",
          "hour_key": "2026-03-01T16",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T17:00:00",
          "hour_key": "2026-03-01T17",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T18:00:00",
          "hour_key": "2026-03-01T18",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        },
        {
          "datetime": "2026-03-01T19:00:00",
          "hour_key": "2026-03-01T19",
          "reason": "no_exact_spatial_or_temporal_temperature_candidate"
        }
      ],
      "notes": [
        "Only temp_c was backfilled.",
        "Every filled hourly value is flagged with quality_flags and a gapfill metadata object.",
        "RH, dew point, precipitation amount, wind, weather text, and wetness inputs were not filled.",
        "Exact-hour spatial gapfill is preferred. If all nearby stations are also missing for the same hour, a same-hour recent temperature estimate is used and explicitly flagged.",
        "Temporal estimates should be interpreted as operational imputation for temperature-based model continuity, not as observed weather."
      ]
    },
    "temperature_gapfill_note": "Missing temp_c values are backfilled as standard using tiered temperature-only gapfill. Backfilled or estimated temperature hours are flagged and graphed separately."
  },
  "site_or_station_id": "deerlake",
  "site_or_station_name": "Deer Lake A",
  "site_or_station_type": "weather_station",
  "weather_station_id": "deerlake",
  "weather_station_name": "Deer Lake A",
  "weather_station_distance_km": 0,
  "weather_station_selection": {
    "status": "ok",
    "method": "direct_weather_station",
    "model": "delia",
    "selected_station_id": "deerlake",
    "selected_station_name": "Deer Lake A",
    "distance_km": 0,
    "candidate_stations": [
      {
        "station_id": "deerlake",
        "name": "Deer Lake A",
        "distance_km": 0,
        "eligible": true,
        "reasons": []
      }
    ]
  },
  "selected_model": "delia",
  "field_observations": [],
  "forecast": {
    "status": "available",
    "record_count": 24,
    "start": "2026-07-03T14:00",
    "end": "2026-07-04T13:00",
    "model": "delia",
    "forecast_type": "temperature_dd_projection",
    "outlook": "Forecast temperatures project the next Delia threshold (first_generation_peak at 220 DD) around 2026-07-03.",
    "next_threshold": {
      "name": "first_generation_peak",
      "dd": 220
    },
    "projected_next_threshold_date": "2026-07-03",
    "projected_dd_added": 31.7,
    "projected_cumulative_dd_end": 245.11,
    "timeline": [
      {
        "date": "2026-07-03",
        "type": "forecast",
        "forecast_daily_dd": 18.1,
        "forecast_hourly_dd_experimental": 7.62,
        "projected_cumulative_dd": 231.51,
        "tmin_c": 20.0,
        "tmax_c": 25.0,
        "valid_hour_count": 10
      },
      {
        "date": "2026-07-04",
        "type": "forecast",
        "forecast_daily_dd": 13.6,
        "forecast_hourly_dd_experimental": 7.43,
        "projected_cumulative_dd": 245.11,
        "tmin_c": 16.0,
        "tmax_c": 20.0,
        "valid_hour_count": 14
      }
    ]
  }
}
```


==========================================================================================
## FILE: data/models/deerlake/blight.json
==========================================================================================

```json
{
  "model": "blight",
  "model_version": "interim_blight_v2_wetness_decay",
  "common_name": "Potato late blight",
  "station_id": "deerlake",
  "method": "Smith Period plus RH/precipitation/dewpoint wetness proxy with risk decay",
  "status": "high",
  "risk": "high",
  "current_risk_index": 34,
  "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
  "data_quality": {
    "status": "warning",
    "skipped_weather_rows": 169,
    "notes": [
      "This is an interim potato late blight model pending local validation.",
      "Wetness is estimated from RH, precipitation, dewpoint spread, and weather text where available.",
      "Risk index may decline after dry/unfavourable days; it is not a fungicide recommendation by itself.",
      "Use field scouting, crop susceptibility, local disease presence, and label guidance before management action.",
      "Temperature-only network/temporal gapfill was applied where temp_c was missing.",
      "RH, dew point, precipitation amount, weather text, and wetness inputs were not backfilled or fabricated.",
      "If RH or other moisture inputs are missing, late blight risk may remain incomplete for those hours/days."
    ],
    "days_with_backfilled_temperature": 1,
    "temperature_gapfill": {
      "station_id": "deerlake",
      "status": "ok",
      "model_scope": "blight",
      "filled_temp_hours": 169,
      "visited_missing_temp_rows": 169,
      "unparseable_missing_temp_rows": 0,
      "remaining_missing_temp_after_backfill": 0,
      "method": "tiered_temperature_gapfill",
      "method_order": [
        "observed_target_temp",
        "exact_hour_spatial_idw",
        "target_same_hour_recent_mean",
        "donor_same_hour_recent_idw"
      ],
      "method_tally": {
        "exact_hour_spatial_idw": 49,
        "target_same_hour_recent_mean": 120,
        "donor_same_hour_recent_idw": 0
      },
      "max_distance_km": 250,
      "max_donors": 3,
      "bias_lookback_hours": 168,
      "temporal_lookback_days": 7,
      "idw_power": 2,
      "target_diagnostics": {
        "record_count": 720,
        "hour_map_count": 720,
        "parse_failures": 0,
        "usable_temp_records": 551,
        "first_hour": "2026-06-01T00",
        "last_hour": "2026-06-30T23"
      },
      "donor_station_ids_loaded_once": [
        "badger_aut",
        "cormack_rcs",
        "terra_nova_nat_park_cs",
        "winterland_branch_hill"
      ],
      "donor_diagnostics": {
        "badger_aut": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 169,
          "matching_target_missing_hours_with_temp": 49
        },
        "cormack_rcs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 169,
          "matching_target_missing_hours_with_temp": 49
        },
        "terra_nova_nat_park_cs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 169,
          "matching_target_missing_hours_with_temp": 49
        },
        "winterland_branch_hill": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 169,
          "matching_target_missing_hours_with_temp": 49
        }
      },
      "examples": [
        {
          "datetime": "2026-06-17T20:30",
          "filled_temp_c": 9.35,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 8.5,
              "bias_c": 0.826,
              "adjusted_temp_c": 9.326,
              "source_datetime": "2026-06-17T20:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 10.5,
              "bias_c": 0.324,
              "adjusted_temp_c": 10.824,
              "source_datetime": "2026-06-17T20:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T00:30",
          "filled_temp_c": 12.31,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 11.7,
              "bias_c": 0.631,
              "adjusted_temp_c": 12.331,
              "source_datetime": "2026-06-24T00:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 11.5,
              "bias_c": -0.225,
              "adjusted_temp_c": 11.275,
              "source_datetime": "2026-06-24T00:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T01:30",
          "filled_temp_c": 11.92,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 11.3,
              "bias_c": 0.632,
              "adjusted_temp_c": 11.933,
              "source_datetime": "2026-06-24T01:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 11.1,
              "bias_c": -0.196,
              "adjusted_temp_c": 10.904,
              "source_datetime": "2026-06-24T01:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T02:30",
          "filled_temp_c": 11.72,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 11.1,
              "bias_c": 0.633,
              "adjusted_temp_c": 11.733,
              "source_datetime": "2026-06-24T02:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 10.8,
              "bias_c": -0.169,
              "adjusted_temp_c": 10.631,
              "source_datetime": "2026-06-24T02:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T03:30",
          "filled_temp_c": 11.51,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 10.9,
              "bias_c": 0.634,
              "adjusted_temp_c": 11.534,
              "source_datetime": "2026-06-24T03:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 10.2,
              "bias_c": -0.141,
              "adjusted_temp_c": 10.059,
              "source_datetime": "2026-06-24T03:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T04:30",
          "filled_temp_c": 11.22,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 10.6,
              "bias_c": 0.638,
              "adjusted_temp_c": 11.238,
              "source_datetime": "2026-06-24T04:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 10.1,
              "bias_c": -0.117,
              "adjusted_temp_c": 9.983,
              "source_datetime": "2026-06-24T04:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T05:30",
          "filled_temp_c": 11.42,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 10.8,
              "bias_c": 0.641,
              "adjusted_temp_c": 11.441,
              "source_datetime": "2026-06-24T05:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 10.1,
              "bias_c": -0.097,
              "adjusted_temp_c": 10.003,
              "source_datetime": "2026-06-24T05:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T06:30",
          "filled_temp_c": 11.62,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 11.0,
              "bias_c": 0.642,
              "adjusted_temp_c": 11.642,
              "source_datetime": "2026-06-24T06:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 10.2,
              "bias_c": -0.081,
              "adjusted_temp_c": 10.119,
              "source_datetime": "2026-06-24T06:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T07:30",
          "filled_temp_c": 11.72,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 11.1,
              "bias_c": 0.643,
              "adjusted_temp_c": 11.743,
              "source_datetime": "2026-06-24T07:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 10.1,
              "bias_c": -0.066,
              "adjusted_temp_c": 10.034,
              "source_datetime": "2026-06-24T07:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T08:30",
          "filled_temp_c": 12.02,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 11.4,
              "bias_c": 0.645,
              "adjusted_temp_c": 12.045,
              "source_datetime": "2026-06-24T08:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 10.7,
              "bias_c": -0.051,
              "adjusted_temp_c": 10.649,
              "source_datetime": "2026-06-24T08:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T09:30",
          "filled_temp_c": 12.32,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 11.7,
              "bias_c": 0.646,
              "adjusted_temp_c": 12.346,
              "source_datetime": "2026-06-24T09:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 10.9,
              "bias_c": -0.038,
              "adjusted_temp_c": 10.862,
              "source_datetime": "2026-06-24T09:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T10:30",
          "filled_temp_c": 10.76,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 10.1,
              "bias_c": 0.644,
              "adjusted_temp_c": 10.744,
              "source_datetime": "2026-06-24T10:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 11.8,
              "bias_c": -0.03,
              "adjusted_temp_c": 11.77,
              "source_datetime": "2026-06-24T10:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T11:30",
          "filled_temp_c": 11.06,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 10.4,
              "bias_c": 0.641,
              "adjusted_temp_c": 11.041,
              "source_datetime": "2026-06-24T11:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 12.2,
              "bias_c": -0.038,
              "adjusted_temp_c": 12.162,
              "source_datetime": "2026-06-24T11:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T12:30",
          "filled_temp_c": 11.06,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 10.4,
              "bias_c": 0.641,
              "adjusted_temp_c": 11.041,
              "source_datetime": "2026-06-24T12:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 12.3,
              "bias_c": -0.043,
              "adjusted_temp_c": 12.257,
              "source_datetime": "2026-06-24T12:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T13:30",
          "filled_temp_c": 10.76,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 10.1,
              "bias_c": 0.639,
              "adjusted_temp_c": 10.739,
              "source_datetime": "2026-06-24T13:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 12.4,
              "bias_c": -0.046,
              "adjusted_temp_c": 12.354,
              "source_datetime": "2026-06-24T13:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T14:30",
          "filled_temp_c": 10.17,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 9.5,
              "bias_c": 0.637,
              "adjusted_temp_c": 10.137,
              "source_datetime": "2026-06-24T14:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 12.3,
              "bias_c": -0.05,
              "adjusted_temp_c": 12.25,
              "source_datetime": "2026-06-24T14:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T15:30",
          "filled_temp_c": 9.97,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 9.3,
              "bias_c": 0.635,
              "adjusted_temp_c": 9.935,
              "source_datetime": "2026-06-24T15:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 12.3,
              "bias_c": -0.06,
              "adjusted_temp_c": 12.24,
              "source_datetime": "2026-06-24T15:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T16:30",
          "filled_temp_c": 10.06,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 9.4,
              "bias_c": 0.629,
              "adjusted_temp_c": 10.029,
              "source_datetime": "2026-06-24T16:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 12.4,
              "bias_c": -0.077,
              "adjusted_temp_c": 12.323,
              "source_datetime": "2026-06-24T16:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T17:30",
          "filled_temp_c": 9.76,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 9.1,
              "bias_c": 0.62,
              "adjusted_temp_c": 9.72,
              "source_datetime": "2026-06-24T17:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 12.2,
              "bias_c": -0.106,
              "adjusted_temp_c": 12.094,
              "source_datetime": "2026-06-24T17:30",
              "method": "exact_hour_spatial"
            }
          ]
        },
        {
          "datetime": "2026-06-24T18:30",
          "filled_temp_c": 9.84,
          "method": "exact_hour_spatial_idw",
          "candidates": [
            {
              "donor_id": "cormack_rcs",
              "donor_name": "Cormack RCS",
              "distance_km": 12.451,
              "raw_temp_c": 9.2,
              "bias_c": 0.611,
              "adjusted_temp_c": 9.811,
              "source_datetime": "2026-06-24T18:30",
              "method": "exact_hour_spatial"
            },
            {
              "donor_id": "badger_aut",
              "donor_name": "Badger (AUT)",
              "distance_km": 100.091,
              "raw_temp_c": 11.8,
              "bias_c": -0.13,
              "adjusted_temp_c": 11.67,
              "source_datetime": "2026-06-24T18:30",
              "method": "exact_hour_spatial"
            }
          ]
        }
      ],
      "not_filled_examples": [],
      "notes": [
        "Only temp_c was backfilled.",
        "Every filled hourly value is flagged with quality_flags and a gapfill metadata object.",
        "RH, dew point, precipitation amount, wind, weather text, and wetness inputs were not filled.",
        "Exact-hour spatial gapfill is preferred. If all nearby stations are also missing for the same hour, a same-hour recent temperature estimate is used and explicitly flagged.",
        "Temporal estimates should be interpreted as operational imputation for temperature-based model continuity, not as observed weather."
      ]
    }
  },
  "thresholds": {
    "rh_wet_threshold_percent": 90,
    "dewpoint_spread_wet_c": 1.0,
    "smith_min_temp_c": 10,
    "smith_rh_hours": 11,
    "min_hours_for_day": 18
  },
  "timeline": [
    {
      "date": "2026-06-01",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -2.6,
      "tavg_c": 4.17,
      "rh90_hours": 5,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 5,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": -1.82,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 4,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 5,
        "dewpoint_spread": 4
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-02",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -1.0,
      "tavg_c": 7.37,
      "rh90_hours": 3,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 3,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": -0.1,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 3
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-03",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -2.1,
      "tavg_c": 7.38,
      "rh90_hours": 2,
      "rain_or_fog_hours": 2,
      "wet_hours_proxy": 4,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": 4.75,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 2,
      "wetness_methods": {
        "rh90": 2,
        "weather_text": 2
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-04",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.7,
      "tavg_c": 14.5,
      "rh90_hours": 1,
      "rain_or_fog_hours": 3,
      "wet_hours_proxy": 3,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": 10.97,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 3,
      "wetness_methods": {
        "rh90": 1,
        "weather_text": 3
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-05",
      "type": "observed",
      "risk": 1,
      "daily_favourability": 1,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 2.8,
      "tavg_c": 9.4,
      "rh90_hours": 6,
      "rain_or_fog_hours": 7,
      "wet_hours_proxy": 7,
      "advisory": "Some wetness/favourability present. Continue monitoring.",
      "risk_index": 1,
      "risk_change": 1,
      "wet_tavg_c": 6.69,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 3,
      "weather_text_wet_hours": 7,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 3,
        "weather_text": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-06",
      "type": "observed",
      "risk": 2,
      "daily_favourability": 1,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -1.2,
      "tavg_c": 10.89,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 6,
      "advisory": "Some wetness/favourability present. Continue monitoring.",
      "risk_index": 2,
      "risk_change": 1,
      "wet_tavg_c": 0.55,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 3,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 3
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-07",
      "type": "observed",
      "risk": 7,
      "daily_favourability": 5,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.1,
      "tavg_c": 7.82,
      "rh90_hours": 14,
      "rain_or_fog_hours": 24,
      "wet_hours_proxy": 24,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 7,
      "risk_change": 5,
      "wet_tavg_c": 7.82,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 14,
      "weather_text_wet_hours": 24,
      "wetness_methods": {
        "weather_text": 24,
        "rh90": 14,
        "dewpoint_spread": 14
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-08",
      "type": "observed",
      "risk": 8,
      "daily_favourability": 1,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 3.3,
      "tavg_c": 7.24,
      "rh90_hours": 8,
      "rain_or_fog_hours": 5,
      "wet_hours_proxy": 8,
      "advisory": "Some wetness/favourability present. Continue monitoring.",
      "risk_index": 8,
      "risk_change": 1,
      "wet_tavg_c": 4.06,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 5,
      "weather_text_wet_hours": 5,
      "wetness_methods": {
        "rh90": 8,
        "dewpoint_spread": 5,
        "weather_text": 5
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-09",
      "type": "observed",
      "risk": 7,
      "daily_favourability": 0,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 4.7,
      "tavg_c": 14.03,
      "rh90_hours": 3,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 3,
      "advisory": "Conditions were less favourable and the risk index declined, but continue routine monitoring.",
      "risk_index": 7,
      "risk_change": -1,
      "wet_tavg_c": 4.8,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 3
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-10",
      "type": "observed",
      "risk": 5,
      "daily_favourability": 0,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 7.7,
      "tavg_c": 13.1,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "Conditions were less favourable and the risk index declined, but continue routine monitoring.",
      "risk_index": 5,
      "risk_change": -2,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-11",
      "type": "observed",
      "risk": 11,
      "daily_favourability": 6,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.5,
      "tavg_c": 10.21,
      "rh90_hours": 17,
      "rain_or_fog_hours": 18,
      "wet_hours_proxy": 19,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 11,
      "risk_change": 6,
      "wet_tavg_c": 8.76,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 13,
      "weather_text_wet_hours": 18,
      "wetness_methods": {
        "weather_text": 18,
        "rh90": 17,
        "dewpoint_spread": 13
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-12",
      "type": "observed",
      "risk": 12,
      "daily_favourability": 1,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 1.0,
      "tavg_c": 6.56,
      "rh90_hours": 8,
      "rain_or_fog_hours": 4,
      "wet_hours_proxy": 8,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 12,
      "risk_change": 1,
      "wet_tavg_c": 3.06,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 5,
      "weather_text_wet_hours": 4,
      "wetness_methods": {
        "rh90": 8,
        "dewpoint_spread": 5,
        "weather_text": 4
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-13",
      "type": "observed",
      "risk": 13,
      "daily_favourability": 1,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -1.5,
      "tavg_c": 7.43,
      "rh90_hours": 6,
      "rain_or_fog_hours": 3,
      "wet_hours_proxy": 9,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 13,
      "risk_change": 1,
      "wet_tavg_c": 2.17,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 6,
      "weather_text_wet_hours": 3,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 6,
        "weather_text": 3
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-14",
      "type": "observed",
      "risk": 14,
      "daily_favourability": 1,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.5,
      "tavg_c": 11.19,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 6,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 14,
      "risk_change": 1,
      "wet_tavg_c": 6.58,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-15",
      "type": "observed",
      "risk": 13,
      "daily_favourability": 0,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 4.4,
      "tavg_c": 12.72,
      "rh90_hours": 5,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 5,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 13,
      "risk_change": -1,
      "wet_tavg_c": 5.78,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 4,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 5,
        "dewpoint_spread": 4
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-16",
      "type": "observed",
      "risk": 16,
      "daily_favourability": 3,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 7.6,
      "tavg_c": 11.06,
      "rh90_hours": 3,
      "rain_or_fog_hours": 6,
      "wet_hours_proxy": 7,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 16,
      "risk_change": 3,
      "wet_tavg_c": 12.23,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 6,
      "wetness_methods": {
        "weather_text": 6,
        "rh90": 3
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-17",
      "type": "observed",
      "risk": 20,
      "daily_favourability": 4,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.5,
      "tavg_c": 9.25,
      "rh90_hours": 14,
      "rain_or_fog_hours": 11,
      "wet_hours_proxy": 14,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 20,
      "risk_change": 4,
      "wet_tavg_c": 7.46,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 10,
      "weather_text_wet_hours": 11,
      "wetness_methods": {
        "rh90": 14,
        "dewpoint_spread": 10,
        "weather_text": 11
      },
      "valid_hour_count": 23,
      "backfilled_temperature_count": 1,
      "has_backfilled_temperature": true
    },
    {
      "date": "2026-06-18",
      "type": "observed",
      "risk": 22,
      "daily_favourability": 2,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 7.5,
      "tavg_c": 13.84,
      "rh90_hours": 6,
      "rain_or_fog_hours": 3,
      "wet_hours_proxy": 6,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 22,
      "risk_change": 2,
      "wet_tavg_c": 7.85,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 5,
      "weather_text_wet_hours": 3,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 5,
        "weather_text": 3
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-19",
      "type": "observed",
      "risk": 27,
      "daily_favourability": 5,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.0,
      "tavg_c": 9.8,
      "rh90_hours": 22,
      "rain_or_fog_hours": 13,
      "wet_hours_proxy": 22,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 27,
      "risk_change": 5,
      "wet_tavg_c": 9.72,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 18,
      "weather_text_wet_hours": 13,
      "wetness_methods": {
        "rh90": 22,
        "dewpoint_spread": 18,
        "weather_text": 13
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-20",
      "type": "observed",
      "risk": 32,
      "daily_favourability": 5,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.5,
      "tavg_c": 8.55,
      "rh90_hours": 24,
      "rain_or_fog_hours": 21,
      "wet_hours_proxy": 24,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 32,
      "risk_change": 5,
      "wet_tavg_c": 8.55,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 21,
      "weather_text_wet_hours": 21,
      "wetness_methods": {
        "rh90": 24,
        "dewpoint_spread": 21,
        "weather_text": 21
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-21",
      "type": "observed",
      "risk": 36,
      "daily_favourability": 4,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.3,
      "tavg_c": 9.52,
      "rh90_hours": 15,
      "rain_or_fog_hours": 12,
      "wet_hours_proxy": 22,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 36,
      "risk_change": 4,
      "wet_tavg_c": 9.41,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 8,
      "weather_text_wet_hours": 12,
      "wetness_methods": {
        "rh90": 15,
        "dewpoint_spread": 8,
        "weather_text": 12
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-22",
      "type": "observed",
      "risk": 35,
      "daily_favourability": 0,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.7,
      "tavg_c": 12.68,
      "rh90_hours": 5,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 5,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 35,
      "risk_change": -1,
      "wet_tavg_c": 7.02,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 2,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 5,
        "dewpoint_spread": 2
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-23",
      "type": "observed",
      "risk": 34,
      "daily_favourability": 0,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 3.1,
      "tavg_c": 15.39,
      "rh90_hours": 5,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 5,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 34,
      "risk_change": -1,
      "wet_tavg_c": 4.58,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 2,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 5,
        "dewpoint_spread": 2
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    }
  ],
  "site_or_station_id": "deerlake",
  "site_or_station_name": "Deer Lake A",
  "site_or_station_type": "weather_station",
  "weather_station_id": "deerlake",
  "weather_station_name": "Deer Lake A",
  "weather_station_distance_km": 0,
  "weather_station_selection": {
    "status": "ok",
    "method": "direct_weather_station",
    "model": "blight",
    "selected_station_id": "deerlake",
    "selected_station_name": "Deer Lake A",
    "distance_km": 0,
    "candidate_stations": [
      {
        "station_id": "deerlake",
        "name": "Deer Lake A",
        "distance_km": 0,
        "eligible": true,
        "reasons": []
      }
    ]
  },
  "selected_model": "blight",
  "forecast": {
    "status": "available",
    "record_count": 24,
    "start": "2026-07-03T14:00",
    "end": "2026-07-04T13:00",
    "model": "blight",
    "forecast_type": "not_available_from_citypage_source",
    "outlook": "Blight forecast is not enabled from ECCC Citypage forecast data because relative humidity, dew point, and precipitation amount are not available in this forecast source.",
    "timeline": []
  }
}
```


==========================================================================================
## FILE: data/forecast_blight/deerlake/hrdps_blight_forecast.json
==========================================================================================

```json
{
  "target_id": "deerlake",
  "source": "eccc_hrdps_geomet_wms",
  "status": "available",
  "forecast_type": "hrdps_moisture_temperature_blight_projection",
  "generated_at": "2026-07-03T14:50:56Z",
  "lat": 49.21,
  "lon": -57.39,
  "forecast_hours_requested": 48,
  "forecast_hour_records": 1,
  "outlook": "low_not_favourable",
  "records": [
    {
      "datetime": null,
      "forecast_hour": null,
      "temp_c": 0.0,
      "rh": 0.0,
      "dewpoint_c": 0.0,
      "precip_mm": 0.0,
      "wind_speed_kmh": 0.0,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": []
    }
  ],
  "timeline": [],
  "raw_samples": {
    "temp_c": {
      "layer": "HRDPS.CONTINENTAL_TT",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_TT'\n  Feature 0: \n    x = '-57.395035'\n    y = '49.212519'\n    value_0 = '18.250025'\n    value_list = '18.250025'\n    class = '15 20'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "rh": {
      "layer": "HRDPS.CONTINENTAL_HR",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_HR'\n  Feature 0: \n    x = '-57.395035'\n    y = '49.212519'\n    value_0 = '84.54818'\n    value_list = '84.54818'\n    class = '80 - 85'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "dewpoint_c": {
      "layer": "HRDPS.CONTINENTAL_TD",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_TD'\n  Feature 0: \n    x = '-57.395035'\n    y = '49.212519'\n    value_0 = '15.611841'\n    value_list = '15.611841'\n    class = '14 - 16'\n    red = '254'\n    green = '251'\n    blue = '201'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "precip_mm": {
      "layer": "HRDPS.CONTINENTAL_PR",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_PR'\n  Feature 0: \n    x = '-57.395035'\n    y = '49.212519'\n    value_0 = '0.0222375'\n    value_list = '0.0222375'\n    class = '0.0'\n    red = '0'\n    green = '0'\n    blue = '0'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "wind_speed_kmh": {
      "layer": "HRDPS.CONTINENTAL_WSPD",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_WSPD'\n  Feature 0: \n    x = '-57.395035'\n    y = '49.212519'\n    value_0 = '0.53611577'\n    value_list = '0.53611577'\n    class = '0 - 5 kts'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    }
  },
  "data_quality": {
    "status": "available",
    "record_count": 1,
    "temp_records": 1,
    "rh_records": 1,
    "dewpoint_records": 1,
    "precip_records": 1,
    "wind_records": 1,
    "layer_diagnostics": {
      "temp_c": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_TT",
        "layer_title": "HRDPS.CONTINENTAL - Air temperature at 2m above ground [\u00b0C]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "rh": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_HR",
        "layer_title": "HRDPS.CONTINENTAL - Relative humidity at 2m above ground [%]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "dewpoint_c": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_TD",
        "layer_title": "HRDPS.CONTINENTAL - Dew point temperature at 2m above ground [\u00b0C]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "precip_mm": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_PR",
        "layer_title": "HRDPS.CONTINENTAL - Precipitation accumulation [mm]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "wind_speed_kmh": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_WSPD",
        "layer_title": "HRDPS.CONTINENTAL - Wind speed at 10m above surface [m/s]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      }
    },
    "notes": [
      "HRDPS forecast is intended for late blight weather-favourability projection.",
      "This forecast is not based on Environment Canada Citypage humidex.",
      "Humidex is not used as a direct blight predictor.",
      "Risk scoring is a prototype Smith-period-style weather favourability screen, not a locally validated DSS."
    ]
  },
  "limitations": [
    "Prototype forecast; not yet locally validated for Newfoundland potato late blight decisions.",
    "Uses HRDPS point-extracted gridded forecast values.",
    "Late blight risk assumes inoculum may be present; weather favourability alone does not confirm disease presence.",
    "Humidex is not used as a disease input.",
    "RH, dew point, precipitation and wetness availability depend on layer discovery and GetFeatureInfo support."
  ]
}
```


==========================================================================================
## FILE: data/models/cormack_rcs/delia.json
==========================================================================================

```json
{
  "model": "delia_radicum",
  "common_name": "Cabbage root maggot",
  "scientific_name": "Delia radicum",
  "crop": "cabbage",
  "status": "first emergence",
  "risk": "early_emergence",
  "activity": "early adult emergence possible",
  "season_start_rule": "March 1",
  "season_start_date": "2026-03-01",
  "first_weather_date_used": "2026-06-01",
  "latest_weather_date": "2026-06-30",
  "seasonal_weather_coverage_complete": false,
  "base_temp_c": 4.0,
  "current_cumulative_dd": 177.987,
  "current_cumulative_dd_base4c": 177.987,
  "current_cumulative_dd_base43f": 121.769,
  "spring_emergence_status": {
    "stage": "first emergence",
    "activity": "early adult emergence possible",
    "risk": "early_emergence"
  },
  "generation_status": {
    "generation_stage": "before 1st generation adult threshold",
    "current_generation": 0,
    "last_generation_event": null,
    "next_generation_event": {
      "dd": 300,
      "generation": 1,
      "label": "1st generation adults",
      "short_label": "Gen 1 adults"
    },
    "next_generation_dd_remaining": 178.2
  },
  "threshold_reference_lines": [
    {
      "dd": 161,
      "label": "First emergence / ~1%",
      "short_label": "~1%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 204,
      "label": "~25% adult emergence",
      "short_label": "25%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 251,
      "label": "~50% / peak spring flight",
      "short_label": "50% / peak",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 304,
      "label": "~75% adult emergence",
      "short_label": "75%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 387,
      "label": "~95% adult emergence",
      "short_label": "95%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    }
  ],
  "generation_threshold_reference_lines": [
    {
      "dd": 300,
      "generation": 1,
      "label": "1st generation adults",
      "short_label": "Gen 1 adults"
    },
    {
      "dd": 1476,
      "generation": 2,
      "label": "2nd generation peak / egg laying",
      "short_label": "Gen 2 peak"
    },
    {
      "dd": 2652,
      "generation": 3,
      "label": "3rd generation peak / egg laying",
      "short_label": "Gen 3 peak"
    }
  ],
  "threshold_crossings": [
    {
      "date": "2026-06-28",
      "track": "spring_emergence_base4c",
      "dd": 161,
      "label": "First emergence / ~1%"
    }
  ],
  "threshold_reference_note": "Reference lines show approximate Delia radicum/cabbage root maggot adult emergence thresholds in degree-days. They are displayed for timing interpretation and should be used with field scouting.",
  "advisory": "Cabbage root maggot / Delia radicum seasonal DD from March 1: 178.0 DD base 4\u00b0C for spring emergence timing, and 121.8 DD base 43\u00b0F for generation-stage timing. Spring emergence stage: first emergence. Generation stage: before 1st generation adult threshold. Use with field scouting, traps, crop stage, and confirmed observations. Seasonal weather coverage does not start on March 1, so the seasonal DD value is incomplete unless earlier weather has been added.",
  "timeline": [
    {
      "date": "2026-06-01",
      "daily_dd_base4c": 1.012,
      "daily_dd_base43f": 0.305,
      "daily_dd": 1.012,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 1.012,
      "cumulative_dd_base43f": 0.305,
      "cumulative_dd": 1.012,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 299.7,
      "type": "observed"
    },
    {
      "date": "2026-06-02",
      "daily_dd_base4c": 3.446,
      "daily_dd_base43f": 2.173,
      "daily_dd": 3.446,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 4.458,
      "cumulative_dd_base43f": 2.478,
      "cumulative_dd": 4.458,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 297.5,
      "type": "observed"
    },
    {
      "date": "2026-06-03",
      "daily_dd_base4c": 3.596,
      "daily_dd_base43f": 2.084,
      "daily_dd": 3.596,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 8.054,
      "cumulative_dd_base43f": 4.562,
      "cumulative_dd": 8.054,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 295.4,
      "type": "observed"
    },
    {
      "date": "2026-06-04",
      "daily_dd_base4c": 9.35,
      "daily_dd_base43f": 7.299,
      "daily_dd": 9.35,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 17.404,
      "cumulative_dd_base43f": 11.861,
      "cumulative_dd": 17.404,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 288.1,
      "type": "observed"
    },
    {
      "date": "2026-06-05",
      "daily_dd_base4c": 3.692,
      "daily_dd_base43f": 1.956,
      "daily_dd": 3.692,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 21.096,
      "cumulative_dd_base43f": 13.817,
      "cumulative_dd": 21.096,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 286.2,
      "type": "observed"
    },
    {
      "date": "2026-06-06",
      "daily_dd_base4c": 7.287,
      "daily_dd_base43f": 5.584,
      "daily_dd": 7.287,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 28.383,
      "cumulative_dd_base43f": 19.401,
      "cumulative_dd": 28.383,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 280.6,
      "type": "observed"
    },
    {
      "date": "2026-06-07",
      "daily_dd_base4c": 2.592,
      "daily_dd_base43f": 0.52,
      "daily_dd": 2.592,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 30.975,
      "cumulative_dd_base43f": 19.921,
      "cumulative_dd": 30.975,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 280.1,
      "type": "observed"
    },
    {
      "date": "2026-06-08",
      "daily_dd_base4c": 2.483,
      "daily_dd_base43f": 1.27,
      "daily_dd": 2.483,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 33.458,
      "cumulative_dd_base43f": 21.191,
      "cumulative_dd": 33.458,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 278.8,
      "type": "observed"
    },
    {
      "date": "2026-06-09",
      "daily_dd_base4c": 9.896,
      "daily_dd_base43f": 8.074,
      "daily_dd": 9.896,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 43.354,
      "cumulative_dd_base43f": 29.265,
      "cumulative_dd": 43.354,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 270.7,
      "type": "observed"
    },
    {
      "date": "2026-06-10",
      "daily_dd_base4c": 7.813,
      "daily_dd_base43f": 5.701,
      "daily_dd": 7.813,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 51.167,
      "cumulative_dd_base43f": 34.966,
      "cumulative_dd": 51.167,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 265.0,
      "type": "observed"
    },
    {
      "date": "2026-06-11",
      "daily_dd_base4c": 5.6,
      "daily_dd_base43f": 3.684,
      "daily_dd": 5.6,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 56.767,
      "cumulative_dd_base43f": 38.65,
      "cumulative_dd": 56.767,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 261.4,
      "type": "observed"
    },
    {
      "date": "2026-06-12",
      "daily_dd_base4c": 2.075,
      "daily_dd_base43f": 1.158,
      "daily_dd": 2.075,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 58.842,
      "cumulative_dd_base43f": 39.808,
      "cumulative_dd": 58.842,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 260.2,
      "type": "observed"
    },
    {
      "date": "2026-06-13",
      "daily_dd_base4c": 3.733,
      "daily_dd_base43f": 2.214,
      "daily_dd": 3.733,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 62.575,
      "cumulative_dd_base43f": 42.022,
      "cumulative_dd": 62.575,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 258.0,
      "type": "observed"
    },
    {
      "date": "2026-06-14",
      "daily_dd_base4c": 6.392,
      "daily_dd_base43f": 4.4,
      "daily_dd": 6.392,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 68.967,
      "cumulative_dd_base43f": 46.422,
      "cumulative_dd": 68.967,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 253.6,
      "type": "observed"
    },
    {
      "date": "2026-06-15",
      "daily_dd_base4c": 8.121,
      "daily_dd_base43f": 6.04,
      "daily_dd": 8.121,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 77.088,
      "cumulative_dd_base43f": 52.462,
      "cumulative_dd": 77.088,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 247.5,
      "type": "observed"
    },
    {
      "date": "2026-06-16",
      "daily_dd_base4c": 5.642,
      "daily_dd_base43f": 3.531,
      "daily_dd": 5.642,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 82.73,
      "cumulative_dd_base43f": 55.993,
      "cumulative_dd": 82.73,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 244.0,
      "type": "observed"
    },
    {
      "date": "2026-06-17",
      "daily_dd_base4c": 4.308,
      "daily_dd_base43f": 2.199,
      "daily_dd": 4.308,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 87.038,
      "cumulative_dd_base43f": 58.192,
      "cumulative_dd": 87.038,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 241.8,
      "type": "observed"
    },
    {
      "date": "2026-06-18",
      "daily_dd_base4c": 8.954,
      "daily_dd_base43f": 6.843,
      "daily_dd": 8.954,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 95.992,
      "cumulative_dd_base43f": 65.035,
      "cumulative_dd": 95.992,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 235.0,
      "type": "observed"
    },
    {
      "date": "2026-06-19",
      "daily_dd_base4c": 5.3,
      "daily_dd_base43f": 3.189,
      "daily_dd": 5.3,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 101.292,
      "cumulative_dd_base43f": 68.224,
      "cumulative_dd": 101.292,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 231.8,
      "type": "observed"
    },
    {
      "date": "2026-06-20",
      "daily_dd_base4c": 4.204,
      "daily_dd_base43f": 2.098,
      "daily_dd": 4.204,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 105.496,
      "cumulative_dd_base43f": 70.322,
      "cumulative_dd": 105.496,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 229.7,
      "type": "observed"
    },
    {
      "date": "2026-06-21",
      "daily_dd_base4c": 4.808,
      "daily_dd_base43f": 2.729,
      "daily_dd": 4.808,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 110.304,
      "cumulative_dd_base43f": 73.051,
      "cumulative_dd": 110.304,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 226.9,
      "type": "observed"
    },
    {
      "date": "2026-06-22",
      "daily_dd_base4c": 8.004,
      "daily_dd_base43f": 5.893,
      "daily_dd": 8.004,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 118.308,
      "cumulative_dd_base43f": 78.944,
      "cumulative_dd": 118.308,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 221.1,
      "type": "observed"
    },
    {
      "date": "2026-06-23",
      "daily_dd_base4c": 11.029,
      "daily_dd_base43f": 8.952,
      "daily_dd": 11.029,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 129.337,
      "cumulative_dd_base43f": 87.896,
      "cumulative_dd": 129.337,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 212.1,
      "type": "observed"
    },
    {
      "date": "2026-06-24",
      "daily_dd_base4c": 6.125,
      "daily_dd_base43f": 4.014,
      "daily_dd": 6.125,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 135.462,
      "cumulative_dd_base43f": 91.91,
      "cumulative_dd": 135.462,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 208.1,
      "type": "observed"
    },
    {
      "date": "2026-06-25",
      "daily_dd_base4c": 6.908,
      "daily_dd_base43f": 4.797,
      "daily_dd": 6.908,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 142.37,
      "cumulative_dd_base43f": 96.707,
      "cumulative_dd": 142.37,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 203.3,
      "type": "observed"
    },
    {
      "date": "2026-06-26",
      "daily_dd_base4c": 6.625,
      "daily_dd_base43f": 4.514,
      "daily_dd": 6.625,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 148.995,
      "cumulative_dd_base43f": 101.221,
      "cumulative_dd": 148.995,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 198.8,
      "type": "observed"
    },
    {
      "date": "2026-06-27",
      "daily_dd_base4c": 6.815,
      "daily_dd_base43f": 4.704,
      "daily_dd": 6.815,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 155.81,
      "cumulative_dd_base43f": 105.925,
      "cumulative_dd": 155.81,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 194.1,
      "type": "observed"
    },
    {
      "date": "2026-06-28",
      "daily_dd_base4c": 7.189,
      "daily_dd_base43f": 5.078,
      "daily_dd": 7.189,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 162.999,
      "cumulative_dd_base43f": 111.003,
      "cumulative_dd": 162.999,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 189.0,
      "type": "observed"
    },
    {
      "date": "2026-06-29",
      "daily_dd_base4c": 7.528,
      "daily_dd_base43f": 5.417,
      "daily_dd": 7.528,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 170.527,
      "cumulative_dd_base43f": 116.42,
      "cumulative_dd": 170.527,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 183.6,
      "type": "observed"
    },
    {
      "date": "2026-06-30",
      "daily_dd_base4c": 7.46,
      "daily_dd_base43f": 5.349,
      "daily_dd": 7.46,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 177.987,
      "cumulative_dd_base43f": 121.769,
      "cumulative_dd": 177.987,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 178.2,
      "type": "observed"
    }
  ],
  "data_quality": {
    "status": "warning",
    "season_start_date": "2026-03-01",
    "first_weather_date_used": "2026-06-01",
    "latest_weather_date": "2026-06-30",
    "seasonal_weather_coverage_complete": false,
    "seasonal_hourly_records": 720,
    "usable_temperature_records": 720,
    "missing_temperature_records": 0,
    "backfilled_temperature_records": 120,
    "temperature_gapfill_method_tally": {
      "target_same_hour_recent_mean": 120
    },
    "notes": [
      "Delia degree-day accumulation starts on March 1: 2026-03-01.",
      "Spring emergence track uses base 4.0\u00b0C.",
      "Generation-stage track uses base 43\u00b0F / 6.111\u00b0C.",
      "Hourly degree-days are calculated as max(temp_c - base_temp_c, 0) / 24 and summed by day.",
      "Backfilled or estimated temperature values are included in DD accumulation but flagged in timeline and data quality.",
      "Weather coverage starts on 2026-06-01, after the March 1 season start. Cumulative DD is incomplete unless earlier seasonal weather is added.",
      "120 seasonal hourly temperature value(s) were backfilled or estimated and are flagged."
    ],
    "days_with_backfilled_temperature": 5,
    "seasonal_weather": {
      "status": "incomplete",
      "download_status": "failed",
      "download_error": "HTTP Error 404: Not Found",
      "source_url": "https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8401295_2026_P1H.csv",
      "season_start_date": "2026-03-01",
      "first_record_date": "2026-06-01",
      "last_record_date": "2026-06-30",
      "seasonal_records_downloaded": 0,
      "current_records_merged": 720,
      "merged_records": 720,
      "coverage_complete_from_march_1": false,
      "notes": [
        "Seasonal weather is used for Delia degree-day accumulation.",
        "Current weather records are merged by normalized hour key as fallback/refresh records.",
        "Seasonal ECCC records are preferred over overlapping current records.",
        "Temperature gapfill is applied later by network_gapfill.py.",
        "If coverage_complete_from_march_1 is false, Delia seasonal DD remains incomplete."
      ]
    },
    "temperature_gapfill": {
      "station_id": "cormack_rcs",
      "status": "ok",
      "model_scope": "delia",
      "filled_temp_hours": 120,
      "visited_missing_temp_rows": 120,
      "unparseable_missing_temp_rows": 0,
      "remaining_missing_temp_after_backfill": 0,
      "method": "tiered_temperature_gapfill",
      "method_order": [
        "observed_target_temp",
        "exact_hour_spatial_idw",
        "target_same_hour_recent_mean",
        "donor_same_hour_recent_idw"
      ],
      "method_tally": {
        "exact_hour_spatial_idw": 0,
        "target_same_hour_recent_mean": 120,
        "donor_same_hour_recent_idw": 0
      },
      "max_distance_km": 250,
      "max_donors": 3,
      "bias_lookback_hours": 168,
      "temporal_lookback_days": 7,
      "idw_power": 2,
      "target_diagnostics": {
        "record_count": 720,
        "hour_map_count": 720,
        "parse_failures": 0,
        "usable_temp_records": 600,
        "first_hour": "2026-06-01T00",
        "last_hour": "2026-06-30T23"
      },
      "donor_station_ids_loaded_once": [
        "badger_aut",
        "deerlake",
        "terra_nova_nat_park_cs",
        "winterland_branch_hill"
      ],
      "donor_diagnostics": {
        "badger_aut": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "deerlake": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 551,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "terra_nova_nat_park_cs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "winterland_branch_hill": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        }
      },
      "examples": [
        {
          "datetime": "2026-06-26T00:00:00",
          "filled_temp_c": 8.86,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.857,
              "raw_temp_c": 8.857,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T00:00:00",
                  "temp_c": 8.5
                },
                {
                  "datetime": "2026-06-24T00:00:00",
                  "temp_c": 11.7
                },
                {
                  "datetime": "2026-06-23T00:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-22T00:00:00",
                  "temp_c": 6.9
                },
                {
                  "datetime": "2026-06-21T00:00:00",
                  "temp_c": 6.0
                },
                {
                  "datetime": "2026-06-20T00:00:00",
                  "temp_c": 10.3
                },
                {
                  "datetime": "2026-06-19T00:00:00",
                  "temp_c": 8.5
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T01:00:00",
          "filled_temp_c": 8.61,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.614,
              "raw_temp_c": 8.614,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T01:00:00",
                  "temp_c": 8.0
                },
                {
                  "datetime": "2026-06-24T01:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-23T01:00:00",
                  "temp_c": 10.2
                },
                {
                  "datetime": "2026-06-22T01:00:00",
                  "temp_c": 6.7
                },
                {
                  "datetime": "2026-06-21T01:00:00",
                  "temp_c": 6.0
                },
                {
                  "datetime": "2026-06-20T01:00:00",
                  "temp_c": 9.9
                },
                {
                  "datetime": "2026-06-19T01:00:00",
                  "temp_c": 8.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T02:00:00",
          "filled_temp_c": 7.9,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.9,
              "raw_temp_c": 7.9,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T02:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T02:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-23T02:00:00",
                  "temp_c": 6.5
                },
                {
                  "datetime": "2026-06-22T02:00:00",
                  "temp_c": 6.6
                },
                {
                  "datetime": "2026-06-21T02:00:00",
                  "temp_c": 5.9
                },
                {
                  "datetime": "2026-06-20T02:00:00",
                  "temp_c": 9.6
                },
                {
                  "datetime": "2026-06-19T02:00:00",
                  "temp_c": 7.9
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T03:00:00",
          "filled_temp_c": 7.6,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.6,
              "raw_temp_c": 7.6,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T03:00:00",
                  "temp_c": 7.5
                },
                {
                  "datetime": "2026-06-24T03:00:00",
                  "temp_c": 10.9
                },
                {
                  "datetime": "2026-06-23T03:00:00",
                  "temp_c": 6.1
                },
                {
                  "datetime": "2026-06-22T03:00:00",
                  "temp_c": 6.5
                },
                {
                  "datetime": "2026-06-21T03:00:00",
                  "temp_c": 5.9
                },
                {
                  "datetime": "2026-06-20T03:00:00",
                  "temp_c": 9.1
                },
                {
                  "datetime": "2026-06-19T03:00:00",
                  "temp_c": 7.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T04:00:00",
          "filled_temp_c": 7.33,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.329,
              "raw_temp_c": 7.329,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T04:00:00",
                  "temp_c": 7.4
                },
                {
                  "datetime": "2026-06-24T04:00:00",
                  "temp_c": 10.6
                },
                {
                  "datetime": "2026-06-23T04:00:00",
                  "temp_c": 5.3
                },
                {
                  "datetime": "2026-06-22T04:00:00",
                  "temp_c": 6.4
                },
                {
                  "datetime": "2026-06-21T04:00:00",
                  "temp_c": 6.0
                },
                {
                  "datetime": "2026-06-20T04:00:00",
                  "temp_c": 8.9
                },
                {
                  "datetime": "2026-06-19T04:00:00",
                  "temp_c": 6.7
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T05:00:00",
          "filled_temp_c": 7.84,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.843,
              "raw_temp_c": 7.843,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T05:00:00",
                  "temp_c": 7.5
                },
                {
                  "datetime": "2026-06-24T05:00:00",
                  "temp_c": 10.8
                },
                {
                  "datetime": "2026-06-23T05:00:00",
                  "temp_c": 7.3
                },
                {
                  "datetime": "2026-06-22T05:00:00",
                  "temp_c": 6.8
                },
                {
                  "datetime": "2026-06-21T05:00:00",
                  "temp_c": 6.4
                },
                {
                  "datetime": "2026-06-20T05:00:00",
                  "temp_c": 8.5
                },
                {
                  "datetime": "2026-06-19T05:00:00",
                  "temp_c": 7.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T06:00:00",
          "filled_temp_c": 8.8,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.8,
              "raw_temp_c": 8.8,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T06:00:00",
                  "temp_c": 8.0
                },
                {
                  "datetime": "2026-06-24T06:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-23T06:00:00",
                  "temp_c": 10.7
                },
                {
                  "datetime": "2026-06-22T06:00:00",
                  "temp_c": 7.9
                },
                {
                  "datetime": "2026-06-21T06:00:00",
                  "temp_c": 7.1
                },
                {
                  "datetime": "2026-06-20T06:00:00",
                  "temp_c": 8.4
                },
                {
                  "datetime": "2026-06-19T06:00:00",
                  "temp_c": 8.5
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T07:00:00",
          "filled_temp_c": 9.69,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 9.686,
              "raw_temp_c": 9.686,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T07:00:00",
                  "temp_c": 8.7
                },
                {
                  "datetime": "2026-06-24T07:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-23T07:00:00",
                  "temp_c": 13.9
                },
                {
                  "datetime": "2026-06-22T07:00:00",
                  "temp_c": 8.3
                },
                {
                  "datetime": "2026-06-21T07:00:00",
                  "temp_c": 8.4
                },
                {
                  "datetime": "2026-06-20T07:00:00",
                  "temp_c": 8.2
                },
                {
                  "datetime": "2026-06-19T07:00:00",
                  "temp_c": 9.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T08:00:00",
          "filled_temp_c": 10.87,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 10.871,
              "raw_temp_c": 10.871,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T08:00:00",
                  "temp_c": 10.2
                },
                {
                  "datetime": "2026-06-24T08:00:00",
                  "temp_c": 11.4
                },
                {
                  "datetime": "2026-06-23T08:00:00",
                  "temp_c": 15.8
                },
                {
                  "datetime": "2026-06-22T08:00:00",
                  "temp_c": 10.9
                },
                {
                  "datetime": "2026-06-21T08:00:00",
                  "temp_c": 10.0
                },
                {
                  "datetime": "2026-06-20T08:00:00",
                  "temp_c": 8.3
                },
                {
                  "datetime": "2026-06-19T08:00:00",
                  "temp_c": 9.5
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T09:00:00",
          "filled_temp_c": 11.77,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 11.771,
              "raw_temp_c": 11.771,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T09:00:00",
                  "temp_c": 11.4
                },
                {
                  "datetime": "2026-06-24T09:00:00",
                  "temp_c": 11.7
                },
                {
                  "datetime": "2026-06-23T09:00:00",
                  "temp_c": 18.0
                },
                {
                  "datetime": "2026-06-22T09:00:00",
                  "temp_c": 12.1
                },
                {
                  "datetime": "2026-06-21T09:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-20T09:00:00",
                  "temp_c": 8.2
                },
                {
                  "datetime": "2026-06-19T09:00:00",
                  "temp_c": 9.9
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T10:00:00",
          "filled_temp_c": 12.33,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.329,
              "raw_temp_c": 12.329,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T10:00:00",
                  "temp_c": 13.3
                },
                {
                  "datetime": "2026-06-24T10:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T10:00:00",
                  "temp_c": 19.3
                },
                {
                  "datetime": "2026-06-22T10:00:00",
                  "temp_c": 13.7
                },
                {
                  "datetime": "2026-06-21T10:00:00",
                  "temp_c": 11.2
                },
                {
                  "datetime": "2026-06-20T10:00:00",
                  "temp_c": 8.7
                },
                {
                  "datetime": "2026-06-19T10:00:00",
                  "temp_c": 10.0
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T11:00:00",
          "filled_temp_c": 12.96,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.957,
              "raw_temp_c": 12.957,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T11:00:00",
                  "temp_c": 13.9
                },
                {
                  "datetime": "2026-06-24T11:00:00",
                  "temp_c": 10.4
                },
                {
                  "datetime": "2026-06-23T11:00:00",
                  "temp_c": 19.7
                },
                {
                  "datetime": "2026-06-22T11:00:00",
                  "temp_c": 15.3
                },
                {
                  "datetime": "2026-06-21T11:00:00",
                  "temp_c": 12.8
                },
                {
                  "datetime": "2026-06-20T11:00:00",
                  "temp_c": 8.8
                },
                {
                  "datetime": "2026-06-19T11:00:00",
                  "temp_c": 9.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T12:00:00",
          "filled_temp_c": 13.53,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.529,
              "raw_temp_c": 13.529,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T12:00:00",
                  "temp_c": 15.1
                },
                {
                  "datetime": "2026-06-24T12:00:00",
                  "temp_c": 10.4
                },
                {
                  "datetime": "2026-06-23T12:00:00",
                  "temp_c": 21.0
                },
                {
                  "datetime": "2026-06-22T12:00:00",
                  "temp_c": 16.7
                },
                {
                  "datetime": "2026-06-21T12:00:00",
                  "temp_c": 13.1
                },
                {
                  "datetime": "2026-06-20T12:00:00",
                  "temp_c": 8.6
                },
                {
                  "datetime": "2026-06-19T12:00:00",
                  "temp_c": 9.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T13:00:00",
          "filled_temp_c": 13.61,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.614,
              "raw_temp_c": 13.614,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T13:00:00",
                  "temp_c": 15.4
                },
                {
                  "datetime": "2026-06-24T13:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T13:00:00",
                  "temp_c": 21.2
                },
                {
                  "datetime": "2026-06-22T13:00:00",
                  "temp_c": 17.6
                },
                {
                  "datetime": "2026-06-21T13:00:00",
                  "temp_c": 12.5
                },
                {
                  "datetime": "2026-06-20T13:00:00",
                  "temp_c": 8.8
                },
                {
                  "datetime": "2026-06-19T13:00:00",
                  "temp_c": 9.7
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T14:00:00",
          "filled_temp_c": 13.51,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.514,
              "raw_temp_c": 13.514,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T14:00:00",
                  "temp_c": 14.8
                },
                {
                  "datetime": "2026-06-24T14:00:00",
                  "temp_c": 9.5
                },
                {
                  "datetime": "2026-06-23T14:00:00",
                  "temp_c": 20.9
                },
                {
                  "datetime": "2026-06-22T14:00:00",
                  "temp_c": 18.4
                },
                {
                  "datetime": "2026-06-21T14:00:00",
                  "temp_c": 12.1
                },
                {
                  "datetime": "2026-06-20T14:00:00",
                  "temp_c": 9.5
                },
                {
                  "datetime": "2026-06-19T14:00:00",
                  "temp_c": 9.4
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T15:00:00",
          "filled_temp_c": 13.4,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.4,
              "raw_temp_c": 13.4,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T15:00:00",
                  "temp_c": 14.4
                },
                {
                  "datetime": "2026-06-24T15:00:00",
                  "temp_c": 9.3
                },
                {
                  "datetime": "2026-06-23T15:00:00",
                  "temp_c": 21.5
                },
                {
                  "datetime": "2026-06-22T15:00:00",
                  "temp_c": 18.6
                },
                {
                  "datetime": "2026-06-21T15:00:00",
                  "temp_c": 11.5
                },
                {
                  "datetime": "2026-06-20T15:00:00",
                  "temp_c": 9.0
                },
                {
                  "datetime": "2026-06-19T15:00:00",
                  "temp_c": 9.5
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T16:00:00",
          "filled_temp_c": 12.87,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.871,
              "raw_temp_c": 12.871,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T16:00:00",
                  "temp_c": 14.1
                },
                {
                  "datetime": "2026-06-24T16:00:00",
                  "temp_c": 9.4
                },
                {
                  "datetime": "2026-06-23T16:00:00",
                  "temp_c": 20.8
                },
                {
                  "datetime": "2026-06-22T16:00:00",
                  "temp_c": 17.7
                },
                {
                  "datetime": "2026-06-21T16:00:00",
                  "temp_c": 10.3
                },
                {
                  "datetime": "2026-06-20T16:00:00",
                  "temp_c": 8.1
                },
                {
                  "datetime": "2026-06-19T16:00:00",
                  "temp_c": 9.7
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T17:00:00",
          "filled_temp_c": 12.54,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.543,
              "raw_temp_c": 12.543,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T17:00:00",
                  "temp_c": 14.1
                },
                {
                  "datetime": "2026-06-24T17:00:00",
                  "temp_c": 9.1
                },
                {
                  "datetime": "2026-06-23T17:00:00",
                  "temp_c": 20.6
                },
                {
                  "datetime": "2026-06-22T17:00:00",
                  "temp_c": 16.9
                },
                {
                  "datetime": "2026-06-21T17:00:00",
                  "temp_c": 9.5
                },
                {
                  "datetime": "2026-06-20T17:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-19T17:00:00",
                  "temp_c": 10.0
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T18:00:00",
          "filled_temp_c": 12.09,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.086,
              "raw_temp_c": 12.086,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T18:00:00",
                  "temp_c": 13.6
                },
                {
                  "datetime": "2026-06-24T18:00:00",
                  "temp_c": 9.2
                },
                {
                  "datetime": "2026-06-23T18:00:00",
                  "temp_c": 19.2
                },
                {
                  "datetime": "2026-06-22T18:00:00",
                  "temp_c": 16.0
                },
                {
                  "datetime": "2026-06-21T18:00:00",
                  "temp_c": 9.0
                },
                {
                  "datetime": "2026-06-20T18:00:00",
                  "temp_c": 7.0
                },
                {
                  "datetime": "2026-06-19T18:00:00",
                  "temp_c": 10.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T19:00:00",
          "filled_temp_c": 11.13,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 11.129,
              "raw_temp_c": 11.129,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T19:00:00",
                  "temp_c": 13.0
                },
                {
                  "datetime": "2026-06-24T19:00:00",
                  "temp_c": 9.0
                },
                {
                  "datetime": "2026-06-23T19:00:00",
                  "temp_c": 17.8
                },
                {
                  "datetime": "2026-06-22T19:00:00",
                  "temp_c": 14.0
                },
                {
                  "datetime": "2026-06-21T19:00:00",
                  "temp_c": 7.3
                },
                {
                  "datetime": "2026-06-20T19:00:00",
                  "temp_c": 6.7
                },
                {
                  "datetime": "2026-06-19T19:00:00",
                  "temp_c": 10.1
                }
              ]
            }
          ]
        }
      ],
      "not_filled_examples": [],
      "notes": [
        "Only temp_c was backfilled.",
        "Every filled hourly value is flagged with quality_flags and a gapfill metadata object.",
        "RH, dew point, precipitation amount, wind, weather text, and wetness inputs were not filled.",
        "Exact-hour spatial gapfill is preferred. If all nearby stations are also missing for the same hour, a same-hour recent temperature estimate is used and explicitly flagged.",
        "Temporal estimates should be interpreted as operational imputation for temperature-based model continuity, not as observed weather."
      ]
    },
    "temperature_gapfill_note": "Missing temp_c values are backfilled as standard using tiered temperature-only gapfill. Backfilled or estimated temperature hours are flagged and graphed separately."
  },
  "site_or_station_id": "cormack_rcs",
  "site_or_station_name": "Cormack RCS",
  "site_or_station_type": "weather_station",
  "weather_station_id": "cormack_rcs",
  "weather_station_name": "Cormack RCS",
  "weather_station_distance_km": 0,
  "weather_station_selection": {
    "status": "ok",
    "method": "direct_weather_station",
    "model": "delia",
    "selected_station_id": "cormack_rcs",
    "selected_station_name": "Cormack RCS",
    "distance_km": 0,
    "candidate_stations": [
      {
        "station_id": "cormack_rcs",
        "name": "Cormack RCS",
        "distance_km": 0,
        "eligible": true,
        "reasons": []
      }
    ]
  },
  "selected_model": "delia",
  "field_observations": [],
  "forecast": {
    "status": "available",
    "record_count": 24,
    "start": "2026-07-03T14:00",
    "end": "2026-07-04T13:00",
    "model": "delia",
    "forecast_type": "temperature_dd_projection",
    "outlook": "Forecast temperatures project the next Delia threshold (first_generation_monitoring at 200 DD) around 2026-07-04.",
    "next_threshold": {
      "name": "first_generation_monitoring",
      "dd": 200
    },
    "projected_next_threshold_date": "2026-07-04",
    "projected_dd_added": 31.7,
    "projected_cumulative_dd_end": 209.69,
    "timeline": [
      {
        "date": "2026-07-03",
        "type": "forecast",
        "forecast_daily_dd": 18.1,
        "forecast_hourly_dd_experimental": 7.62,
        "projected_cumulative_dd": 196.09,
        "tmin_c": 20.0,
        "tmax_c": 25.0,
        "valid_hour_count": 10
      },
      {
        "date": "2026-07-04",
        "type": "forecast",
        "forecast_daily_dd": 13.6,
        "forecast_hourly_dd_experimental": 7.43,
        "projected_cumulative_dd": 209.69,
        "tmin_c": 16.0,
        "tmax_c": 20.0,
        "valid_hour_count": 14
      }
    ]
  }
}
```


==========================================================================================
## FILE: data/models/cormack_rcs/blight.json
==========================================================================================

```json
{
  "model": "blight",
  "model_version": "interim_blight_v2_wetness_decay",
  "common_name": "Potato late blight",
  "station_id": "cormack_rcs",
  "method": "Smith Period plus RH/precipitation/dewpoint wetness proxy with risk decay",
  "status": "high",
  "risk": "high",
  "current_risk_index": 43,
  "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
  "data_quality": {
    "status": "warning",
    "skipped_weather_rows": 120,
    "notes": [
      "This is an interim potato late blight model pending local validation.",
      "Wetness is estimated from RH, precipitation, dewpoint spread, and weather text where available.",
      "Risk index may decline after dry/unfavourable days; it is not a fungicide recommendation by itself.",
      "Use field scouting, crop susceptibility, local disease presence, and label guidance before management action.",
      "Temperature-only network/temporal gapfill was applied where temp_c was missing.",
      "RH, dew point, precipitation amount, weather text, and wetness inputs were not backfilled or fabricated.",
      "If RH or other moisture inputs are missing, late blight risk may remain incomplete for those hours/days."
    ],
    "days_with_backfilled_temperature": 0,
    "temperature_gapfill": {
      "station_id": "cormack_rcs",
      "status": "ok",
      "model_scope": "blight",
      "filled_temp_hours": 120,
      "visited_missing_temp_rows": 120,
      "unparseable_missing_temp_rows": 0,
      "remaining_missing_temp_after_backfill": 0,
      "method": "tiered_temperature_gapfill",
      "method_order": [
        "observed_target_temp",
        "exact_hour_spatial_idw",
        "target_same_hour_recent_mean",
        "donor_same_hour_recent_idw"
      ],
      "method_tally": {
        "exact_hour_spatial_idw": 0,
        "target_same_hour_recent_mean": 120,
        "donor_same_hour_recent_idw": 0
      },
      "max_distance_km": 250,
      "max_donors": 3,
      "bias_lookback_hours": 168,
      "temporal_lookback_days": 7,
      "idw_power": 2,
      "target_diagnostics": {
        "record_count": 720,
        "hour_map_count": 720,
        "parse_failures": 0,
        "usable_temp_records": 600,
        "first_hour": "2026-06-01T00",
        "last_hour": "2026-06-30T23"
      },
      "donor_station_ids_loaded_once": [
        "badger_aut",
        "deerlake",
        "terra_nova_nat_park_cs",
        "winterland_branch_hill"
      ],
      "donor_diagnostics": {
        "badger_aut": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "deerlake": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 551,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "terra_nova_nat_park_cs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "winterland_branch_hill": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        }
      },
      "examples": [
        {
          "datetime": "2026-06-26T00:30",
          "filled_temp_c": 8.86,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.857,
              "raw_temp_c": 8.857,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T00:00:00",
                  "temp_c": 8.5
                },
                {
                  "datetime": "2026-06-24T00:00:00",
                  "temp_c": 11.7
                },
                {
                  "datetime": "2026-06-23T00:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-22T00:00:00",
                  "temp_c": 6.9
                },
                {
                  "datetime": "2026-06-21T00:00:00",
                  "temp_c": 6.0
                },
                {
                  "datetime": "2026-06-20T00:00:00",
                  "temp_c": 10.3
                },
                {
                  "datetime": "2026-06-19T00:00:00",
                  "temp_c": 8.5
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T01:30",
          "filled_temp_c": 8.61,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.614,
              "raw_temp_c": 8.614,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T01:00:00",
                  "temp_c": 8.0
                },
                {
                  "datetime": "2026-06-24T01:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-23T01:00:00",
                  "temp_c": 10.2
                },
                {
                  "datetime": "2026-06-22T01:00:00",
                  "temp_c": 6.7
                },
                {
                  "datetime": "2026-06-21T01:00:00",
                  "temp_c": 6.0
                },
                {
                  "datetime": "2026-06-20T01:00:00",
                  "temp_c": 9.9
                },
                {
                  "datetime": "2026-06-19T01:00:00",
                  "temp_c": 8.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T02:30",
          "filled_temp_c": 7.9,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.9,
              "raw_temp_c": 7.9,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T02:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T02:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-23T02:00:00",
                  "temp_c": 6.5
                },
                {
                  "datetime": "2026-06-22T02:00:00",
                  "temp_c": 6.6
                },
                {
                  "datetime": "2026-06-21T02:00:00",
                  "temp_c": 5.9
                },
                {
                  "datetime": "2026-06-20T02:00:00",
                  "temp_c": 9.6
                },
                {
                  "datetime": "2026-06-19T02:00:00",
                  "temp_c": 7.9
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T03:30",
          "filled_temp_c": 7.6,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.6,
              "raw_temp_c": 7.6,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T03:00:00",
                  "temp_c": 7.5
                },
                {
                  "datetime": "2026-06-24T03:00:00",
                  "temp_c": 10.9
                },
                {
                  "datetime": "2026-06-23T03:00:00",
                  "temp_c": 6.1
                },
                {
                  "datetime": "2026-06-22T03:00:00",
                  "temp_c": 6.5
                },
                {
                  "datetime": "2026-06-21T03:00:00",
                  "temp_c": 5.9
                },
                {
                  "datetime": "2026-06-20T03:00:00",
                  "temp_c": 9.1
                },
                {
                  "datetime": "2026-06-19T03:00:00",
                  "temp_c": 7.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T04:30",
          "filled_temp_c": 7.33,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.329,
              "raw_temp_c": 7.329,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T04:00:00",
                  "temp_c": 7.4
                },
                {
                  "datetime": "2026-06-24T04:00:00",
                  "temp_c": 10.6
                },
                {
                  "datetime": "2026-06-23T04:00:00",
                  "temp_c": 5.3
                },
                {
                  "datetime": "2026-06-22T04:00:00",
                  "temp_c": 6.4
                },
                {
                  "datetime": "2026-06-21T04:00:00",
                  "temp_c": 6.0
                },
                {
                  "datetime": "2026-06-20T04:00:00",
                  "temp_c": 8.9
                },
                {
                  "datetime": "2026-06-19T04:00:00",
                  "temp_c": 6.7
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T05:30",
          "filled_temp_c": 7.84,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.843,
              "raw_temp_c": 7.843,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T05:00:00",
                  "temp_c": 7.5
                },
                {
                  "datetime": "2026-06-24T05:00:00",
                  "temp_c": 10.8
                },
                {
                  "datetime": "2026-06-23T05:00:00",
                  "temp_c": 7.3
                },
                {
                  "datetime": "2026-06-22T05:00:00",
                  "temp_c": 6.8
                },
                {
                  "datetime": "2026-06-21T05:00:00",
                  "temp_c": 6.4
                },
                {
                  "datetime": "2026-06-20T05:00:00",
                  "temp_c": 8.5
                },
                {
                  "datetime": "2026-06-19T05:00:00",
                  "temp_c": 7.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T06:30",
          "filled_temp_c": 8.8,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.8,
              "raw_temp_c": 8.8,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T06:00:00",
                  "temp_c": 8.0
                },
                {
                  "datetime": "2026-06-24T06:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-23T06:00:00",
                  "temp_c": 10.7
                },
                {
                  "datetime": "2026-06-22T06:00:00",
                  "temp_c": 7.9
                },
                {
                  "datetime": "2026-06-21T06:00:00",
                  "temp_c": 7.1
                },
                {
                  "datetime": "2026-06-20T06:00:00",
                  "temp_c": 8.4
                },
                {
                  "datetime": "2026-06-19T06:00:00",
                  "temp_c": 8.5
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T07:30",
          "filled_temp_c": 9.69,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 9.686,
              "raw_temp_c": 9.686,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T07:00:00",
                  "temp_c": 8.7
                },
                {
                  "datetime": "2026-06-24T07:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-23T07:00:00",
                  "temp_c": 13.9
                },
                {
                  "datetime": "2026-06-22T07:00:00",
                  "temp_c": 8.3
                },
                {
                  "datetime": "2026-06-21T07:00:00",
                  "temp_c": 8.4
                },
                {
                  "datetime": "2026-06-20T07:00:00",
                  "temp_c": 8.2
                },
                {
                  "datetime": "2026-06-19T07:00:00",
                  "temp_c": 9.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T08:30",
          "filled_temp_c": 10.87,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 10.871,
              "raw_temp_c": 10.871,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T08:00:00",
                  "temp_c": 10.2
                },
                {
                  "datetime": "2026-06-24T08:00:00",
                  "temp_c": 11.4
                },
                {
                  "datetime": "2026-06-23T08:00:00",
                  "temp_c": 15.8
                },
                {
                  "datetime": "2026-06-22T08:00:00",
                  "temp_c": 10.9
                },
                {
                  "datetime": "2026-06-21T08:00:00",
                  "temp_c": 10.0
                },
                {
                  "datetime": "2026-06-20T08:00:00",
                  "temp_c": 8.3
                },
                {
                  "datetime": "2026-06-19T08:00:00",
                  "temp_c": 9.5
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T09:30",
          "filled_temp_c": 11.77,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 11.771,
              "raw_temp_c": 11.771,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T09:00:00",
                  "temp_c": 11.4
                },
                {
                  "datetime": "2026-06-24T09:00:00",
                  "temp_c": 11.7
                },
                {
                  "datetime": "2026-06-23T09:00:00",
                  "temp_c": 18.0
                },
                {
                  "datetime": "2026-06-22T09:00:00",
                  "temp_c": 12.1
                },
                {
                  "datetime": "2026-06-21T09:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-20T09:00:00",
                  "temp_c": 8.2
                },
                {
                  "datetime": "2026-06-19T09:00:00",
                  "temp_c": 9.9
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T10:30",
          "filled_temp_c": 12.33,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.329,
              "raw_temp_c": 12.329,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T10:00:00",
                  "temp_c": 13.3
                },
                {
                  "datetime": "2026-06-24T10:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T10:00:00",
                  "temp_c": 19.3
                },
                {
                  "datetime": "2026-06-22T10:00:00",
                  "temp_c": 13.7
                },
                {
                  "datetime": "2026-06-21T10:00:00",
                  "temp_c": 11.2
                },
                {
                  "datetime": "2026-06-20T10:00:00",
                  "temp_c": 8.7
                },
                {
                  "datetime": "2026-06-19T10:00:00",
                  "temp_c": 10.0
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T11:30",
          "filled_temp_c": 12.96,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.957,
              "raw_temp_c": 12.957,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T11:00:00",
                  "temp_c": 13.9
                },
                {
                  "datetime": "2026-06-24T11:00:00",
                  "temp_c": 10.4
                },
                {
                  "datetime": "2026-06-23T11:00:00",
                  "temp_c": 19.7
                },
                {
                  "datetime": "2026-06-22T11:00:00",
                  "temp_c": 15.3
                },
                {
                  "datetime": "2026-06-21T11:00:00",
                  "temp_c": 12.8
                },
                {
                  "datetime": "2026-06-20T11:00:00",
                  "temp_c": 8.8
                },
                {
                  "datetime": "2026-06-19T11:00:00",
                  "temp_c": 9.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T12:30",
          "filled_temp_c": 13.53,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.529,
              "raw_temp_c": 13.529,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T12:00:00",
                  "temp_c": 15.1
                },
                {
                  "datetime": "2026-06-24T12:00:00",
                  "temp_c": 10.4
                },
                {
                  "datetime": "2026-06-23T12:00:00",
                  "temp_c": 21.0
                },
                {
                  "datetime": "2026-06-22T12:00:00",
                  "temp_c": 16.7
                },
                {
                  "datetime": "2026-06-21T12:00:00",
                  "temp_c": 13.1
                },
                {
                  "datetime": "2026-06-20T12:00:00",
                  "temp_c": 8.6
                },
                {
                  "datetime": "2026-06-19T12:00:00",
                  "temp_c": 9.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T13:30",
          "filled_temp_c": 13.61,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.614,
              "raw_temp_c": 13.614,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T13:00:00",
                  "temp_c": 15.4
                },
                {
                  "datetime": "2026-06-24T13:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T13:00:00",
                  "temp_c": 21.2
                },
                {
                  "datetime": "2026-06-22T13:00:00",
                  "temp_c": 17.6
                },
                {
                  "datetime": "2026-06-21T13:00:00",
                  "temp_c": 12.5
                },
                {
                  "datetime": "2026-06-20T13:00:00",
                  "temp_c": 8.8
                },
                {
                  "datetime": "2026-06-19T13:00:00",
                  "temp_c": 9.7
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T14:30",
          "filled_temp_c": 13.51,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.514,
              "raw_temp_c": 13.514,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T14:00:00",
                  "temp_c": 14.8
                },
                {
                  "datetime": "2026-06-24T14:00:00",
                  "temp_c": 9.5
                },
                {
                  "datetime": "2026-06-23T14:00:00",
                  "temp_c": 20.9
                },
                {
                  "datetime": "2026-06-22T14:00:00",
                  "temp_c": 18.4
                },
                {
                  "datetime": "2026-06-21T14:00:00",
                  "temp_c": 12.1
                },
                {
                  "datetime": "2026-06-20T14:00:00",
                  "temp_c": 9.5
                },
                {
                  "datetime": "2026-06-19T14:00:00",
                  "temp_c": 9.4
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T15:30",
          "filled_temp_c": 13.4,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.4,
              "raw_temp_c": 13.4,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T15:00:00",
                  "temp_c": 14.4
                },
                {
                  "datetime": "2026-06-24T15:00:00",
                  "temp_c": 9.3
                },
                {
                  "datetime": "2026-06-23T15:00:00",
                  "temp_c": 21.5
                },
                {
                  "datetime": "2026-06-22T15:00:00",
                  "temp_c": 18.6
                },
                {
                  "datetime": "2026-06-21T15:00:00",
                  "temp_c": 11.5
                },
                {
                  "datetime": "2026-06-20T15:00:00",
                  "temp_c": 9.0
                },
                {
                  "datetime": "2026-06-19T15:00:00",
                  "temp_c": 9.5
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T16:30",
          "filled_temp_c": 12.87,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.871,
              "raw_temp_c": 12.871,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T16:00:00",
                  "temp_c": 14.1
                },
                {
                  "datetime": "2026-06-24T16:00:00",
                  "temp_c": 9.4
                },
                {
                  "datetime": "2026-06-23T16:00:00",
                  "temp_c": 20.8
                },
                {
                  "datetime": "2026-06-22T16:00:00",
                  "temp_c": 17.7
                },
                {
                  "datetime": "2026-06-21T16:00:00",
                  "temp_c": 10.3
                },
                {
                  "datetime": "2026-06-20T16:00:00",
                  "temp_c": 8.1
                },
                {
                  "datetime": "2026-06-19T16:00:00",
                  "temp_c": 9.7
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T17:30",
          "filled_temp_c": 12.54,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.543,
              "raw_temp_c": 12.543,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T17:00:00",
                  "temp_c": 14.1
                },
                {
                  "datetime": "2026-06-24T17:00:00",
                  "temp_c": 9.1
                },
                {
                  "datetime": "2026-06-23T17:00:00",
                  "temp_c": 20.6
                },
                {
                  "datetime": "2026-06-22T17:00:00",
                  "temp_c": 16.9
                },
                {
                  "datetime": "2026-06-21T17:00:00",
                  "temp_c": 9.5
                },
                {
                  "datetime": "2026-06-20T17:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-19T17:00:00",
                  "temp_c": 10.0
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T18:30",
          "filled_temp_c": 12.09,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.086,
              "raw_temp_c": 12.086,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T18:00:00",
                  "temp_c": 13.6
                },
                {
                  "datetime": "2026-06-24T18:00:00",
                  "temp_c": 9.2
                },
                {
                  "datetime": "2026-06-23T18:00:00",
                  "temp_c": 19.2
                },
                {
                  "datetime": "2026-06-22T18:00:00",
                  "temp_c": 16.0
                },
                {
                  "datetime": "2026-06-21T18:00:00",
                  "temp_c": 9.0
                },
                {
                  "datetime": "2026-06-20T18:00:00",
                  "temp_c": 7.0
                },
                {
                  "datetime": "2026-06-19T18:00:00",
                  "temp_c": 10.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T19:30",
          "filled_temp_c": 11.13,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 11.129,
              "raw_temp_c": 11.129,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T19:00:00",
                  "temp_c": 13.0
                },
                {
                  "datetime": "2026-06-24T19:00:00",
                  "temp_c": 9.0
                },
                {
                  "datetime": "2026-06-23T19:00:00",
                  "temp_c": 17.8
                },
                {
                  "datetime": "2026-06-22T19:00:00",
                  "temp_c": 14.0
                },
                {
                  "datetime": "2026-06-21T19:00:00",
                  "temp_c": 7.3
                },
                {
                  "datetime": "2026-06-20T19:00:00",
                  "temp_c": 6.7
                },
                {
                  "datetime": "2026-06-19T19:00:00",
                  "temp_c": 10.1
                }
              ]
            }
          ]
        }
      ],
      "not_filled_examples": [],
      "notes": [
        "Only temp_c was backfilled.",
        "Every filled hourly value is flagged with quality_flags and a gapfill metadata object.",
        "RH, dew point, precipitation amount, wind, weather text, and wetness inputs were not filled.",
        "Exact-hour spatial gapfill is preferred. If all nearby stations are also missing for the same hour, a same-hour recent temperature estimate is used and explicitly flagged.",
        "Temporal estimates should be interpreted as operational imputation for temperature-based model continuity, not as observed weather."
      ]
    }
  },
  "thresholds": {
    "rh_wet_threshold_percent": 90,
    "dewpoint_spread_wet_c": 1.0,
    "smith_min_temp_c": 10,
    "smith_rh_hours": 11,
    "min_hours_for_day": 18
  },
  "timeline": [
    {
      "date": "2026-06-01",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -0.8,
      "tavg_c": 3.43,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-02",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -0.6,
      "tavg_c": 6.5,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-03",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 0.0,
      "tavg_c": 7.02,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-04",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 4.9,
      "tavg_c": 13.35,
      "rh90_hours": 1,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 1,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": 7.3,
      "precip_hours": 1,
      "precip_total_mm": 0.8,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 1,
        "precip": 1
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-05",
      "type": "observed",
      "risk": 2,
      "daily_favourability": 2,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 3.6,
      "tavg_c": 7.68,
      "rh90_hours": 8,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 8,
      "advisory": "Some precipitation-associated wetness occurred. Continue monitoring.",
      "risk_index": 2,
      "risk_change": 2,
      "wet_tavg_c": 5.54,
      "precip_hours": 4,
      "precip_total_mm": 4.3,
      "dewpoint_wet_hours": 6,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 8,
        "precip": 4,
        "dewpoint_spread": 6
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-06",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 1.3,
      "tavg_c": 11.12,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": -2,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-07",
      "type": "observed",
      "risk": 5,
      "daily_favourability": 5,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.4,
      "tavg_c": 6.59,
      "rh90_hours": 15,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 19,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 5,
      "risk_change": 5,
      "wet_tavg_c": 6.36,
      "precip_hours": 19,
      "precip_total_mm": 47.4,
      "dewpoint_wet_hours": 14,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "precip": 19,
        "rh90": 15,
        "dewpoint_spread": 14
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-08",
      "type": "observed",
      "risk": 6,
      "daily_favourability": 1,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 2.9,
      "tavg_c": 6.3,
      "rh90_hours": 5,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 5,
      "advisory": "Some precipitation-associated wetness occurred. Continue monitoring.",
      "risk_index": 6,
      "risk_change": 1,
      "wet_tavg_c": 3.64,
      "precip_hours": 4,
      "precip_total_mm": 2.7,
      "dewpoint_wet_hours": 3,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 5,
        "precip": 4,
        "dewpoint_spread": 3
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-09",
      "type": "observed",
      "risk": 5,
      "daily_favourability": 0,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 3.9,
      "tavg_c": 13.89,
      "rh90_hours": 3,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 3,
      "advisory": "Conditions were less favourable and the risk index declined, but continue routine monitoring.",
      "risk_index": 5,
      "risk_change": -1,
      "wet_tavg_c": 3.97,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 3
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-10",
      "type": "observed",
      "risk": 3,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.9,
      "tavg_c": 11.81,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 3,
      "risk_change": -2,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-11",
      "type": "observed",
      "risk": 8,
      "daily_favourability": 5,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 4.2,
      "tavg_c": 9.6,
      "rh90_hours": 17,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 17,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 8,
      "risk_change": 5,
      "wet_tavg_c": 8.11,
      "precip_hours": 13,
      "precip_total_mm": 10.0,
      "dewpoint_wet_hours": 8,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 17,
        "precip": 13,
        "dewpoint_spread": 8
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-12",
      "type": "observed",
      "risk": 9,
      "daily_favourability": 1,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 1.7,
      "tavg_c": 5.41,
      "rh90_hours": 7,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 7,
      "advisory": "Some wetness/favourability present. Continue monitoring.",
      "risk_index": 9,
      "risk_change": 1,
      "wet_tavg_c": 2.47,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 7,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 7,
        "dewpoint_spread": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-13",
      "type": "observed",
      "risk": 8,
      "daily_favourability": 0,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -0.2,
      "tavg_c": 7.11,
      "rh90_hours": 3,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 4,
      "advisory": "Some precipitation-associated wetness occurred. Continue monitoring.",
      "risk_index": 8,
      "risk_change": -1,
      "wet_tavg_c": 4.67,
      "precip_hours": 1,
      "precip_total_mm": 0.2,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 3,
        "precip": 1
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-14",
      "type": "observed",
      "risk": 9,
      "daily_favourability": 1,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.5,
      "tavg_c": 10.39,
      "rh90_hours": 7,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 7,
      "advisory": "Some wetness/favourability present. Continue monitoring.",
      "risk_index": 9,
      "risk_change": 1,
      "wet_tavg_c": 5.71,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-15",
      "type": "observed",
      "risk": 7,
      "daily_favourability": 0,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.4,
      "tavg_c": 12.12,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "Conditions were less favourable and the risk index declined, but continue routine monitoring.",
      "risk_index": 7,
      "risk_change": -2,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-16",
      "type": "observed",
      "risk": 6,
      "daily_favourability": 0,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 7.1,
      "tavg_c": 9.64,
      "rh90_hours": 5,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 5,
      "advisory": "Some precipitation-associated wetness occurred. Continue monitoring.",
      "risk_index": 6,
      "risk_change": -1,
      "wet_tavg_c": 7.54,
      "precip_hours": 1,
      "precip_total_mm": 0.2,
      "dewpoint_wet_hours": 2,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 5,
        "precip": 1,
        "dewpoint_spread": 2
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-17",
      "type": "observed",
      "risk": 12,
      "daily_favourability": 6,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.1,
      "tavg_c": 8.31,
      "rh90_hours": 16,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 16,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 12,
      "risk_change": 6,
      "wet_tavg_c": 7.07,
      "precip_hours": 8,
      "precip_total_mm": 7.1,
      "dewpoint_wet_hours": 12,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 16,
        "precip": 8,
        "dewpoint_spread": 12
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-18",
      "type": "observed",
      "risk": 14,
      "daily_favourability": 2,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.6,
      "tavg_c": 12.95,
      "rh90_hours": 9,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 9,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 14,
      "risk_change": 2,
      "wet_tavg_c": 7.56,
      "precip_hours": 1,
      "precip_total_mm": 0.2,
      "dewpoint_wet_hours": 7,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 9,
        "dewpoint_spread": 7,
        "precip": 1
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-19",
      "type": "observed",
      "risk": 20,
      "daily_favourability": 6,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.7,
      "tavg_c": 9.3,
      "rh90_hours": 24,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 24,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 20,
      "risk_change": 6,
      "wet_tavg_c": 9.3,
      "precip_hours": 11,
      "precip_total_mm": 24.0,
      "dewpoint_wet_hours": 21,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 24,
        "dewpoint_spread": 21,
        "precip": 11
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-20",
      "type": "observed",
      "risk": 26,
      "daily_favourability": 6,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.0,
      "tavg_c": 8.2,
      "rh90_hours": 24,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 24,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 26,
      "risk_change": 6,
      "wet_tavg_c": 8.2,
      "precip_hours": 14,
      "precip_total_mm": 10.2,
      "dewpoint_wet_hours": 24,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 24,
        "precip": 14,
        "dewpoint_spread": 24
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-21",
      "type": "observed",
      "risk": 31,
      "daily_favourability": 5,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.9,
      "tavg_c": 8.81,
      "rh90_hours": 16,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 16,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 31,
      "risk_change": 5,
      "wet_tavg_c": 7.3,
      "precip_hours": 2,
      "precip_total_mm": 0.4,
      "dewpoint_wet_hours": 14,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 16,
        "dewpoint_spread": 14,
        "precip": 2
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-22",
      "type": "observed",
      "risk": 32,
      "daily_favourability": 1,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.4,
      "tavg_c": 12.0,
      "rh90_hours": 7,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 7,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 32,
      "risk_change": 1,
      "wet_tavg_c": 6.83,
      "precip_hours": 1,
      "precip_total_mm": 0.2,
      "dewpoint_wet_hours": 6,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 7,
        "dewpoint_spread": 6,
        "precip": 1
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-23",
      "type": "observed",
      "risk": 30,
      "daily_favourability": 0,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.3,
      "tavg_c": 15.03,
      "rh90_hours": 2,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 2,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 30,
      "risk_change": -2,
      "wet_tavg_c": 5.7,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 2
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-24",
      "type": "observed",
      "risk": 38,
      "daily_favourability": 8,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 8.6,
      "tavg_c": 10.12,
      "rh90_hours": 22,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 22,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 38,
      "risk_change": 8,
      "wet_tavg_c": 10.0,
      "precip_hours": 21,
      "precip_total_mm": 52.0,
      "dewpoint_wet_hours": 21,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 22,
        "precip": 21,
        "dewpoint_spread": 21
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-25",
      "type": "observed",
      "risk": 43,
      "daily_favourability": 5,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 7.4,
      "tavg_c": 10.91,
      "rh90_hours": 11,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 11,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 43,
      "risk_change": 5,
      "wet_tavg_c": 8.22,
      "precip_hours": 8,
      "precip_total_mm": 3.0,
      "dewpoint_wet_hours": 9,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 11,
        "precip": 8,
        "dewpoint_spread": 9
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    }
  ],
  "site_or_station_id": "cormack_rcs",
  "site_or_station_name": "Cormack RCS",
  "site_or_station_type": "weather_station",
  "weather_station_id": "cormack_rcs",
  "weather_station_name": "Cormack RCS",
  "weather_station_distance_km": 0,
  "weather_station_selection": {
    "status": "ok",
    "method": "direct_weather_station",
    "model": "blight",
    "selected_station_id": "cormack_rcs",
    "selected_station_name": "Cormack RCS",
    "distance_km": 0,
    "candidate_stations": [
      {
        "station_id": "cormack_rcs",
        "name": "Cormack RCS",
        "distance_km": 0,
        "eligible": true,
        "reasons": []
      }
    ]
  },
  "selected_model": "blight",
  "forecast": {
    "status": "available",
    "record_count": 24,
    "start": "2026-07-03T14:00",
    "end": "2026-07-04T13:00",
    "model": "blight",
    "forecast_type": "not_available_from_citypage_source",
    "outlook": "Blight forecast is not enabled from ECCC Citypage forecast data because relative humidity, dew point, and precipitation amount are not available in this forecast source.",
    "timeline": []
  }
}
```


==========================================================================================
## FILE: data/forecast_blight/cormack_rcs/hrdps_blight_forecast.json
==========================================================================================

```json
{
  "target_id": "cormack_rcs",
  "source": "eccc_hrdps_geomet_wms",
  "status": "available",
  "forecast_type": "hrdps_moisture_temperature_blight_projection",
  "generated_at": "2026-07-03T14:50:41Z",
  "lat": 49.321953,
  "lon": -57.393336,
  "forecast_hours_requested": 48,
  "forecast_hour_records": 1,
  "outlook": "low_not_favourable",
  "records": [
    {
      "datetime": null,
      "forecast_hour": null,
      "temp_c": 0.0,
      "rh": 0.0,
      "dewpoint_c": 0.0,
      "precip_mm": 0.0,
      "wind_speed_kmh": 0.0,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": []
    }
  ],
  "timeline": [],
  "raw_samples": {
    "temp_c": {
      "layer": "HRDPS.CONTINENTAL_TT",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_TT'\n  Feature 0: \n    x = '-57.373953'\n    y = '49.323641'\n    value_0 = '17.498011'\n    value_list = '17.498011'\n    class = '15 20'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "rh": {
      "layer": "HRDPS.CONTINENTAL_HR",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_HR'\n  Feature 0: \n    x = '-57.373953'\n    y = '49.323641'\n    value_0 = '82.623177'\n    value_list = '82.623177'\n    class = '80 - 85'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "dewpoint_c": {
      "layer": "HRDPS.CONTINENTAL_TD",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_TD'\n  Feature 0: \n    x = '-57.373953'\n    y = '49.323641'\n    value_0 = '14.511835'\n    value_list = '14.511835'\n    class = '14 - 16'\n    red = '254'\n    green = '251'\n    blue = '201'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "precip_mm": {
      "layer": "HRDPS.CONTINENTAL_PR",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_PR'\n  Feature 0: \n    x = '-57.373953'\n    y = '49.323641'\n    value_0 = '0.0171375'\n    value_list = '0.0171375'\n    class = '0.0'\n    red = '0'\n    green = '0'\n    blue = '0'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "wind_speed_kmh": {
      "layer": "HRDPS.CONTINENTAL_WSPD",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_WSPD'\n  Feature 0: \n    x = '-57.373953'\n    y = '49.323641'\n    value_0 = '1.3461157'\n    value_list = '1.3461157'\n    class = '0 - 5 kts'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    }
  },
  "data_quality": {
    "status": "available",
    "record_count": 1,
    "temp_records": 1,
    "rh_records": 1,
    "dewpoint_records": 1,
    "precip_records": 1,
    "wind_records": 1,
    "layer_diagnostics": {
      "temp_c": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_TT",
        "layer_title": "HRDPS.CONTINENTAL - Air temperature at 2m above ground [\u00b0C]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "rh": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_HR",
        "layer_title": "HRDPS.CONTINENTAL - Relative humidity at 2m above ground [%]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "dewpoint_c": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_TD",
        "layer_title": "HRDPS.CONTINENTAL - Dew point temperature at 2m above ground [\u00b0C]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "precip_mm": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_PR",
        "layer_title": "HRDPS.CONTINENTAL - Precipitation accumulation [mm]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "wind_speed_kmh": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_WSPD",
        "layer_title": "HRDPS.CONTINENTAL - Wind speed at 10m above surface [m/s]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      }
    },
    "notes": [
      "HRDPS forecast is intended for late blight weather-favourability projection.",
      "This forecast is not based on Environment Canada Citypage humidex.",
      "Humidex is not used as a direct blight predictor.",
      "Risk scoring is a prototype Smith-period-style weather favourability screen, not a locally validated DSS."
    ]
  },
  "limitations": [
    "Prototype forecast; not yet locally validated for Newfoundland potato late blight decisions.",
    "Uses HRDPS point-extracted gridded forecast values.",
    "Late blight risk assumes inoculum may be present; weather favourability alone does not confirm disease presence.",
    "Humidex is not used as a disease input.",
    "RH, dew point, precipitation and wetness availability depend on layer discovery and GetFeatureInfo support."
  ]
}
```


==========================================================================================
## FILE: data/models/badger_aut/delia.json
==========================================================================================

```json
{
  "model": "delia_radicum",
  "common_name": "Cabbage root maggot",
  "scientific_name": "Delia radicum",
  "crop": "cabbage",
  "status": "first emergence",
  "risk": "early_emergence",
  "activity": "early adult emergence possible",
  "season_start_rule": "March 1",
  "season_start_date": "2026-03-01",
  "first_weather_date_used": "2026-06-01",
  "latest_weather_date": "2026-06-30",
  "seasonal_weather_coverage_complete": false,
  "base_temp_c": 4.0,
  "current_cumulative_dd": 186.899,
  "current_cumulative_dd_base4c": 186.899,
  "current_cumulative_dd_base43f": 133.115,
  "spring_emergence_status": {
    "stage": "first emergence",
    "activity": "early adult emergence possible",
    "risk": "early_emergence"
  },
  "generation_status": {
    "generation_stage": "before 1st generation adult threshold",
    "current_generation": 0,
    "last_generation_event": null,
    "next_generation_event": {
      "dd": 300,
      "generation": 1,
      "label": "1st generation adults",
      "short_label": "Gen 1 adults"
    },
    "next_generation_dd_remaining": 166.9
  },
  "threshold_reference_lines": [
    {
      "dd": 161,
      "label": "First emergence / ~1%",
      "short_label": "~1%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 204,
      "label": "~25% adult emergence",
      "short_label": "25%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 251,
      "label": "~50% / peak spring flight",
      "short_label": "50% / peak",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 304,
      "label": "~75% adult emergence",
      "short_label": "75%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
      "dd": 387,
      "label": "~95% adult emergence",
      "short_label": "95%",
      "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    }
  ],
  "generation_threshold_reference_lines": [
    {
      "dd": 300,
      "generation": 1,
      "label": "1st generation adults",
      "short_label": "Gen 1 adults"
    },
    {
      "dd": 1476,
      "generation": 2,
      "label": "2nd generation peak / egg laying",
      "short_label": "Gen 2 peak"
    },
    {
      "dd": 2652,
      "generation": 3,
      "label": "3rd generation peak / egg laying",
      "short_label": "Gen 3 peak"
    }
  ],
  "threshold_crossings": [
    {
      "date": "2026-06-27",
      "track": "spring_emergence_base4c",
      "dd": 161,
      "label": "First emergence / ~1%"
    }
  ],
  "threshold_reference_note": "Reference lines show approximate Delia radicum/cabbage root maggot adult emergence thresholds in degree-days. They are displayed for timing interpretation and should be used with field scouting.",
  "advisory": "Cabbage root maggot / Delia radicum seasonal DD from March 1: 186.9 DD base 4\u00b0C for spring emergence timing, and 133.1 DD base 43\u00b0F for generation-stage timing. Spring emergence stage: first emergence. Generation stage: before 1st generation adult threshold. Use with field scouting, traps, crop stage, and confirmed observations. Seasonal weather coverage does not start on March 1, so the seasonal DD value is incomplete unless earlier weather has been added.",
  "timeline": [
    {
      "date": "2026-06-01",
      "daily_dd_base4c": 0.662,
      "daily_dd_base43f": 0.045,
      "daily_dd": 0.662,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 0.662,
      "cumulative_dd_base43f": 0.045,
      "cumulative_dd": 0.662,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 300.0,
      "type": "observed"
    },
    {
      "date": "2026-06-02",
      "daily_dd_base4c": 3.254,
      "daily_dd_base43f": 1.952,
      "daily_dd": 3.254,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 3.916,
      "cumulative_dd_base43f": 1.997,
      "cumulative_dd": 3.916,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 298.0,
      "type": "observed"
    },
    {
      "date": "2026-06-03",
      "daily_dd_base4c": 5.929,
      "daily_dd_base43f": 4.38,
      "daily_dd": 5.929,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 9.845,
      "cumulative_dd_base43f": 6.377,
      "cumulative_dd": 9.845,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 293.6,
      "type": "observed"
    },
    {
      "date": "2026-06-04",
      "daily_dd_base4c": 11.383,
      "daily_dd_base43f": 9.382,
      "daily_dd": 11.383,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 21.228,
      "cumulative_dd_base43f": 15.759,
      "cumulative_dd": 21.228,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 284.2,
      "type": "observed"
    },
    {
      "date": "2026-06-05",
      "daily_dd_base4c": 2.908,
      "daily_dd_base43f": 1.226,
      "daily_dd": 2.908,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 24.136,
      "cumulative_dd_base43f": 16.985,
      "cumulative_dd": 24.136,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 283.0,
      "type": "observed"
    },
    {
      "date": "2026-06-06",
      "daily_dd_base4c": 8.679,
      "daily_dd_base43f": 7.167,
      "daily_dd": 8.679,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 32.815,
      "cumulative_dd_base43f": 24.152,
      "cumulative_dd": 32.815,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 275.8,
      "type": "observed"
    },
    {
      "date": "2026-06-07",
      "daily_dd_base4c": 3.383,
      "daily_dd_base43f": 1.272,
      "daily_dd": 3.383,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 36.198,
      "cumulative_dd_base43f": 25.424,
      "cumulative_dd": 36.198,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 274.6,
      "type": "observed"
    },
    {
      "date": "2026-06-08",
      "daily_dd_base4c": 1.133,
      "daily_dd_base43f": 0.051,
      "daily_dd": 1.133,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 37.331,
      "cumulative_dd_base43f": 25.475,
      "cumulative_dd": 37.331,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 274.5,
      "type": "observed"
    },
    {
      "date": "2026-06-09",
      "daily_dd_base4c": 8.242,
      "daily_dd_base43f": 6.709,
      "daily_dd": 8.242,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 45.573,
      "cumulative_dd_base43f": 32.184,
      "cumulative_dd": 45.573,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 267.8,
      "type": "observed"
    },
    {
      "date": "2026-06-10",
      "daily_dd_base4c": 6.904,
      "daily_dd_base43f": 5.233,
      "daily_dd": 6.904,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 52.477,
      "cumulative_dd_base43f": 37.417,
      "cumulative_dd": 52.477,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 262.6,
      "type": "observed"
    },
    {
      "date": "2026-06-11",
      "daily_dd_base4c": 6.646,
      "daily_dd_base43f": 4.544,
      "daily_dd": 6.646,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 59.123,
      "cumulative_dd_base43f": 41.961,
      "cumulative_dd": 59.123,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 258.0,
      "type": "observed"
    },
    {
      "date": "2026-06-12",
      "daily_dd_base4c": 1.75,
      "daily_dd_base43f": 0.888,
      "daily_dd": 1.75,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 60.873,
      "cumulative_dd_base43f": 42.849,
      "cumulative_dd": 60.873,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 257.2,
      "type": "observed"
    },
    {
      "date": "2026-06-13",
      "daily_dd_base4c": 2.871,
      "daily_dd_base43f": 1.419,
      "daily_dd": 2.871,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 63.744,
      "cumulative_dd_base43f": 44.268,
      "cumulative_dd": 63.744,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 255.7,
      "type": "observed"
    },
    {
      "date": "2026-06-14",
      "daily_dd_base4c": 5.938,
      "daily_dd_base43f": 4.121,
      "daily_dd": 5.938,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 69.682,
      "cumulative_dd_base43f": 48.389,
      "cumulative_dd": 69.682,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 251.6,
      "type": "observed"
    },
    {
      "date": "2026-06-15",
      "daily_dd_base4c": 9.038,
      "daily_dd_base43f": 7.366,
      "daily_dd": 9.038,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 78.72,
      "cumulative_dd_base43f": 55.755,
      "cumulative_dd": 78.72,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 244.2,
      "type": "observed"
    },
    {
      "date": "2026-06-16",
      "daily_dd_base4c": 9.321,
      "daily_dd_base43f": 7.21,
      "daily_dd": 9.321,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 88.041,
      "cumulative_dd_base43f": 62.965,
      "cumulative_dd": 88.041,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 237.0,
      "type": "observed"
    },
    {
      "date": "2026-06-17",
      "daily_dd_base4c": 6.188,
      "daily_dd_base43f": 4.077,
      "daily_dd": 6.188,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 94.229,
      "cumulative_dd_base43f": 67.042,
      "cumulative_dd": 94.229,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 233.0,
      "type": "observed"
    },
    {
      "date": "2026-06-18",
      "daily_dd_base4c": 9.825,
      "daily_dd_base43f": 7.714,
      "daily_dd": 9.825,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 104.054,
      "cumulative_dd_base43f": 74.756,
      "cumulative_dd": 104.054,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 225.2,
      "type": "observed"
    },
    {
      "date": "2026-06-19",
      "daily_dd_base4c": 7.375,
      "daily_dd_base43f": 5.264,
      "daily_dd": 7.375,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 111.429,
      "cumulative_dd_base43f": 80.02,
      "cumulative_dd": 111.429,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 220.0,
      "type": "observed"
    },
    {
      "date": "2026-06-20",
      "daily_dd_base4c": 7.558,
      "daily_dd_base43f": 5.447,
      "daily_dd": 7.558,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 118.987,
      "cumulative_dd_base43f": 85.467,
      "cumulative_dd": 118.987,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 214.5,
      "type": "observed"
    },
    {
      "date": "2026-06-21",
      "daily_dd_base4c": 4.367,
      "daily_dd_base43f": 2.287,
      "daily_dd": 4.367,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 123.354,
      "cumulative_dd_base43f": 87.754,
      "cumulative_dd": 123.354,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 212.2,
      "type": "observed"
    },
    {
      "date": "2026-06-22",
      "daily_dd_base4c": 6.942,
      "daily_dd_base43f": 5.021,
      "daily_dd": 6.942,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 130.296,
      "cumulative_dd_base43f": 92.775,
      "cumulative_dd": 130.296,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 207.2,
      "type": "observed"
    },
    {
      "date": "2026-06-23",
      "daily_dd_base4c": 10.579,
      "daily_dd_base43f": 8.879,
      "daily_dd": 10.579,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 140.875,
      "cumulative_dd_base43f": 101.654,
      "cumulative_dd": 140.875,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 198.3,
      "type": "observed"
    },
    {
      "date": "2026-06-24",
      "daily_dd_base4c": 7.121,
      "daily_dd_base43f": 5.01,
      "daily_dd": 7.121,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 147.996,
      "cumulative_dd_base43f": 106.664,
      "cumulative_dd": 147.996,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 193.3,
      "type": "observed"
    },
    {
      "date": "2026-06-25",
      "daily_dd_base4c": 4.504,
      "daily_dd_base43f": 2.607,
      "daily_dd": 4.504,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 0,
      "backfilled_temperature_count": 0,
      "gapfill_method_tally": {},
      "cumulative_dd_base4c": 152.5,
      "cumulative_dd_base43f": 109.271,
      "cumulative_dd": 152.5,
      "has_backfilled_temperature": false,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 190.7,
      "type": "observed"
    },
    {
      "date": "2026-06-26",
      "daily_dd_base4c": 6.868,
      "daily_dd_base43f": 4.757,
      "daily_dd": 6.868,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 159.368,
      "cumulative_dd_base43f": 114.028,
      "cumulative_dd": 159.368,
      "has_backfilled_temperature": true,
      "stage": "pre-emergence reference period",
      "activity": "below first emergence reference",
      "risk": "low_modelled_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 186.0,
      "type": "observed"
    },
    {
      "date": "2026-06-27",
      "daily_dd_base4c": 6.796,
      "daily_dd_base43f": 4.685,
      "daily_dd": 6.796,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 166.164,
      "cumulative_dd_base43f": 118.713,
      "cumulative_dd": 166.164,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 181.3,
      "type": "observed"
    },
    {
      "date": "2026-06-28",
      "daily_dd_base4c": 6.687,
      "daily_dd_base43f": 4.576,
      "daily_dd": 6.687,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 172.851,
      "cumulative_dd_base43f": 123.289,
      "cumulative_dd": 172.851,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 176.7,
      "type": "observed"
    },
    {
      "date": "2026-06-29",
      "daily_dd_base4c": 7.018,
      "daily_dd_base43f": 4.907,
      "daily_dd": 7.018,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 179.869,
      "cumulative_dd_base43f": 128.196,
      "cumulative_dd": 179.869,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 171.8,
      "type": "observed"
    },
    {
      "date": "2026-06-30",
      "daily_dd_base4c": 7.03,
      "daily_dd_base43f": 4.919,
      "daily_dd": 7.03,
      "temperature_observation_count": 24,
      "missing_temperature_count": 0,
      "filled_temperature_count": 24,
      "backfilled_temperature_count": 24,
      "gapfill_method_tally": {
        "target_same_hour_recent_mean": 24
      },
      "cumulative_dd_base4c": 186.899,
      "cumulative_dd_base43f": 133.115,
      "cumulative_dd": 186.899,
      "has_backfilled_temperature": true,
      "stage": "first emergence",
      "activity": "early adult emergence possible",
      "risk": "early_emergence",
      "generation_stage": "before 1st generation adult threshold",
      "current_generation": 0,
      "next_generation_event": {
        "dd": 300,
        "generation": 1,
        "label": "1st generation adults",
        "short_label": "Gen 1 adults"
      },
      "next_generation_dd_remaining": 166.9,
      "type": "observed"
    }
  ],
  "data_quality": {
    "status": "warning",
    "season_start_date": "2026-03-01",
    "first_weather_date_used": "2026-06-01",
    "latest_weather_date": "2026-06-30",
    "seasonal_weather_coverage_complete": false,
    "seasonal_hourly_records": 720,
    "usable_temperature_records": 720,
    "missing_temperature_records": 0,
    "backfilled_temperature_records": 120,
    "temperature_gapfill_method_tally": {
      "target_same_hour_recent_mean": 120
    },
    "notes": [
      "Delia degree-day accumulation starts on March 1: 2026-03-01.",
      "Spring emergence track uses base 4.0\u00b0C.",
      "Generation-stage track uses base 43\u00b0F / 6.111\u00b0C.",
      "Hourly degree-days are calculated as max(temp_c - base_temp_c, 0) / 24 and summed by day.",
      "Backfilled or estimated temperature values are included in DD accumulation but flagged in timeline and data quality.",
      "Weather coverage starts on 2026-06-01, after the March 1 season start. Cumulative DD is incomplete unless earlier seasonal weather is added.",
      "120 seasonal hourly temperature value(s) were backfilled or estimated and are flagged."
    ],
    "days_with_backfilled_temperature": 5,
    "temperature_gapfill": {
      "station_id": "badger_aut",
      "status": "ok",
      "model_scope": "delia",
      "filled_temp_hours": 120,
      "visited_missing_temp_rows": 120,
      "unparseable_missing_temp_rows": 0,
      "remaining_missing_temp_after_backfill": 0,
      "method": "tiered_temperature_gapfill",
      "method_order": [
        "observed_target_temp",
        "exact_hour_spatial_idw",
        "target_same_hour_recent_mean",
        "donor_same_hour_recent_idw"
      ],
      "method_tally": {
        "exact_hour_spatial_idw": 0,
        "target_same_hour_recent_mean": 120,
        "donor_same_hour_recent_idw": 0
      },
      "max_distance_km": 250,
      "max_donors": 3,
      "bias_lookback_hours": 168,
      "temporal_lookback_days": 7,
      "idw_power": 2,
      "target_diagnostics": {
        "record_count": 720,
        "hour_map_count": 720,
        "parse_failures": 0,
        "usable_temp_records": 600,
        "first_hour": "2026-06-01T00",
        "last_hour": "2026-06-30T23"
      },
      "donor_station_ids_loaded_once": [
        "cormack_rcs",
        "deerlake",
        "terra_nova_nat_park_cs",
        "winterland_branch_hill"
      ],
      "donor_diagnostics": {
        "cormack_rcs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "deerlake": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 551,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "terra_nova_nat_park_cs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "winterland_branch_hill": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        }
      },
      "examples": [
        {
          "datetime": "2026-06-26T00:30",
          "filled_temp_c": 8.49,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.486,
              "raw_temp_c": 8.486,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T00:00:00",
                  "temp_c": 8.9
                },
                {
                  "datetime": "2026-06-24T00:00:00",
                  "temp_c": 11.5
                },
                {
                  "datetime": "2026-06-23T00:00:00",
                  "temp_c": 4.7
                },
                {
                  "datetime": "2026-06-22T00:00:00",
                  "temp_c": 5.8
                },
                {
                  "datetime": "2026-06-21T00:00:00",
                  "temp_c": 8.0
                },
                {
                  "datetime": "2026-06-20T00:00:00",
                  "temp_c": 11.5
                },
                {
                  "datetime": "2026-06-19T00:00:00",
                  "temp_c": 9.0
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T01:30",
          "filled_temp_c": 7.97,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.971,
              "raw_temp_c": 7.971,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T01:00:00",
                  "temp_c": 8.6
                },
                {
                  "datetime": "2026-06-24T01:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-23T01:00:00",
                  "temp_c": 3.6
                },
                {
                  "datetime": "2026-06-22T01:00:00",
                  "temp_c": 5.6
                },
                {
                  "datetime": "2026-06-21T01:00:00",
                  "temp_c": 7.4
                },
                {
                  "datetime": "2026-06-20T01:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-19T01:00:00",
                  "temp_c": 8.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T02:30",
          "filled_temp_c": 7.39,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.386,
              "raw_temp_c": 7.386,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T02:00:00",
                  "temp_c": 8.5
                },
                {
                  "datetime": "2026-06-24T02:00:00",
                  "temp_c": 10.8
                },
                {
                  "datetime": "2026-06-23T02:00:00",
                  "temp_c": 2.4
                },
                {
                  "datetime": "2026-06-22T02:00:00",
                  "temp_c": 5.4
                },
                {
                  "datetime": "2026-06-21T02:00:00",
                  "temp_c": 6.9
                },
                {
                  "datetime": "2026-06-20T02:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-19T02:00:00",
                  "temp_c": 6.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T03:30",
          "filled_temp_c": 7.2,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.2,
              "raw_temp_c": 7.2,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T03:00:00",
                  "temp_c": 8.1
                },
                {
                  "datetime": "2026-06-24T03:00:00",
                  "temp_c": 10.2
                },
                {
                  "datetime": "2026-06-23T03:00:00",
                  "temp_c": 2.1
                },
                {
                  "datetime": "2026-06-22T03:00:00",
                  "temp_c": 5.4
                },
                {
                  "datetime": "2026-06-21T03:00:00",
                  "temp_c": 6.4
                },
                {
                  "datetime": "2026-06-20T03:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-19T03:00:00",
                  "temp_c": 7.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T04:30",
          "filled_temp_c": 7.17,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.171,
              "raw_temp_c": 7.171,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T04:00:00",
                  "temp_c": 7.8
                },
                {
                  "datetime": "2026-06-24T04:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T04:00:00",
                  "temp_c": 2.3
                },
                {
                  "datetime": "2026-06-22T04:00:00",
                  "temp_c": 5.3
                },
                {
                  "datetime": "2026-06-21T04:00:00",
                  "temp_c": 6.1
                },
                {
                  "datetime": "2026-06-20T04:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-19T04:00:00",
                  "temp_c": 7.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T05:30",
          "filled_temp_c": 7.9,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.9,
              "raw_temp_c": 7.9,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T05:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T05:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T05:00:00",
                  "temp_c": 6.7
                },
                {
                  "datetime": "2026-06-22T05:00:00",
                  "temp_c": 5.2
                },
                {
                  "datetime": "2026-06-21T05:00:00",
                  "temp_c": 6.1
                },
                {
                  "datetime": "2026-06-20T05:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-19T05:00:00",
                  "temp_c": 8.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T06:30",
          "filled_temp_c": 8.71,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.714,
              "raw_temp_c": 8.714,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T06:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-24T06:00:00",
                  "temp_c": 10.2
                },
                {
                  "datetime": "2026-06-23T06:00:00",
                  "temp_c": 10.3
                },
                {
                  "datetime": "2026-06-22T06:00:00",
                  "temp_c": 5.5
                },
                {
                  "datetime": "2026-06-21T06:00:00",
                  "temp_c": 6.5
                },
                {
                  "datetime": "2026-06-20T06:00:00",
                  "temp_c": 11.6
                },
                {
                  "datetime": "2026-06-19T06:00:00",
                  "temp_c": 9.3
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T07:30",
          "filled_temp_c": 9.64,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 9.643,
              "raw_temp_c": 9.643,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T07:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T07:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T07:00:00",
                  "temp_c": 13.0
                },
                {
                  "datetime": "2026-06-22T07:00:00",
                  "temp_c": 6.6
                },
                {
                  "datetime": "2026-06-21T07:00:00",
                  "temp_c": 6.9
                },
                {
                  "datetime": "2026-06-20T07:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-19T07:00:00",
                  "temp_c": 11.4
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T08:30",
          "filled_temp_c": 10.89,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 10.886,
              "raw_temp_c": 10.886,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T08:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-24T08:00:00",
                  "temp_c": 10.7
                },
                {
                  "datetime": "2026-06-23T08:00:00",
                  "temp_c": 16.1
                },
                {
                  "datetime": "2026-06-22T08:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-21T08:00:00",
                  "temp_c": 8.1
                },
                {
                  "datetime": "2026-06-20T08:00:00",
                  "temp_c": 12.4
                },
                {
                  "datetime": "2026-06-19T08:00:00",
                  "temp_c": 13.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T09:30",
          "filled_temp_c": 11.9,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 11.9,
              "raw_temp_c": 11.9,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T09:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T09:00:00",
                  "temp_c": 10.9
                },
                {
                  "datetime": "2026-06-23T09:00:00",
                  "temp_c": 18.1
                },
                {
                  "datetime": "2026-06-22T09:00:00",
                  "temp_c": 9.2
                },
                {
                  "datetime": "2026-06-21T09:00:00",
                  "temp_c": 9.7
                },
                {
                  "datetime": "2026-06-20T09:00:00",
                  "temp_c": 12.9
                },
                {
                  "datetime": "2026-06-19T09:00:00",
                  "temp_c": 14.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T10:30",
          "filled_temp_c": 12.93,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.929,
              "raw_temp_c": 12.929,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T10:00:00",
                  "temp_c": 8.8
                },
                {
                  "datetime": "2026-06-24T10:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-23T10:00:00",
                  "temp_c": 19.8
                },
                {
                  "datetime": "2026-06-22T10:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-21T10:00:00",
                  "temp_c": 10.4
                },
                {
                  "datetime": "2026-06-20T10:00:00",
                  "temp_c": 13.0
                },
                {
                  "datetime": "2026-06-19T10:00:00",
                  "temp_c": 15.4
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T11:30",
          "filled_temp_c": 13.43,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.429,
              "raw_temp_c": 13.429,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T11:00:00",
                  "temp_c": 9.0
                },
                {
                  "datetime": "2026-06-24T11:00:00",
                  "temp_c": 12.2
                },
                {
                  "datetime": "2026-06-23T11:00:00",
                  "temp_c": 20.6
                },
                {
                  "datetime": "2026-06-22T11:00:00",
                  "temp_c": 12.8
                },
                {
                  "datetime": "2026-06-21T11:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-20T11:00:00",
                  "temp_c": 13.8
                },
                {
                  "datetime": "2026-06-19T11:00:00",
                  "temp_c": 13.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T12:30",
          "filled_temp_c": 14.07,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.071,
              "raw_temp_c": 14.071,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T12:00:00",
                  "temp_c": 9.3
                },
                {
                  "datetime": "2026-06-24T12:00:00",
                  "temp_c": 12.3
                },
                {
                  "datetime": "2026-06-23T12:00:00",
                  "temp_c": 21.6
                },
                {
                  "datetime": "2026-06-22T12:00:00",
                  "temp_c": 14.5
                },
                {
                  "datetime": "2026-06-21T12:00:00",
                  "temp_c": 12.8
                },
                {
                  "datetime": "2026-06-20T12:00:00",
                  "temp_c": 14.4
                },
                {
                  "datetime": "2026-06-19T12:00:00",
                  "temp_c": 13.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T13:30",
          "filled_temp_c": 14.59,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.586,
              "raw_temp_c": 14.586,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T13:00:00",
                  "temp_c": 10.5
                },
                {
                  "datetime": "2026-06-24T13:00:00",
                  "temp_c": 12.4
                },
                {
                  "datetime": "2026-06-23T13:00:00",
                  "temp_c": 21.8
                },
                {
                  "datetime": "2026-06-22T13:00:00",
                  "temp_c": 15.8
                },
                {
                  "datetime": "2026-06-21T13:00:00",
                  "temp_c": 13.3
                },
                {
                  "datetime": "2026-06-20T13:00:00",
                  "temp_c": 15.5
                },
                {
                  "datetime": "2026-06-19T13:00:00",
                  "temp_c": 12.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T14:30",
          "filled_temp_c": 14.61,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.614,
              "raw_temp_c": 14.614,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T14:00:00",
                  "temp_c": 10.3
                },
                {
                  "datetime": "2026-06-24T14:00:00",
                  "temp_c": 12.3
                },
                {
                  "datetime": "2026-06-23T14:00:00",
                  "temp_c": 22.9
                },
                {
                  "datetime": "2026-06-22T14:00:00",
                  "temp_c": 16.3
                },
                {
                  "datetime": "2026-06-21T14:00:00",
                  "temp_c": 12.7
                },
                {
                  "datetime": "2026-06-20T14:00:00",
                  "temp_c": 14.9
                },
                {
                  "datetime": "2026-06-19T14:00:00",
                  "temp_c": 12.9
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T15:30",
          "filled_temp_c": 14.6,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.6,
              "raw_temp_c": 14.6,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T15:00:00",
                  "temp_c": 10.5
                },
                {
                  "datetime": "2026-06-24T15:00:00",
                  "temp_c": 12.3
                },
                {
                  "datetime": "2026-06-23T15:00:00",
                  "temp_c": 22.6
                },
                {
                  "datetime": "2026-06-22T15:00:00",
                  "temp_c": 17.9
                },
                {
                  "datetime": "2026-06-21T15:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-20T15:00:00",
                  "temp_c": 14.3
                },
                {
                  "datetime": "2026-06-19T15:00:00",
                  "temp_c": 12.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T16:30",
          "filled_temp_c": 14.0,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.0,
              "raw_temp_c": 14.0,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T16:00:00",
                  "temp_c": 10.9
                },
                {
                  "datetime": "2026-06-24T16:00:00",
                  "temp_c": 12.4
                },
                {
                  "datetime": "2026-06-23T16:00:00",
                  "temp_c": 22.4
                },
                {
                  "datetime": "2026-06-22T16:00:00",
                  "temp_c": 18.7
                },
                {
                  "datetime": "2026-06-21T16:00:00",
                  "temp_c": 9.6
                },
                {
                  "datetime": "2026-06-20T16:00:00",
                  "temp_c": 12.0
                },
                {
                  "datetime": "2026-06-19T16:00:00",
                  "temp_c": 12.0
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T17:30",
          "filled_temp_c": 13.59,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.586,
              "raw_temp_c": 13.586,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T17:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-24T17:00:00",
                  "temp_c": 12.2
                },
                {
                  "datetime": "2026-06-23T17:00:00",
                  "temp_c": 21.6
                },
                {
                  "datetime": "2026-06-22T17:00:00",
                  "temp_c": 19.1
                },
                {
                  "datetime": "2026-06-21T17:00:00",
                  "temp_c": 8.5
                },
                {
                  "datetime": "2026-06-20T17:00:00",
                  "temp_c": 10.6
                },
                {
                  "datetime": "2026-06-19T17:00:00",
                  "temp_c": 12.1
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T18:30",
          "filled_temp_c": 13.01,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.014,
              "raw_temp_c": 13.014,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T18:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-24T18:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-23T18:00:00",
                  "temp_c": 19.9
                },
                {
                  "datetime": "2026-06-22T18:00:00",
                  "temp_c": 18.6
                },
                {
                  "datetime": "2026-06-21T18:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-20T18:00:00",
                  "temp_c": 9.8
                },
                {
                  "datetime": "2026-06-19T18:00:00",
                  "temp_c": 12.1
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T19:30",
          "filled_temp_c": 12.29,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.286,
              "raw_temp_c": 12.286,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T19:00:00",
                  "temp_c": 11.2
                },
                {
                  "datetime": "2026-06-24T19:00:00",
                  "temp_c": 11.4
                },
                {
                  "datetime": "2026-06-23T19:00:00",
                  "temp_c": 18.0
                },
                {
                  "datetime": "2026-06-22T19:00:00",
                  "temp_c": 17.6
                },
                {
                  "datetime": "2026-06-21T19:00:00",
                  "temp_c": 6.4
                },
                {
                  "datetime": "2026-06-20T19:00:00",
                  "temp_c": 9.2
                },
                {
                  "datetime": "2026-06-19T19:00:00",
                  "temp_c": 12.2
                }
              ]
            }
          ]
        }
      ],
      "not_filled_examples": [],
      "notes": [
        "Only temp_c was backfilled.",
        "Every filled hourly value is flagged with quality_flags and a gapfill metadata object.",
        "RH, dew point, precipitation amount, wind, weather text, and wetness inputs were not filled.",
        "Exact-hour spatial gapfill is preferred. If all nearby stations are also missing for the same hour, a same-hour recent temperature estimate is used and explicitly flagged.",
        "Temporal estimates should be interpreted as operational imputation for temperature-based model continuity, not as observed weather."
      ]
    },
    "temperature_gapfill_note": "Missing temp_c values are backfilled as standard using nearby eligible stations. Backfilled temperature hours are flagged and graphed separately."
  },
  "site_or_station_id": "badger_aut",
  "site_or_station_name": "Badger (AUT)",
  "site_or_station_type": "weather_station",
  "weather_station_id": "badger_aut",
  "weather_station_name": "Badger (AUT)",
  "weather_station_distance_km": 0,
  "weather_station_selection": {
    "status": "ok",
    "method": "direct_weather_station",
    "model": "delia",
    "selected_station_id": "badger_aut",
    "selected_station_name": "Badger (AUT)",
    "distance_km": 0,
    "candidate_stations": [
      {
        "station_id": "badger_aut",
        "name": "Badger (AUT)",
        "distance_km": 0,
        "eligible": true,
        "reasons": []
      }
    ]
  },
  "selected_model": "delia",
  "field_observations": [],
  "forecast": {
    "status": "available",
    "record_count": 24,
    "start": "2026-07-03T14:00",
    "end": "2026-07-04T13:00",
    "model": "delia",
    "forecast_type": "temperature_dd_projection",
    "outlook": "Forecast temperatures project the next Delia threshold (first_generation_monitoring at 200 DD) around 2026-07-03.",
    "next_threshold": {
      "name": "first_generation_monitoring",
      "dd": 200
    },
    "projected_next_threshold_date": "2026-07-03",
    "projected_dd_added": 29.7,
    "projected_cumulative_dd_end": 216.6,
    "timeline": [
      {
        "date": "2026-07-03",
        "type": "forecast",
        "forecast_daily_dd": 16.6,
        "forecast_hourly_dd_experimental": 7.08,
        "projected_cumulative_dd": 203.5,
        "tmin_c": 18.0,
        "tmax_c": 24.0,
        "valid_hour_count": 10
      },
      {
        "date": "2026-07-04",
        "type": "forecast",
        "forecast_daily_dd": 13.1,
        "forecast_hourly_dd_experimental": 7.27,
        "projected_cumulative_dd": 216.6,
        "tmin_c": 15.0,
        "tmax_c": 20.0,
        "valid_hour_count": 14
      }
    ]
  }
}
```


==========================================================================================
## FILE: data/models/badger_aut/blight.json
==========================================================================================

```json
{
  "model": "blight",
  "model_version": "interim_blight_v2_wetness_decay",
  "common_name": "Potato late blight",
  "station_id": "badger_aut",
  "method": "Smith Period plus RH/precipitation/dewpoint wetness proxy with risk decay",
  "status": "high",
  "risk": "high",
  "current_risk_index": 70,
  "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
  "data_quality": {
    "status": "warning",
    "skipped_weather_rows": 120,
    "notes": [
      "This is an interim potato late blight model pending local validation.",
      "Wetness is estimated from RH, precipitation, dewpoint spread, and weather text where available.",
      "Risk index may decline after dry/unfavourable days; it is not a fungicide recommendation by itself.",
      "Use field scouting, crop susceptibility, local disease presence, and label guidance before management action.",
      "Temperature-only network backfill was applied where temp_c was missing.",
      "RH, dew point, precipitation amount, weather text, and wetness inputs were not backfilled or fabricated.",
      "If RH or other moisture inputs are missing, late blight risk may remain incomplete for those hours/days."
    ],
    "days_with_backfilled_temperature": 0,
    "temperature_gapfill": {
      "station_id": "badger_aut",
      "status": "ok",
      "model_scope": "blight",
      "filled_temp_hours": 120,
      "visited_missing_temp_rows": 120,
      "unparseable_missing_temp_rows": 0,
      "remaining_missing_temp_after_backfill": 0,
      "method": "tiered_temperature_gapfill",
      "method_order": [
        "observed_target_temp",
        "exact_hour_spatial_idw",
        "target_same_hour_recent_mean",
        "donor_same_hour_recent_idw"
      ],
      "method_tally": {
        "exact_hour_spatial_idw": 0,
        "target_same_hour_recent_mean": 120,
        "donor_same_hour_recent_idw": 0
      },
      "max_distance_km": 250,
      "max_donors": 3,
      "bias_lookback_hours": 168,
      "temporal_lookback_days": 7,
      "idw_power": 2,
      "target_diagnostics": {
        "record_count": 720,
        "hour_map_count": 720,
        "parse_failures": 0,
        "usable_temp_records": 600,
        "first_hour": "2026-06-01T00",
        "last_hour": "2026-06-30T23"
      },
      "donor_station_ids_loaded_once": [
        "cormack_rcs",
        "deerlake",
        "terra_nova_nat_park_cs",
        "winterland_branch_hill"
      ],
      "donor_diagnostics": {
        "cormack_rcs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "deerlake": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 551,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "terra_nova_nat_park_cs": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        },
        "winterland_branch_hill": {
          "record_count": 720,
          "hour_map_count": 720,
          "parse_failures": 0,
          "usable_temp_records": 600,
          "first_hour": "2026-06-01T00",
          "last_hour": "2026-06-30T23",
          "matching_target_missing_hours": 120,
          "matching_target_missing_hours_with_temp": 0
        }
      },
      "examples": [
        {
          "datetime": "2026-06-26T00:30",
          "filled_temp_c": 8.49,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.486,
              "raw_temp_c": 8.486,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T00:00:00",
                  "temp_c": 8.9
                },
                {
                  "datetime": "2026-06-24T00:00:00",
                  "temp_c": 11.5
                },
                {
                  "datetime": "2026-06-23T00:00:00",
                  "temp_c": 4.7
                },
                {
                  "datetime": "2026-06-22T00:00:00",
                  "temp_c": 5.8
                },
                {
                  "datetime": "2026-06-21T00:00:00",
                  "temp_c": 8.0
                },
                {
                  "datetime": "2026-06-20T00:00:00",
                  "temp_c": 11.5
                },
                {
                  "datetime": "2026-06-19T00:00:00",
                  "temp_c": 9.0
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T01:30",
          "filled_temp_c": 7.97,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.971,
              "raw_temp_c": 7.971,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T01:00:00",
                  "temp_c": 8.6
                },
                {
                  "datetime": "2026-06-24T01:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-23T01:00:00",
                  "temp_c": 3.6
                },
                {
                  "datetime": "2026-06-22T01:00:00",
                  "temp_c": 5.6
                },
                {
                  "datetime": "2026-06-21T01:00:00",
                  "temp_c": 7.4
                },
                {
                  "datetime": "2026-06-20T01:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-19T01:00:00",
                  "temp_c": 8.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T02:30",
          "filled_temp_c": 7.39,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.386,
              "raw_temp_c": 7.386,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T02:00:00",
                  "temp_c": 8.5
                },
                {
                  "datetime": "2026-06-24T02:00:00",
                  "temp_c": 10.8
                },
                {
                  "datetime": "2026-06-23T02:00:00",
                  "temp_c": 2.4
                },
                {
                  "datetime": "2026-06-22T02:00:00",
                  "temp_c": 5.4
                },
                {
                  "datetime": "2026-06-21T02:00:00",
                  "temp_c": 6.9
                },
                {
                  "datetime": "2026-06-20T02:00:00",
                  "temp_c": 11.1
                },
                {
                  "datetime": "2026-06-19T02:00:00",
                  "temp_c": 6.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T03:30",
          "filled_temp_c": 7.2,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.2,
              "raw_temp_c": 7.2,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T03:00:00",
                  "temp_c": 8.1
                },
                {
                  "datetime": "2026-06-24T03:00:00",
                  "temp_c": 10.2
                },
                {
                  "datetime": "2026-06-23T03:00:00",
                  "temp_c": 2.1
                },
                {
                  "datetime": "2026-06-22T03:00:00",
                  "temp_c": 5.4
                },
                {
                  "datetime": "2026-06-21T03:00:00",
                  "temp_c": 6.4
                },
                {
                  "datetime": "2026-06-20T03:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-19T03:00:00",
                  "temp_c": 7.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T04:30",
          "filled_temp_c": 7.17,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.171,
              "raw_temp_c": 7.171,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T04:00:00",
                  "temp_c": 7.8
                },
                {
                  "datetime": "2026-06-24T04:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T04:00:00",
                  "temp_c": 2.3
                },
                {
                  "datetime": "2026-06-22T04:00:00",
                  "temp_c": 5.3
                },
                {
                  "datetime": "2026-06-21T04:00:00",
                  "temp_c": 6.1
                },
                {
                  "datetime": "2026-06-20T04:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-19T04:00:00",
                  "temp_c": 7.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T05:30",
          "filled_temp_c": 7.9,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 7.9,
              "raw_temp_c": 7.9,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T05:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T05:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T05:00:00",
                  "temp_c": 6.7
                },
                {
                  "datetime": "2026-06-22T05:00:00",
                  "temp_c": 5.2
                },
                {
                  "datetime": "2026-06-21T05:00:00",
                  "temp_c": 6.1
                },
                {
                  "datetime": "2026-06-20T05:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-19T05:00:00",
                  "temp_c": 8.2
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T06:30",
          "filled_temp_c": 8.71,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 8.714,
              "raw_temp_c": 8.714,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T06:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-24T06:00:00",
                  "temp_c": 10.2
                },
                {
                  "datetime": "2026-06-23T06:00:00",
                  "temp_c": 10.3
                },
                {
                  "datetime": "2026-06-22T06:00:00",
                  "temp_c": 5.5
                },
                {
                  "datetime": "2026-06-21T06:00:00",
                  "temp_c": 6.5
                },
                {
                  "datetime": "2026-06-20T06:00:00",
                  "temp_c": 11.6
                },
                {
                  "datetime": "2026-06-19T06:00:00",
                  "temp_c": 9.3
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T07:30",
          "filled_temp_c": 9.64,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 9.643,
              "raw_temp_c": 9.643,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T07:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T07:00:00",
                  "temp_c": 10.1
                },
                {
                  "datetime": "2026-06-23T07:00:00",
                  "temp_c": 13.0
                },
                {
                  "datetime": "2026-06-22T07:00:00",
                  "temp_c": 6.6
                },
                {
                  "datetime": "2026-06-21T07:00:00",
                  "temp_c": 6.9
                },
                {
                  "datetime": "2026-06-20T07:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-19T07:00:00",
                  "temp_c": 11.4
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T08:30",
          "filled_temp_c": 10.89,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 10.886,
              "raw_temp_c": 10.886,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T08:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-24T08:00:00",
                  "temp_c": 10.7
                },
                {
                  "datetime": "2026-06-23T08:00:00",
                  "temp_c": 16.1
                },
                {
                  "datetime": "2026-06-22T08:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-21T08:00:00",
                  "temp_c": 8.1
                },
                {
                  "datetime": "2026-06-20T08:00:00",
                  "temp_c": 12.4
                },
                {
                  "datetime": "2026-06-19T08:00:00",
                  "temp_c": 13.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T09:30",
          "filled_temp_c": 11.9,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 11.9,
              "raw_temp_c": 11.9,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T09:00:00",
                  "temp_c": 7.7
                },
                {
                  "datetime": "2026-06-24T09:00:00",
                  "temp_c": 10.9
                },
                {
                  "datetime": "2026-06-23T09:00:00",
                  "temp_c": 18.1
                },
                {
                  "datetime": "2026-06-22T09:00:00",
                  "temp_c": 9.2
                },
                {
                  "datetime": "2026-06-21T09:00:00",
                  "temp_c": 9.7
                },
                {
                  "datetime": "2026-06-20T09:00:00",
                  "temp_c": 12.9
                },
                {
                  "datetime": "2026-06-19T09:00:00",
                  "temp_c": 14.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T10:30",
          "filled_temp_c": 12.93,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.929,
              "raw_temp_c": 12.929,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T10:00:00",
                  "temp_c": 8.8
                },
                {
                  "datetime": "2026-06-24T10:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-23T10:00:00",
                  "temp_c": 19.8
                },
                {
                  "datetime": "2026-06-22T10:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-21T10:00:00",
                  "temp_c": 10.4
                },
                {
                  "datetime": "2026-06-20T10:00:00",
                  "temp_c": 13.0
                },
                {
                  "datetime": "2026-06-19T10:00:00",
                  "temp_c": 15.4
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T11:30",
          "filled_temp_c": 13.43,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.429,
              "raw_temp_c": 13.429,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T11:00:00",
                  "temp_c": 9.0
                },
                {
                  "datetime": "2026-06-24T11:00:00",
                  "temp_c": 12.2
                },
                {
                  "datetime": "2026-06-23T11:00:00",
                  "temp_c": 20.6
                },
                {
                  "datetime": "2026-06-22T11:00:00",
                  "temp_c": 12.8
                },
                {
                  "datetime": "2026-06-21T11:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-20T11:00:00",
                  "temp_c": 13.8
                },
                {
                  "datetime": "2026-06-19T11:00:00",
                  "temp_c": 13.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T12:30",
          "filled_temp_c": 14.07,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.071,
              "raw_temp_c": 14.071,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T12:00:00",
                  "temp_c": 9.3
                },
                {
                  "datetime": "2026-06-24T12:00:00",
                  "temp_c": 12.3
                },
                {
                  "datetime": "2026-06-23T12:00:00",
                  "temp_c": 21.6
                },
                {
                  "datetime": "2026-06-22T12:00:00",
                  "temp_c": 14.5
                },
                {
                  "datetime": "2026-06-21T12:00:00",
                  "temp_c": 12.8
                },
                {
                  "datetime": "2026-06-20T12:00:00",
                  "temp_c": 14.4
                },
                {
                  "datetime": "2026-06-19T12:00:00",
                  "temp_c": 13.6
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T13:30",
          "filled_temp_c": 14.59,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.586,
              "raw_temp_c": 14.586,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T13:00:00",
                  "temp_c": 10.5
                },
                {
                  "datetime": "2026-06-24T13:00:00",
                  "temp_c": 12.4
                },
                {
                  "datetime": "2026-06-23T13:00:00",
                  "temp_c": 21.8
                },
                {
                  "datetime": "2026-06-22T13:00:00",
                  "temp_c": 15.8
                },
                {
                  "datetime": "2026-06-21T13:00:00",
                  "temp_c": 13.3
                },
                {
                  "datetime": "2026-06-20T13:00:00",
                  "temp_c": 15.5
                },
                {
                  "datetime": "2026-06-19T13:00:00",
                  "temp_c": 12.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T14:30",
          "filled_temp_c": 14.61,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.614,
              "raw_temp_c": 14.614,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T14:00:00",
                  "temp_c": 10.3
                },
                {
                  "datetime": "2026-06-24T14:00:00",
                  "temp_c": 12.3
                },
                {
                  "datetime": "2026-06-23T14:00:00",
                  "temp_c": 22.9
                },
                {
                  "datetime": "2026-06-22T14:00:00",
                  "temp_c": 16.3
                },
                {
                  "datetime": "2026-06-21T14:00:00",
                  "temp_c": 12.7
                },
                {
                  "datetime": "2026-06-20T14:00:00",
                  "temp_c": 14.9
                },
                {
                  "datetime": "2026-06-19T14:00:00",
                  "temp_c": 12.9
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T15:30",
          "filled_temp_c": 14.6,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.6,
              "raw_temp_c": 14.6,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T15:00:00",
                  "temp_c": 10.5
                },
                {
                  "datetime": "2026-06-24T15:00:00",
                  "temp_c": 12.3
                },
                {
                  "datetime": "2026-06-23T15:00:00",
                  "temp_c": 22.6
                },
                {
                  "datetime": "2026-06-22T15:00:00",
                  "temp_c": 17.9
                },
                {
                  "datetime": "2026-06-21T15:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-20T15:00:00",
                  "temp_c": 14.3
                },
                {
                  "datetime": "2026-06-19T15:00:00",
                  "temp_c": 12.8
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T16:30",
          "filled_temp_c": 14.0,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 14.0,
              "raw_temp_c": 14.0,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T16:00:00",
                  "temp_c": 10.9
                },
                {
                  "datetime": "2026-06-24T16:00:00",
                  "temp_c": 12.4
                },
                {
                  "datetime": "2026-06-23T16:00:00",
                  "temp_c": 22.4
                },
                {
                  "datetime": "2026-06-22T16:00:00",
                  "temp_c": 18.7
                },
                {
                  "datetime": "2026-06-21T16:00:00",
                  "temp_c": 9.6
                },
                {
                  "datetime": "2026-06-20T16:00:00",
                  "temp_c": 12.0
                },
                {
                  "datetime": "2026-06-19T16:00:00",
                  "temp_c": 12.0
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T17:30",
          "filled_temp_c": 13.59,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.586,
              "raw_temp_c": 13.586,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T17:00:00",
                  "temp_c": 11.0
                },
                {
                  "datetime": "2026-06-24T17:00:00",
                  "temp_c": 12.2
                },
                {
                  "datetime": "2026-06-23T17:00:00",
                  "temp_c": 21.6
                },
                {
                  "datetime": "2026-06-22T17:00:00",
                  "temp_c": 19.1
                },
                {
                  "datetime": "2026-06-21T17:00:00",
                  "temp_c": 8.5
                },
                {
                  "datetime": "2026-06-20T17:00:00",
                  "temp_c": 10.6
                },
                {
                  "datetime": "2026-06-19T17:00:00",
                  "temp_c": 12.1
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T18:30",
          "filled_temp_c": 13.01,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 13.014,
              "raw_temp_c": 13.014,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T18:00:00",
                  "temp_c": 11.3
                },
                {
                  "datetime": "2026-06-24T18:00:00",
                  "temp_c": 11.8
                },
                {
                  "datetime": "2026-06-23T18:00:00",
                  "temp_c": 19.9
                },
                {
                  "datetime": "2026-06-22T18:00:00",
                  "temp_c": 18.6
                },
                {
                  "datetime": "2026-06-21T18:00:00",
                  "temp_c": 7.6
                },
                {
                  "datetime": "2026-06-20T18:00:00",
                  "temp_c": 9.8
                },
                {
                  "datetime": "2026-06-19T18:00:00",
                  "temp_c": 12.1
                }
              ]
            }
          ]
        },
        {
          "datetime": "2026-06-26T19:30",
          "filled_temp_c": 12.29,
          "method": "target_same_hour_recent_mean",
          "candidates": [
            {
              "method": "target_same_hour_recent_mean",
              "adjusted_temp_c": 12.286,
              "raw_temp_c": 12.286,
              "bias_c": 0,
              "source_values": [
                {
                  "datetime": "2026-06-25T19:00:00",
                  "temp_c": 11.2
                },
                {
                  "datetime": "2026-06-24T19:00:00",
                  "temp_c": 11.4
                },
                {
                  "datetime": "2026-06-23T19:00:00",
                  "temp_c": 18.0
                },
                {
                  "datetime": "2026-06-22T19:00:00",
                  "temp_c": 17.6
                },
                {
                  "datetime": "2026-06-21T19:00:00",
                  "temp_c": 6.4
                },
                {
                  "datetime": "2026-06-20T19:00:00",
                  "temp_c": 9.2
                },
                {
                  "datetime": "2026-06-19T19:00:00",
                  "temp_c": 12.2
                }
              ]
            }
          ]
        }
      ],
      "not_filled_examples": [],
      "notes": [
        "Only temp_c was backfilled.",
        "Every filled hourly value is flagged with quality_flags and a gapfill metadata object.",
        "RH, dew point, precipitation amount, wind, weather text, and wetness inputs were not filled.",
        "Exact-hour spatial gapfill is preferred. If all nearby stations are also missing for the same hour, a same-hour recent temperature estimate is used and explicitly flagged.",
        "Temporal estimates should be interpreted as operational imputation for temperature-based model continuity, not as observed weather."
      ]
    }
  },
  "thresholds": {
    "rh_wet_threshold_percent": 90,
    "dewpoint_spread_wet_c": 1.0,
    "smith_min_temp_c": 10,
    "smith_rh_hours": 11,
    "min_hours_for_day": 18
  },
  "timeline": [
    {
      "date": "2026-06-01",
      "type": "observed",
      "risk": 1,
      "daily_favourability": 1,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -4.1,
      "tavg_c": 2.32,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 6,
      "advisory": "Some wetness/favourability present. Continue monitoring.",
      "risk_index": 1,
      "risk_change": 1,
      "wet_tavg_c": -1.05,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 4,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 4
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-02",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -7.0,
      "tavg_c": 4.95,
      "rh90_hours": 5,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 5,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": -1,
      "wet_tavg_c": -4.52,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 5
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-03",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -1.3,
      "tavg_c": 9.24,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-04",
      "type": "observed",
      "risk": 0,
      "daily_favourability": 0,
      "risk_level": "low",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 4.0,
      "tavg_c": 15.38,
      "rh90_hours": 0,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 0,
      "advisory": "No major blight-favourable weather signal detected for this day.",
      "risk_index": 0,
      "risk_change": 0,
      "wet_tavg_c": null,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 0,
      "weather_text_wet_hours": 0,
      "wetness_methods": {},
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-05",
      "type": "observed",
      "risk": 3,
      "daily_favourability": 3,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -1.7,
      "tavg_c": 6.42,
      "rh90_hours": 10,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 11,
      "advisory": "Extended wet/humid period occurred. Blight risk remains low-watch; continue monitoring.",
      "risk_index": 3,
      "risk_change": 3,
      "wet_tavg_c": 4.82,
      "precip_hours": 5,
      "precip_total_mm": 2.8,
      "dewpoint_wet_hours": 7,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "precip": 5,
        "rh90": 10,
        "dewpoint_spread": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-06",
      "type": "observed",
      "risk": 4,
      "daily_favourability": 1,
      "risk_level": "low_watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -2.2,
      "tavg_c": 11.3,
      "rh90_hours": 7,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 7,
      "advisory": "Some wetness/favourability present. Continue monitoring.",
      "risk_index": 4,
      "risk_change": 1,
      "wet_tavg_c": -0.66,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 7,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 7,
        "dewpoint_spread": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-07",
      "type": "observed",
      "risk": 8,
      "daily_favourability": 4,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.2,
      "tavg_c": 7.38,
      "rh90_hours": 12,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 14,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 8,
      "risk_change": 4,
      "wet_tavg_c": 6.77,
      "precip_hours": 13,
      "precip_total_mm": 22.6,
      "dewpoint_wet_hours": 11,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "precip": 13,
        "rh90": 12,
        "dewpoint_spread": 11
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-08",
      "type": "observed",
      "risk": 13,
      "daily_favourability": 5,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 2.4,
      "tavg_c": 4.83,
      "rh90_hours": 17,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 17,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 13,
      "risk_change": 5,
      "wet_tavg_c": 4.28,
      "precip_hours": 11,
      "precip_total_mm": 15.7,
      "dewpoint_wet_hours": 15,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 17,
        "precip": 11,
        "dewpoint_spread": 15
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-09",
      "type": "observed",
      "risk": 14,
      "daily_favourability": 1,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -0.7,
      "tavg_c": 11.64,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 6,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 14,
      "risk_change": 1,
      "wet_tavg_c": 1.8,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 6,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 6
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-10",
      "type": "observed",
      "risk": 13,
      "daily_favourability": 0,
      "risk_level": "watch",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 0.9,
      "tavg_c": 10.38,
      "rh90_hours": 4,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 5,
      "advisory": "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions.",
      "risk_index": 13,
      "risk_change": -1,
      "wet_tavg_c": 3.92,
      "precip_hours": 1,
      "precip_total_mm": 0.4,
      "dewpoint_wet_hours": 1,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 4,
        "dewpoint_spread": 1,
        "precip": 1
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-11",
      "type": "observed",
      "risk": 19,
      "daily_favourability": 6,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.9,
      "tavg_c": 10.65,
      "rh90_hours": 15,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 15,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 19,
      "risk_change": 6,
      "wet_tavg_c": 9.95,
      "precip_hours": 10,
      "precip_total_mm": 5.6,
      "dewpoint_wet_hours": 10,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 15,
        "dewpoint_spread": 10,
        "precip": 10
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-12",
      "type": "observed",
      "risk": 20,
      "daily_favourability": 1,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -1.9,
      "tavg_c": 4.68,
      "rh90_hours": 7,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 7,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 20,
      "risk_change": 1,
      "wet_tavg_c": 1.97,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 6,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 7,
        "dewpoint_spread": 6
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-13",
      "type": "observed",
      "risk": 21,
      "daily_favourability": 1,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -3.8,
      "tavg_c": 5.08,
      "rh90_hours": 8,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 8,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 21,
      "risk_change": 1,
      "wet_tavg_c": -1.19,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 7,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 8,
        "dewpoint_spread": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-14",
      "type": "observed",
      "risk": 22,
      "daily_favourability": 1,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 4.6,
      "tavg_c": 9.94,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 6,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 22,
      "risk_change": 1,
      "wet_tavg_c": 4.97,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 4,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 4
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-15",
      "type": "observed",
      "risk": 21,
      "daily_favourability": 0,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": -0.2,
      "tavg_c": 12.58,
      "rh90_hours": 4,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 4,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 21,
      "risk_change": -1,
      "wet_tavg_c": 1.38,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 2,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 4,
        "dewpoint_spread": 2
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-16",
      "type": "observed",
      "risk": 25,
      "daily_favourability": 4,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 8.1,
      "tavg_c": 13.32,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 8,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 25,
      "risk_change": 4,
      "wet_tavg_c": 10.59,
      "precip_hours": 6,
      "precip_total_mm": 6.4,
      "dewpoint_wet_hours": 4,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "precip": 6,
        "dewpoint_spread": 4
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-17",
      "type": "observed",
      "risk": 32,
      "daily_favourability": 7,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 7.6,
      "tavg_c": 10.19,
      "rh90_hours": 17,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 17,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 32,
      "risk_change": 7,
      "wet_tavg_c": 9.42,
      "precip_hours": 6,
      "precip_total_mm": 6.4,
      "dewpoint_wet_hours": 14,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 17,
        "precip": 6,
        "dewpoint_spread": 14
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-18",
      "type": "observed",
      "risk": 35,
      "daily_favourability": 3,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 8.4,
      "tavg_c": 13.83,
      "rh90_hours": 10,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 10,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 35,
      "risk_change": 3,
      "wet_tavg_c": 9.32,
      "precip_hours": 1,
      "precip_total_mm": 0.2,
      "dewpoint_wet_hours": 8,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 10,
        "dewpoint_spread": 8,
        "precip": 1
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-19",
      "type": "observed",
      "risk": 43,
      "daily_favourability": 8,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 6.6,
      "tavg_c": 11.38,
      "rh90_hours": 20,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 20,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 43,
      "risk_change": 8,
      "wet_tavg_c": 10.89,
      "precip_hours": 12,
      "precip_total_mm": 16.1,
      "dewpoint_wet_hours": 19,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 20,
        "dewpoint_spread": 19,
        "precip": 12
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-20",
      "type": "observed",
      "risk": 51,
      "daily_favourability": 8,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 8.3,
      "tavg_c": 11.56,
      "rh90_hours": 24,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 24,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 51,
      "risk_change": 8,
      "wet_tavg_c": 11.56,
      "precip_hours": 9,
      "precip_total_mm": 13.2,
      "dewpoint_wet_hours": 24,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 24,
        "precip": 9,
        "dewpoint_spread": 24
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-21",
      "type": "observed",
      "risk": 54,
      "daily_favourability": 3,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.8,
      "tavg_c": 8.37,
      "rh90_hours": 15,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 15,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 54,
      "risk_change": 3,
      "wet_tavg_c": 6.68,
      "precip_hours": 1,
      "precip_total_mm": 0.3,
      "dewpoint_wet_hours": 14,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 15,
        "dewpoint_spread": 14,
        "precip": 1
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-22",
      "type": "observed",
      "risk": 56,
      "daily_favourability": 2,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 5.2,
      "tavg_c": 10.94,
      "rh90_hours": 10,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 10,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 56,
      "risk_change": 2,
      "wet_tavg_c": 5.97,
      "precip_hours": 1,
      "precip_total_mm": 0.4,
      "dewpoint_wet_hours": 7,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 10,
        "precip": 1,
        "dewpoint_spread": 7
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-23",
      "type": "observed",
      "risk": 57,
      "daily_favourability": 1,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 2.1,
      "tavg_c": 14.35,
      "rh90_hours": 6,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 6,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 57,
      "risk_change": 1,
      "wet_tavg_c": 3.63,
      "precip_hours": 0,
      "precip_total_mm": 0,
      "dewpoint_wet_hours": 5,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 6,
        "dewpoint_spread": 5
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-24",
      "type": "observed",
      "risk": 65,
      "daily_favourability": 8,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 9.3,
      "tavg_c": 11.12,
      "rh90_hours": 21,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 21,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 65,
      "risk_change": 8,
      "wet_tavg_c": 11.12,
      "precip_hours": 21,
      "precip_total_mm": 57.4,
      "dewpoint_wet_hours": 21,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 21,
        "precip": 21,
        "dewpoint_spread": 21
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    },
    {
      "date": "2026-06-25",
      "type": "observed",
      "risk": 70,
      "daily_favourability": 5,
      "risk_level": "high",
      "event": false,
      "smith_day": false,
      "full_smith_period": false,
      "tmin_c": 1.8,
      "tavg_c": 8.37,
      "rh90_hours": 17,
      "rain_or_fog_hours": 0,
      "wet_hours_proxy": 17,
      "advisory": "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage.",
      "risk_index": 70,
      "risk_change": 5,
      "wet_tavg_c": 7.36,
      "precip_hours": 2,
      "precip_total_mm": 0.7,
      "dewpoint_wet_hours": 15,
      "weather_text_wet_hours": 0,
      "wetness_methods": {
        "rh90": 17,
        "dewpoint_spread": 15,
        "precip": 2
      },
      "valid_hour_count": 24,
      "backfilled_temperature_count": 0,
      "has_backfilled_temperature": false
    }
  ],
  "site_or_station_id": "badger_aut",
  "site_or_station_name": "Badger (AUT)",
  "site_or_station_type": "weather_station",
  "weather_station_id": "badger_aut",
  "weather_station_name": "Badger (AUT)",
  "weather_station_distance_km": 0,
  "weather_station_selection": {
    "status": "ok",
    "method": "direct_weather_station",
    "model": "blight",
    "selected_station_id": "badger_aut",
    "selected_station_name": "Badger (AUT)",
    "distance_km": 0,
    "candidate_stations": [
      {
        "station_id": "badger_aut",
        "name": "Badger (AUT)",
        "distance_km": 0,
        "eligible": true,
        "reasons": []
      }
    ]
  },
  "selected_model": "blight",
  "forecast": {
    "status": "available",
    "record_count": 24,
    "start": "2026-07-03T14:00",
    "end": "2026-07-04T13:00",
    "model": "blight",
    "forecast_type": "not_available_from_citypage_source",
    "outlook": "Blight forecast is not enabled from ECCC Citypage forecast data because relative humidity, dew point, and precipitation amount are not available in this forecast source.",
    "timeline": []
  }
}
```


==========================================================================================
## FILE: data/forecast_blight/badger_aut/hrdps_blight_forecast.json
==========================================================================================

```json
{
  "target_id": "badger_aut",
  "source": "eccc_hrdps_geomet_wms",
  "status": "available",
  "forecast_type": "hrdps_moisture_temperature_blight_projection",
  "generated_at": "2026-07-03T14:50:32Z",
  "lat": 48.966667,
  "lon": -56.066667,
  "forecast_hours_requested": 48,
  "forecast_hour_records": 1,
  "outlook": "low_not_favourable",
  "records": [
    {
      "datetime": null,
      "forecast_hour": null,
      "temp_c": 0.0,
      "rh": 0.0,
      "dewpoint_c": 0.0,
      "precip_mm": 0.0,
      "wind_speed_kmh": 0.0,
      "source": "eccc_hrdps_geomet_wms",
      "quality_flags": []
    }
  ],
  "timeline": [],
  "raw_samples": {
    "temp_c": {
      "layer": "HRDPS.CONTINENTAL_TT",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_TT'\n  Feature 0: \n    x = '-56.063875'\n    y = '48.965203'\n    value_0 = '18.612024'\n    value_list = '18.612024'\n    class = '15 20'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "rh": {
      "layer": "HRDPS.CONTINENTAL_HR",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_HR'\n  Feature 0: \n    x = '-56.063875'\n    y = '48.965203'\n    value_0 = '81.573174'\n    value_list = '81.573174'\n    class = '80 - 85'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "dewpoint_c": {
      "layer": "HRDPS.CONTINENTAL_TD",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_TD'\n  Feature 0: \n    x = '-56.063875'\n    y = '48.965203'\n    value_0 = '15.386835'\n    value_list = '15.386835'\n    class = '14 - 16'\n    red = '254'\n    green = '251'\n    blue = '201'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "precip_mm": {
      "layer": "HRDPS.CONTINENTAL_PR",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_PR'\n  Feature 0: \n    x = '-56.063875'\n    y = '48.965203'\n    value_0 = '0.00024999998'\n    value_list = '0.00024999998'\n    class = '0.0'\n    red = '0'\n    green = '0'\n    blue = '0'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    },
    "wind_speed_kmh": {
      "layer": "HRDPS.CONTINENTAL_WSPD",
      "raw_text_sample": "GetFeatureInfo results:\n\nLayer 'HRDPS.CONTINENTAL_WSPD'\n  Feature 0: \n    x = '-56.063875'\n    y = '48.965203'\n    value_0 = '0.29611576'\n    value_list = '0.29611576'\n    class = '0 - 5 kts'\n    red = '-1'\n    green = '-1'\n    blue = '-1'\n",
      "parsed_value": 0.0,
      "normalized_value": 0.0
    }
  },
  "data_quality": {
    "status": "available",
    "record_count": 1,
    "temp_records": 1,
    "rh_records": 1,
    "dewpoint_records": 1,
    "precip_records": 1,
    "wind_records": 1,
    "layer_diagnostics": {
      "temp_c": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_TT",
        "layer_title": "HRDPS.CONTINENTAL - Air temperature at 2m above ground [\u00b0C]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "rh": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_HR",
        "layer_title": "HRDPS.CONTINENTAL - Relative humidity at 2m above ground [%]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "dewpoint_c": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_TD",
        "layer_title": "HRDPS.CONTINENTAL - Dew point temperature at 2m above ground [\u00b0C]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "precip_mm": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_PR",
        "layer_title": "HRDPS.CONTINENTAL - Precipitation accumulation [mm]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      },
      "wind_speed_kmh": {
        "status": "selected",
        "layer_name": "HRDPS.CONTINENTAL_WSPD",
        "layer_title": "HRDPS.CONTINENTAL - Wind speed at 10m above surface [m/s]",
        "dimensions": [
          "time",
          "reference_time"
        ]
      }
    },
    "notes": [
      "HRDPS forecast is intended for late blight weather-favourability projection.",
      "This forecast is not based on Environment Canada Citypage humidex.",
      "Humidex is not used as a direct blight predictor.",
      "Risk scoring is a prototype Smith-period-style weather favourability screen, not a locally validated DSS."
    ]
  },
  "limitations": [
    "Prototype forecast; not yet locally validated for Newfoundland potato late blight decisions.",
    "Uses HRDPS point-extracted gridded forecast values.",
    "Late blight risk assumes inoculum may be present; weather favourability alone does not confirm disease presence.",
    "Humidex is not used as a disease input.",
    "RH, dew point, precipitation and wetness availability depend on layer discovery and GetFeatureInfo support."
  ]
}
```
