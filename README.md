# Road Traffic Cymru: interview exercise

A marimo notebook (SQL via DuckDB, with a little Python) over road traffic counts for Wales,
used for the Senior Data (Product) Engineer interview coding exercise.

## Running it

Requires [uv](https://docs.astral.sh/uv/getting-started/installation/). The project is pinned to Python 3.13 (3.14 also works);
uv downloads Python 3.13 itself if it is not already installed. Python 3.15 is not supported yet, because one of
marimo's dependencies has no pre-built package for it.

```
uv sync
uv run marimo edit exercises.py
```

Start the notebook from this directory, as it reads the data from `./data`.

## Resetting between candidates

Close the marimo editor first, then run:

```
git reset --hard && git clean -fdx -e .venv
```

This puts the notebook back to its committed state and removes anything the previous session created,
including exported files and marimo's saved session outputs, while keeping the Python environment.

## Data

Source: DfT [road traffic statistics](https://roadtraffic.dft.gov.uk/), downloads from data.gov.uk.
Welsh count points only, 2016 to 2025, reshaped into separate tables.
Contains public sector information licensed under the Open Government Licence v3.0.

| File | Grain | Key |
|------|-------|-----|
| `count_points.csv` | one row per count point: road, local authority, location, link length | `count_point_id` |
| `local_authorities.csv` | lookup | `local_authority_code` |
| `road_categories.csv` | lookup | `road_category` |
| `annual_traffic_flows.csv` | estimated annual average daily flow per count point per year, by vehicle type | `count_point_id`, `year` |
| `hourly_traffic_counts.csv` | manual hourly counts per count point, direction of travel and count date, by vehicle type | `count_point_id`, `count_date`, `hour`, `direction_of_travel` |
| `count_point_surveyors.csv` | the surveyor responsible for each count point | `count_point_id` |

`count_point_surveyors.csv` is fictional: names are made up, email addresses use `example.com`,
and phone numbers use Ofcom's reserved drama range. It contains no real personal data.

Empty values mean the figure was not available.
