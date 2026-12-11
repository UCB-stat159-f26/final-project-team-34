---
title: Berkeley Traffic Safety and Police Activity
---

# Berkeley Traffic Safety and Police Activity

**STAT 159 Final Project | UC Berkeley | Fall 2026**

This project examines relationships between traffic safety,
police enforcement, and calls for service in Berkeley,
California.

Using public datasets from the Berkeley Police Transparency
Hub, we explore patterns in reported collisions, vehicle
stops, and traffic-related police activity.

Our goal is to understand how these measures vary over
time, and whether different forms of traffic-related
activity tend to move together.

## Data Sources

We use three Berkeley Police datasets:

1. [Stop Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/stop-data)
2. [Collision Data / Traffic Safety](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/traffic-safety)
3. [Calls for Service](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/cfs-stats)

All datasets are publicly available through the
Berkeley Police Transparency Hub.

## Research Questions

### 1. Traffic Stops and Collisions

Do months with more police vehicle stops also have
more reported traffic collisions?

[Read the analysis](notebooks/02_stops_collisions.ipynb)

### 2. Traffic-Related Calls and Vehicle Stops

How closely do traffic-related calls for service
align with police vehicle-stop activity?

[Read the analysis](notebooks/04_calls_stops.ipynb)

### 3. Temporal Patterns in Traffic-Related Calls

How do traffic-related calls for service vary
by time of day, day of week, and call priority?

[Read the analysis](notebooks/calls_analysis.ipynb)

### 4. Collision Frequency and Severity

How do the frequency and severity of collisions vary
by time of day and day of week?

The supporting analysis will be linked here after
the collision notebook is incorporated into the
shared repository.

## Preliminary Findings

Our cross-dataset comparisons use monthly observations
from January 2021 through December 2022.

| Comparison | Pearson correlation | Interpretation |
|---|---:|---|
| Vehicle stops vs. collisions | +0.117 | Very weak positive association |
| Vehicle stops vs. selected traffic calls | -0.174 | Weak negative association |

These findings suggest that recorded traffic
enforcement, traffic-related calls, and collisions
do not consistently move together from month to month.

These are descriptive associations, not estimates
of causal relationships. Dataset coverage,
reporting practices, traffic exposure, and
enforcement patterns all limit interpretation.

## Reproducibility

The analyses use Python and Jupyter notebooks,
with reusable functions and automated tests.

All source code, datasets' download scripts,
figures, and results are available in the
[GitHub repository](https://github.com/UCB-stat159-f26/final-project-team-34).

A Binder launch badge and full reproducibility
instructions will be added after the shared
environment is finalized and verified.

## Authors and Contributions

This project was completed collaboratively by
two UC Berkeley STAT 159 students.

Individual contributions and reflections will
be included in the final project website.
