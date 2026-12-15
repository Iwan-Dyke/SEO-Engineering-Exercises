import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Practical Exercise: Road Traffic Cymru

    This exercise uses road traffic count data for Wales, published by the Department for Transport, 2016 to 2025.

    There are four questions, to be completed in 30 minutes. For questions 1 to 3, write your answers in the cells labelled "answer". You can add more cells if you need them.

    ## Data

    | Table | Each row represents | Intended key |
    |---|---|---|
    | `count_points` | A location on a road where traffic is counted | `count_point_id` |
    | `local_authorities` | A local authority area (22 in Wales) | `local_authority_code` |
    | `road_categories` | A road category, and whether it is Major or Minor | `road_category` |
    | `annual_traffic_flows` | The estimated average daily traffic at one count point in one year | `count_point_id` + `year` |
    | `hourly_traffic_counts` | One hour of a manual count at one count point, in one direction of travel, on one date | `count_point_id` + `count_date` + `hour` + `direction_of_travel` |
    | `count_point_surveyors` | The surveyor responsible for a count point, with their contact details | `count_point_id` |

    How they join:

    ```
    local_authorities --local_authority_code--+
                                              |
    road_categories ----road_category---------+-- count_points --count_point_id--+-- annual_traffic_flows
                                                                                 +-- hourly_traffic_counts
                                                                                 +-- count_point_surveyors
    ```

    `all_motor_vehicles` is the main traffic measure in both traffic tables.
    """)


@app.cell(hide_code=True)
def _(mo):
    _df = mo.sql(
        f"""
        create or replace table count_points as select * from read_csv('data/count_points.csv');
        create or replace table local_authorities as select * from read_csv('data/local_authorities.csv');
        create or replace table road_categories as select * from read_csv('data/road_categories.csv');
        create or replace table annual_traffic_flows as select * from read_csv('data/annual_traffic_flows.csv');
        create or replace table hourly_traffic_counts as select * from read_csv('data/hourly_traffic_counts.csv');
        create or replace table count_point_surveyors as select * from read_csv('data/count_point_surveyors.csv');
        """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Q1: Count points by local authority

    **Tables:** `count_points`, `local_authorities`.

    Which five local authorities have the most count points?

    Return 5 rows with these columns:

    | local_authority_name | count_points |
    |---|---|

    Order by `count_points` descending, then `local_authority_name`.
    """)


@app.cell
def _(mo):
    _df = mo.sql(
        f"""
        -- Q1 answer
        select 'write your query here' as todo
        """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Q2: Traffic by road category

    **Tables:** `annual_traffic_flows`, `count_points`, `road_categories`.

    For 2025, what was the total daily traffic on each road category, and how does each category rank within its road type (Major or Minor)?

    Return 5 rows with these columns:

    | road_type | description | count_points | total_vehicles | rank_in_road_type |
    |---|---|---|---|---|

    - `count_points` is the number of count points on that road category.
    - `total_vehicles` is the sum of `all_motor_vehicles`.
    - `rank_in_road_type` is 1 for the busiest category within each road type, 2 for the next, and so on.
    - Order by `road_type`, then `rank_in_road_type`.

    **Suggested steps**
    1. Join the tables and calculate `count_points` and `total_vehicles` for each road category in 2025.
    2. Add `rank_in_road_type`. A window function can rank rows within each road type.
    """)


@app.cell
def _(mo):
    _df = mo.sql(
        f"""
        -- Q2 answer
        select 'write your query here' as todo
        """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Q3: Data quality investigation

    **Tables:** `hourly_traffic_counts`, `count_points`, `local_authorities`.

    A colleague wrote the query below to report the total traffic counted in Denbighshire each year.
    A stakeholder says the 2022 total looks about twice as high as it should be.

    **Part A.** Find out why the 2022 total is wrong.

    **Part B.** Fix the colleague's query, in its cell, so that it reports the correct totals.
    """)


@app.cell
def _(count_points, hourly_traffic_counts, local_authorities, mo):
    _df = mo.sql(
        f"""
        -- Colleague's query
        select
            year(hourly.count_date) as year,
            count(*) as hourly_counts,
            sum(hourly.all_motor_vehicles) as total_vehicles
        from hourly_traffic_counts as hourly
        inner join count_points
            on hourly.count_point_id = count_points.count_point_id
        inner join local_authorities
            on count_points.local_authority_code = local_authorities.local_authority_code
        where local_authorities.local_authority_name = 'Denbighshire'
        group by year(hourly.count_date)
        order by year
        """
    )


@app.cell
def _(mo):
    _df = mo.sql(
        f"""
        -- Q3 Part A answer
        select 'write your query here' as todo
        """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Q4: Code review

    The transport analytics team has asked for a monthly export, which they will share with partner organisations. Their requirements are:

    1. A CSV file with one row per local authority.
    2. The file requirements list the following columns:

       | Column | Description |
       |---|---|
       | `local_authority_code` | The local authority code |
       | `local_authority_name` | The local authority name |
       | `year` | The year the figures are for |
       | `count_points` | The number of count points in the local authority |
       | `total_daily_vehicles` | The total of `all_motor_vehicles` across those count points |
       | `total_daily_hgvs` | The total of `all_HGVs` across those count points |

    3. The figures are for the latest year in `annual_traffic_flows`.

    A junior engineer has written the code below to meet these requirements, and has asked for it to be released to production.

    Read the code, run it and check the outputs. Talk us through whether it should go into production, and what you would ask the engineer to change.
    """)


@app.function
def export_la_traffic():
    import duckdb

    year = 2024
    df = duckdb.sql(f"""
        select *
        from annual_traffic_flows a, count_points c, local_authorities l, count_point_surveyors s
        where a.count_point_id = c.count_point_id
        and c.local_authority_code = l.local_authority_code
        and s.count_point_id = c.count_point_id
        and a.year = {year}
    """).df()

    try:
        df.to_csv("data/la_traffic.csv", mode="a", index=False)  # mode "a" = append to the end of the file
    except:
        pass

    print("Export complete")


@app.cell
def _():
    # Run the export
    export_la_traffic()


@app.cell
def _(mo):
    _df = mo.sql(
        f"""
        -- The exported file
        select *
        from read_csv('data/la_traffic.csv')
        order by local_authority_name
        """
    )


if __name__ == "__main__":
    app.run()
