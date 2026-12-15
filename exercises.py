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
    ## Q2: Annual traffic trend

    **Tables:** `annual_traffic_flows`.

    For each year from 2016 to 2025, calculate the total daily traffic across all count points in Wales and the percentage change on the previous year.

    Return 10 rows with these columns:

    | year | count_points | total_vehicles | pct_change |
    |---|---|---|---|

    - `count_points` is the number of count points that year.
    - `total_vehicles` is the sum of `all_motor_vehicles`.
    - `pct_change` is the change in `total_vehicles` on the previous year, as a percentage rounded to 1 decimal place. It is `null` for 2016.
    - Order by `year`.

    **Suggested steps**
    1. Calculate `count_points` and `total_vehicles` for each year.
    2. Add `pct_change`. A window function can give you the previous row's value.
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

    **Part B.** Fix the query so that it reports the correct totals.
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


@app.cell
def _(mo):
    _df = mo.sql(
        f"""
        -- Q3 Part B answer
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
