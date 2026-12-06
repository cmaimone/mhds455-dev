# How to Use AI Effectively for Visualization

**Topic:** [Course Start: Logistics, AI, Tools, Intros](../topics/topic_course_start.md)

This page covers practical approaches for working with AI on visualization assignments in this course. It assumes you've read the [AI Policy](ai_policy.md), which explains what is and isn't permitted.


## Have AI Write Code, Not Visualizations

Ask AI to write code that creates a visualization, not to produce the visualization itself. Many AI tools can generate an image of a chart or draw one directly from data you upload. Don't use those features for this course (or in your work generally). When AI produces an image directly, you can't see what it did with the data, you can't check whether the values plotted are correct, and you can't reproduce or make small edits to the result. AI image generators in particular are known to invent values, mislabel axes, and produce charts that look plausible but don't match the data.

Code gives you a record of every decision: what data was read in, how it was filtered and transformed, and how each element of the chart was specified. You can read it, run it, change it, and rerun it when the data changes. You'll also be asked to submit your code with many assignments.

It is OK to have your AI tool execute the code that it writes, if it has that capability.


## Try Different Tools

Because AI writes the code, you aren't limited to the language you know best. Choose the tool that fits the assignment. Some reasonable starting points:

* **R** (ggplot2 and its extensions) for most static statistical graphics
* **Python** (matplotlib, seaborn, plotnine, Altair, Plotly) as an alternative for static or interactive graphics
* **JavaScript frameworks** (D3, Observable Plot, Vega-Lite, Chart.js) for interactive, animated, or highly custom visualizations displayed in a web browser
* **Specialized tools** for specific needs, such as gt or Great Tables for formatted tables, or Leaflet for interactive maps

If you aren't sure what would work well, ask AI to suggest a few options and explain the tradeoffs before writing any code. Trying a tool you haven't used before is part of the point of the course. You'll still need to be able to run the code and check it, so expect to spend some time getting a new environment set up. AI can help with that too.

You can also use visualization tools like Excel, Power BI, and Tableau, but they vary in how useful AI is likely to be, and they may require a specific subscription to integrate AI directly into the tool.  If you use these types of tools, instead of sharing the code they produce, you'll need to share the file or environment you're working in with the instructor.  Point-and-click or GUI-based tools are only recommended if you already use them in your work.  While they are used extensively in industry, code-based tools are still the best approach for analytical reproducibility.


## Output to HTML

Many assignments ask you to combine writing and visualizations: a data story, a set of charts with explanations, or a visualization you created with a reflection about it. HTML is often the best format for this, as you can easily combine graphics and text, and you can include interactive elements in the file as needed.

You have two main options to generate html documents. You can ask AI to generate an HTML page directly, with the text and visualizations together. Or you can work in Quarto (or R Markdown, or a Jupyter notebook) and render the document to HTML. Quarto is a good choice when you want the analysis code and the writing in the same file and want to be able to rerun everything.

Where possible, make your HTML files standalone: a single file that contains everything needed to display it, including images, data, styles, and scripts. A standalone file can be opened by anyone, submitted as a single attachment, and will still work later. In Quarto, set `embed-resources: true` in the document options. When asking AI to write an HTML page directly, say that you want a single self-contained file with no external dependencies other than (if needed) JavaScript libraries loaded from a CDN, and data embedded in the file rather than loaded from a separate file.

A standalone file isn't always feasible or the best choice, but it's a good thing to aim for.


## Write a Clear Specification

If you don't tell AI what you want, it will make assumptions. Sometimes they will be reasonable; often they won't match what you need. The more specific you are, the closer the first result will be, and the more the result will reflect your decisions rather than the AI's defaults.

A good specification for a visualization includes:

* **Audience**: who will look at it and their characteristics
* **Message**: what the viewer should understand or take away
* **Chart type**: what kind of chart, or the options you want to consider
* **Data decisions**: which variables, which subset of the data, how to handle missing values, how to group or aggregate, what to calculate
* **Design details**: labels, titles, colors, ordering, annotations, and anything else that matters for this chart
* **Output**: language or tool, file format, and size

For example, instead of "make a bar chart of deaths by cause," try something like:

> Write R code using ggplot2 to create a horizontal bar chart from the attached CSV. The audience is hospital administrators without a statistics background. The message is that COVID-19 was the third leading cause of death for adults 65 and older in 2020, behind only heart disease and cancer. Filter to 2020 and the three age groups 65 and older, combine sexes, exclude the "Other natural causes" category, and show the remaining causes by total deaths, sorted from largest to smallest. Highlight the COVID-19 bar in a single accent color and show the rest in gray. Label bars directly with counts instead of using an x-axis. Write a title that states the main finding. Save as a 7x5 inch PNG.

You don't have to know all of this before you start, but you should know it by the time you're done. Which leads to the next point.


## Ask AI to Ask You Questions First

A useful way to start a task is to describe what you're trying to do and ask AI to ask you questions before it writes anything. For example: "Before writing any code, ask me questions about anything you need to know to do this well. Ask one at a time." This makes the AI surface the decisions it would otherwise make silently: Should missing values be dropped or shown? Should rates be age-adjusted? Who is this for? Answering these questions is the work of planning the visualization, and it's work you should be doing anyway.

You can also ask AI to propose a plan and wait for your approval before proceeding, or to give you a few different approaches to choose from.


## Iterate and Review

Working with AI is a conversation, not a single request. Expect to go through multiple rounds: look at the output, decide what isn't right, and ask for specific changes. "Make it better" won't get you far. "The labels on the y-axis overlap; shorten them or wrap them onto two lines" will.

Review everything AI produces. Run the code yourself. Look at the visualization carefully: Do the values look right? Do the labels match the data? Does it say what you intended? Read the code, at least enough to understand what it does at each step. If you don't understand part of it, ask AI to explain. When something seems wrong, check it against the data directly rather than asking the AI whether it's correct.

If a conversation gets long and the AI starts losing track of earlier decisions or introducing new errors, start a new session with a summary of what you've decided and the current version of the code.


## Pay Attention to Data Decisions

This is the most important area to review, and the easiest to overlook. Before a chart can be made, the data usually has to be filtered, cleaned, reshaped, joined, aggregated, or otherwise transformed. AI will make these choices for you if you don't, and it won't always tell you it made them. Common examples include dropping rows with missing values, choosing which category to use when categories overlap, treating codes like 999 or "Unknown" as real values, summing values that shouldn't be summed (such as rates or overlapping totals), picking a subset of years or groups, and choosing counts when rates would be more appropriate.

Don't rely on AI's judgment about these decisions. You are responsible for the data choices in your work. Read the data processing steps in the code line by line. Check the data yourself before and after each major step: how many rows are there, what values does each variable take, are there missing values, do the totals make sense? Compare a few numbers in the final chart against the original data. When you make a decision about how to handle the data, state it explicitly in your instructions to the AI.

The example prompt above shows why this matters. An earlier draft of it asked for "the top 10 causes by total deaths" with the message that "the top three causes of death for adults 65 and older account for most deaths in that group." Checking the data showed two problems. First, the largest category in the data is "Other natural causes," a catch-all grouping of many causes. Asked for the top 10, AI would most likely put it first, and the chart would lead with a bar that doesn't represent a single cause. Second, the message wasn't true. Heart disease, cancer, and COVID-19 together accounted for about half of deaths in that age group in 2020, not most of them. The revised prompt excludes "Other natural causes" explicitly and states a message that matches the data. Neither problem would have been obvious from the prompt alone, and the AI wouldn't necessarily have flagged either one. It's your job to look at the data and make these calls.

There's an [assignment](../assignments/data_and_measures_evaluate_ai_data_handling.md) in the course that focuses on this.


## Use a Style Definition

If you want your visualizations to look consistent, don't describe your preferred fonts, colors, and layout from scratch each time. Put them in something reusable: a style guide document, a prompt you paste in at the start of a session, an AI skill or project instructions, a ggplot2 theme, a matplotlib style sheet, or a template file. This saves time and gives you consistent output across assignments. It also lets you make the design decisions once, deliberately, rather than accepting whatever defaults the AI picks.

You'll create one of these in the [Create a Design Template](../assignments/design_and_style_create_design_template.md) assignment, and you can use it for the rest of the course.


## Use AI for Feedback on Your Work

AI is useful for getting feedback on work you've done yourself. You can share a visualization (as an image or code) and ask for feedback on clarity, accessibility, or how well it communicates a particular message to a particular audience. Treat the feedback the way you would feedback from a colleague: some of it will be useful, some won't, and you decide what to act on.

Before submitting an assignment, you can also give AI the assignment instructions along with your work and ask it to check whether you've completed every required part. This is a quick way to catch a missing component or a requirement you misread.

Remember that AI is not permitted for writing critiques of other people's visualizations in this course. See the [AI Policy](ai_policy.md) for details.

## Sync Session 1

The first sync session of this course will show examples of working with AI responsibly and effectively, as well as answer any questions about AI use in the course or in data analysis in general.
