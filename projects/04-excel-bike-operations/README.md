# Bike rentals in Excel

[All projects](../../README.md#projects) · [Workbook](bike_operations.xlsx) · [Build script](build_workbook.mjs)

I used 731 days of bike rental data to practise Excel formulas and charts. The dashboard has year and day-type dropdowns, while a separate sheet keeps the full monthly report.

![Dashboard open in Excel](excel-charts.jpg)

## Working with the filters

Open `bike_operations.xlsx` in Excel and change **Year** or **Day type** on **Dashboard**. The four metrics and three charts use the same selection. **Dashboard data** contains the formulas; **Daily source** contains the observations. No macros or external connection are needed.

With **2012 / Working day** selected, the total is **1,436,146 rentals across 250 days**. Across both years, the data contain **3,292,679 rentals**, about **4,504 per day**. These are trips, not unique riders.

## Formula notes

I used `SUMIFS` for rentals and `COUNTIFS` for days. Dividing by observed days makes monthly comparisons more useful than just comparing totals. The year and day-type criteria come from `IF` formulas linked to the dropdowns.

The monthly report checks whether casual plus registered rentals equal the source total. I compared calculations across all nine filter combinations; [the saved checks](verification.json) record the results.

Weather averages use groups of 463, 247 and only 21 days. The last group is small, and the comparison does not account for season or year. The formulas also use fixed ranges, so adding new dates means extending them.

[Calculation sheet](dashboard-data.png) · [Daily source](daily-source.png) · [Monthly report](monthly-operations.png)

The optional build script requires `@oai/artifact-tool` in its authoring runtime. Opening and using the workbook does not require that tool.

**Data:** Fanaee-T (2013), [UCI Bike Sharing](https://doi.org/10.24432/C5W894), CC BY 4.0. [Source hashes](../../data/provenance.json).

The dashboard layout was inspired by Luke Barousse's [Excel Data Analytics Course](https://github.com/lukebarousse/Excel_Data_Analytics_Course).
