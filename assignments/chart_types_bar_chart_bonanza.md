# Bar Chart Bonanza

| | |
|---|---|
| **Topics** | [Chart Types](../topics/topic_chart_types.md) |
| **Due** | Week 2 |
| **Assignment type** | Core (written) |
| **Points** | 2 |
| **Resubmission deadline** | End of week 9 |

## Description

Bar charts are the workhorse of the data visualization world.  They are a good starting place for many different types of data.  The can be used to show:
* Counts or frequency data: this is the classic use case
* Proportions and percentages
* Summary values by group, such as means, although there are other visualization types that may be a better choice
* Changes in values (both positive and negative values)

When there are also groups in your data, there are many choices you can make about how to group and position bar segments and how to order the bars that affect what comparisons a viewer can easily make.  That's the goal of this assignment.


### Data

File: `us_deaths_by_cause_age_sex_2019_2020.csv` (400 rows, long format)

<!-- TODO: add the CSV to assignments/chart_types_bar_chart_bonanza/. It was built in the earlier redo2026 folder (assignments/bar_chart_variations/) and isn't in this repo yet. -->

| Column | Description |
|---|---|
| `year` | 2019 or 2020 |
| `sex` | Female, Male |
| `age_group` | 10 groups: 0-4, 5-14, 15-24, 25-34, 35-44, 45-54, 55-64, 65-74, 75-84, 85 years and over |
| `cause` | 10 underlying-cause categories (below) |
| `deaths` | Number of deaths |

Cause categories: Heart disease; Cancer; COVID-19; Stroke; Chronic lower respiratory disease; Alzheimer disease; Diabetes; Influenza and pneumonia; Other natural causes; External causes (injuries, overdoses, suicide, homicide).

Things to know:

- Each death is counted once, under its single underlying cause. The 10 causes are mutually exclusive and add up to all deaths for each year, sex, and age group, so you can sum across causes and compute shares of the total.
- COVID-19 did not exist as a cause of death in 2019, so all 2019 COVID-19 values are 0.
- The data contain counts only, not population sizes. A proportion you compute is a **share of deaths** (for example, "COVID-19 was 11% of deaths among 75-84 year olds"), not a death rate.

Source: National Center for Health Statistics, *AH Monthly Provisional Counts of Deaths for Select Causes of Death by Sex, Age, and Race and Hispanic Origin* (data.cdc.gov dataset 65mz-jvh5). Monthly counts were summed to years and across race and Hispanic origin. "Other natural causes" is natural-cause deaths not in the eight named causes; "External causes" is all-cause minus natural-cause deaths.

### Questions

Make bar charts to help answer 4 of the questions below.  The extent to which you use AI to help you create the visualizations, if at all, is up to you.

1. In 2020, for which causes of death do men and women differ the most?
2. In 2020, what were the leading causes of death for women, and were they the same for men?
3. In 2020, was COVID-19 a bigger part of the death toll for older adults than for middle-aged adults?
4. How does the mix of causes of death change across the life course?
5. What are the leading causes of death for young adults?
6. Deaths rose sharply from 2019 to 2020. Which causes accounted for that increase?

Think about:
* What comparisons need to be made and how you can position the bars to support that
* Whether to show count data or proportions
* How to stack or order groups
* What data to include

Plots need to have appropriate labels and titles but do not need to be styled or cleaned up for presentation.  The audience is internal use by you or your analysis team.  *For each visualization*, also answer the following questions: (no AI)
* What is the answer to the question that you get from the plot? (human)
  * What about the design of the visualization makes it appropriate for answering this question (1-2 sentences, human)
  * What is one other visualization type (not a bar chart) that could be used effectively with this data to answer the question (human)

## AI Use

<!-- TODO: AI guidance is currently in the Description section; move it here. -->

## What to Submit

* Single file (PDF, html, slides) with all visualizations and answers to the questions for each visualization.  Make sure to indicate which of the 6 questions each visualization is answering.
* Code to create the visualizations (R, Python, Javascript, etc.) or workbook/environment containing the data and the visualizations (Excel, Tableau, etc.).

## Meets Standard Criteria

<!-- TODO -->
