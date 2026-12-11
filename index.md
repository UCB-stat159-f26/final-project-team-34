---
title: Berkeley Traffic Safety and Police Activity
---

# Berkeley Traffic Safety and Police Activity

**STAT 159 Final Project | UC Berkeley | Fall 2026 | Team 34**

[![Binder](https://static.mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-team-34/main)


How do police traffic stops, reported collisions, and
traffic-related calls for service relate to one another
in Berkeley?

This project investigates traffic safety and police
activity using three datasets from the Berkeley Police
Transparency Hub. We examine both relationships between
different types of activity and patterns across time.

Our analyses cover four research questions across two
study periods.

[Read the full research report](main_notebook.ipynb)

## Research Questions and Findings

### RQ1. Do more vehicle stops correspond to more collisions?

**Study period: January 2021 – December 2022**

We compared 6,163 unique vehicle-stop events with
1,681 reported collisions across 24 months.

The overall Pearson correlation was **+0.117**, with
a Spearman correlation of **+0.056**.

These results show very little overall association
between monthly vehicle stops and reported collisions.
The relationship varied by year, and it does not
establish whether enforcement affects traffic safety.

[Explore RQ1: Stops and Collisions](notebooks/02_stops_collisions.ipynb)

### RQ2. Do traffic-related calls align with vehicle stops?

**Study period: January 2021 – December 2022**

We compared the same 6,163 vehicle stops with 2,694
selected traffic-related calls for service.

The Pearson correlation was **-0.174**, and the
Spearman correlation was **-0.236**.

Monthly stop counts did not closely track the selected
traffic-related calls. The correlation between
month-to-month changes was especially weak (-0.060).

This analysis uses a deliberately narrow definition
of traffic-related calls, excluding recorded
traffic-stop calls and selected officer-initiated
activity to reduce overlap.

[Explore RQ2: Traffic Calls and Stops](notebooks/04_calls_stops.ipynb)

### RQ3. When do traffic-related calls occur?

**Study period: January 2024 – December 2025**

We examined **11,134 traffic-related calls for service**
by hour, weekday, category, and recorded priority.

Key findings:

- Call frequency was highest between 4 PM and 5 PM.
- Friday had the highest average daily call frequency;
  Sunday had the lowest.
- Levels 3 and 4 made up approximately 70.8% of the
  selected traffic-related calls.
- Parking-related calls, especially officer-initiated
  calls, contributed substantially to the afternoon
  spike and the prevalence of Level 4 priority.

Removing parking-related calls reduced the overall
proportion of Level 4 calls from 43.9% to about 5.1%.

These findings demonstrate that call classification
strongly influences apparent temporal and priority
patterns. Priority levels are recorded categories,
not independently verified measures of severity.

[Explore RQ3: Call Timing and Priority](notebooks/calls_analysis.ipynb)

### RQ4. When are collisions most frequent and severe?

**Study period: January 2024 – December 2025**

We analyzed **1,661 reported traffic collisions**,
examining frequency and recorded injury severity.

Key findings:

- Collision counts peaked between 5 PM and 6 PM,
  with 155 reported collisions.
- Weekdays averaged approximately 44.2% more
  collisions per day than weekends.
- Friday had the highest average collision frequency;
  Sunday had the lowest.
- Among collisions with known injury status, about
  64.2% involved some level of injury.
- Serious or fatal collisions represented about
  7.8% of collisions with known injury status.
- Although weekdays had more collisions overall,
  the serious-or-fatal proportion was higher on
  weekends (9.2% versus 7.4% on weekdays).

The peak in collision frequency did not necessarily
coincide with the highest proportion of severe
collisions.

[Explore RQ4: Collision Timing and Severity](notebooks/collisions_analysis.ipynb)

## Overall Interpretation

Across the four analyses, three important patterns
emerge:

1. Monthly vehicle-stop activity was not strongly
   associated with collisions or the selected calls
   for service during 2021–2022.
2. Traffic-related calls and collisions during
   2024–2025 were concentrated during weekday
   afternoons, although call-category composition
   strongly influenced those patterns.
3. Periods with more collisions were not necessarily
   the periods with the highest proportion of
   serious or fatal collisions.

The four questions use different observation periods
and, in the case of calls for service, different
operational definitions. Their counts should not
be directly combined into one common sample.

These findings are descriptive. They cannot establish
the causal effect of police enforcement or estimate
traffic risk without exposure measures such as
vehicle-miles traveled.

## Data and Methods

The project uses three public datasets:

- [Berkeley Police Stop Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/stop-data)
- [Berkeley Traffic Safety / Collision Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/traffic-safety)
- [Berkeley Police Calls for Service](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/cfs-stats)

Analyses use Python, pandas, scientific computing
libraries, plots, documented reusable functions,
and automated validation tests.

The stop-comparison analyses use 2021–2022 because
the historical stop dataset does not have continuous
coverage through 2025. The recent temporal analyses
use 2024–2025.

## Reproducibility and Project Materials

The [GitHub repository](https://github.com/UCB-stat159-f26/final-project-team-34)
contains the project source code, data download and
cleaning scripts, analysis notebooks, saved figures,
and test suite.

See the full research report and individual analyses
for further methodological details, sensitivity
analyses, and limitations.

A working Binder badge and the final author
contributions/reflections will be incorporated
following verification by both team members.
