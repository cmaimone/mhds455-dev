# Try Multiple Color Scales: One Map, Many Stories

## Overview

On a [choropleth map](https://www.storytellingwithdata.com/blog/what-is-a-choropleth-map), color does two jobs. Binning decides which areas are grouped together, and the color scheme decides how those groups read: as low to high, as above or below some middle value, as different or the same. The same data can tell very different stories depending on your choices.

In this assignment you will use the **Choropleth Color Lab**, an interactive map of real CDC estimates for U.S. counties, to see how those choices change what a viewer takes away, which choices support which messages, and how a map can be misleading even if it is technically correct.

No coding is needed. Open color_scale_lab.html in any web browser.  It needs an internet connection to load some supporting libraries and function correctly.

**This is a no-AI assignment.** You are expected to explore the map and answer the questions yourself.

## The data

The tool uses the [CDC's PLACES](https://www.cdc.gov/places/index.html) county estimates (2025 release). Each value is the age-adjusted percentage of adults in a county with a health condition or behavior.

| Measure in the tool | Who | Survey year | Direction |
|---|---|---|---|
| Diagnosed diabetes | Adults | 2023 | Higher is worse |
| Obesity | Adults (BMI 30 or higher, from self-reported height and weight) | 2023 | Higher is worse |
| Current cigarette smoking | Adults | 2023 | Higher is worse |
| Depression (ever told by a health professional) | Adults | 2023 | Higher is worse |
| No health insurance | Adults aged 18 to 64 | 2023 | Higher is worse |
| Routine checkup in the past year | Adults | 2023 | Higher is better |
| Colorectal cancer screening | Adults aged 45 to 75 | 2022 | Higher is better |
| All teeth lost | Adults aged 65 and older | 2022 | Higher is worse |

Things to know:

- These are **model-based estimates**, not direct counts. CDC combines the Behavioral Risk Factor Surveillance System (BRFSS) survey with Census population data to estimate each county. The original data includes confidence intervals on the estimates, but only the point estimates are shown here.
- Values are **age-adjusted**, so differences between counties are not just differences in how old their populations are.
- The 2025 release has no 2023-based estimates for **Kentucky and Pennsylvania**. Those states appear hatched for the 2023 measures.
- The **States** view is an approximation: each state's value is the adult-population-weighted average of its county estimates.
- Each bin includes its lower break and runs up to, but not including, its upper break.
- Bins are computed using data from across the US, not just the counties in the view or from a selected state.

Source: Centers for Disease Control and Prevention, *PLACES: County Data (GIS Friendly Format), 2025 release*, data.cdc.gov dataset i46a-9kgh.

## Before you start

1. Open the tool and read the panel **How each binning method picks its breaks** under the map.
2. Get acquainted with the tool features:
   - **Hover** over an area to see its value and bin.
   - **Click** an area (or use **Find and pin**) to pin it. The **Pinned areas** table shows its value, bin, and rank, and compares the first two pinned areas.
   - **Zoom** to magnify an area.  There is a choice in the View section of the controls to zoom to a specific state.
   - The **settings code** under the map records every setting. Pasting a code into **Settings code** and clicking **Apply** rebuilds that exact map.


## Part 1. Same data, different bins (Diagnosed diabetes)

For this section, you'll look at 3 versions of the map:

* Default map with Quantile bins: Diagnosed diabetes, **Counties**, **Binned**, **Quantile**, 5 bins, **Sequential**, **Blues**.

  Settings code: m-diabetes.g-c.s-b.b-quantile.k-5.f-seq.p-Blues.r-0.sb-1.v-none

* Same map, with **Equal interval** bins.
* Same map, with **Natural breaks (Jenks)** bins.

1. Record the range and the number of counties (n) in the darkest bin for each map.

| Interval Method | Darkest bin range | Count of counties in darkest bin |
|---|---|---|
| Quantile |   |   |
| Equal interval |   |   |
| Natural breaks (Jenks) |   |   |

2. Look at the histogram under the legend for each of the three maps. In 2 to 3 sentences, explain why the darkest bin holds so many more counties under one method than another. Refer to where the break lines fall relative to where most counties are.



3. Look at Illinois.  Find the counties with the highest and lowest diabetes values and pin them. Report each county's value. Under which of the three methods do these two counties look most different, and under which do they look most alike?

    * State:
    * Highest county:
    * Lowest county:
    * Method most alike:
    * Method most different:


4. A state health department is deciding where to place a new diabetes prevention program. Which of the three maps would you give them, and why? (2 to 3 sentences)




## Part 2. Small differences, different colors (Routine checkup)

View a map of Routine checkup in the past year using **Quantile**, 7 bins.

Settings code: m-checkup.g-c.s-b.b-quantile.k-7.f-seq.p-Blues.r-0.sb-1.v-none

5. On this map, color difference and value difference do not always go together.
    - \(a) Use the legend to find the bin with the widest range. Find and pin one county near the bottom of that bin and one near the top. Report both values and the difference the tool shows under the **Pinned areas** table. These two counties are the same color.

      * Widest bin:
      * County with a low value in bin:
      * County with a high value in bin:
      * Difference:

    - \(b) Unpin them. Now find two counties in **adjacent bins** whose values differ by **0.3 percentage points or less**. Pin both and report their values, their bins, and the difference. These two counties are different colors.

      * County 1:
      * County 2:
      * Difference:

    - \(c) In 1 to 2 sentences, compare the two pairs.



6. Use **Zoom to state** to zoom to Illinois.
    - \(a) How many different colors do your the counties show?

      * Number of colors across counties:

    - \(b) Hover to find the highest and lowest counties in the state. Report both values and the range (highest minus lowest).

      * Highest county:
      * Lowest county:
      * Range:

    - \(c) Switch to **Equal interval** (7 bins), then to **Continuous** (full data range). How many colors does Illinois show under equal interval, and how varied does it look under continuous?

      * Equal interval number of colors:
      * Continuous scale (full range) variation description:


7. Go back to **Quantile** and pin two **neighboring** counties in Illinois that are different colors but whose values differ by **less than 1 percentage point**. Move the **Number of bins** slider from 3 to 9. At which bin counts are the two counties the same color, and at which are they different? Repeat with **Equal interval**.

    * County 1 and value:
    * County 2 and value:
    * Quantile: Bin count 3:
    * Quantile: Bin count 4:
    * Quantile: Bin count 5:
    * Quantile: Bin count 6:
    * Quantile: Bin count 7:
    * Quantile: Bin count 8:
    * Quantile: Bin count 9:
    * Equal: Bin count 3:
    * Equal: Bin count 4:
    * Equal: Bin count 5:
    * Equal: Bin count 6:
    * Equal: Bin count 7:
    * Equal: Bin count 8:
    * Equal: Bin count 9:


8. A colleague puts the quantile map from question 5 on screen and says, "Look how much checkup rates vary from county to county." Write 2 to 4 sentences responding.






## Part 3. Diverging scales: where is the middle? (Obesity)

9. Switch to Obesity, **Continuous**, **Diverging**, **RdBu**, and check **Reverse direction** so that red means higher. Set the midpoint to **Median of the areas shown**. Record the midpoint value, the number of counties above the midpoint, and the share of adults living in them (from the statistics line). Then change the midpoint to **U.S. adult-population-weighted average** and record the same three things.

    Settings code: m-obesity.g-c.s-c.rg-full.f-div.p-RdBu.r-1.mid-median.st-sym.sb-1.v-none

    Median of the areas shown:

    * Midpoint:
    * Number of counties above the midpoint:
    * Share of adults living in counties above the midpoint:

    US adult population weighted average:

    * Midpoint:
    * Number of counties above the midpoint:
    * Share of adults living in counties above the midpoint:


10. In your own words, explain why the county median and the U.S. population-weighted average differ by several percentage points, and why most counties are above the U.S. average even though only about half of adults live in those counties. Use the map to describe the kinds of places that are blue when the midpoint is the U.S. average.



11. Keep the midpoint at the U.S. average. Switch **Stretch** between **Symmetric** and **Each side to its extreme**. Which side of the map changes the most, and why? Which version could mislead a reader, and how? (2 to 3 sentences)



12. Set a **Custom** midpoint at a value you can defend. Give the value, your reason or source for it, and one sentence on how the map's story changes compared with the initial plot in question 9.



## Part 4. Hue, rainbows, and color vision

13. Compare a rainbow palette and a perceptually ordered palette when the map is printed in black and white.
    - \(a) Set up the map: Depression, **Continuous**, **Full range**, **Sequential**, **Multi-hue**, **Turbo (rainbow)**, with **Simulate vision** set to **Typical**. Note which areas have the lowest values and which have the highest.

      Settings code: m-depression.g-c.s-c.rg-full.f-seq.p-Turbo.r-0.sb-1.v-none

      * Lowest value areas:
      * Highest value areas:

    - \(b) Set **Simulate vision** to **Grayscale (photocopy)**. In grayscale, what do the lowest-value areas and the highest-value areas look like? Name one region of the country that a reader of a black-and-white printout would likely misread, and say what they would conclude.

      * Lowest- and highest-value areas appearance:
      * Region of potential confusion:

    - \(c) Keeping Grayscale on, change the palette to **Viridis**. Can you still tell low values from high values? In 1 to 2 sentences, explain what Viridis does differently from Turbo that makes the difference.




14. Set **Simulate vision** back to **Typical**. Switch to **Binned**, **Equal interval**, 7 bins, **Diverging**, **Multi-hue**, **RdYlGn**. Now set **Simulate vision** to **Deuteranopia**. Which bins become hardest to tell apart? Repeat with **Two hues**, **RdBu**. Which palette holds up better, and what does that suggest about red-green diverging palettes?

    Settings code: m-depression.g-c.s-b.b-equal.k-7.f-div.p-RdYlGn.r-0.mid-median.st-sym.mb-0.sb-1.v-none

    * Hardest to tell apart (RdYlGn, Deuteranopia):
    * Hardest to tell apart (RdBu, Deuteranopia):
    * Which works better?:



15. Zoom to the whole US.  With **Typical** vision, **Binned**, **Quantile**, 9 bins, **Sequential**, **Single hue, Blues**, pin the county Cloud, KS using the **Find and pin an area** option on the left. Before hovering over the county or looking at the pinned details table, try to match its color to a bin in the legend, then hover to check. Then switch to **Multi-hue, YlGnBu**.  Report which palette made this easier and why you think so.

    Settings code: m-depression.g-c.s-b.b-quantile.k-9.f-seq.p-Blues.r-0.sb-1.v-none


## Part 5 or 6 (choose one)

### Part 5. Skewed data (No health insurance, ages 18 to 64)

16. Look at three versions of a map of No health insurance, binned, color scale of your choice.

    * **Equal interval**, 5 bins
    * **Head/tail breaks**; note how many bins it chooses.
    * **Quantile**, 5 bins

    For each of the three maps, write one sentence describing what a reader would most likely take away.

    * Number of bins head/tail:
    * Equal interval takeaway:
    * Head/tail takeaway:
    * Quantile takeaway:


17. Which of those three maps best supports the message "Lack of insurance among working-age adults is concentrated in a small number of places"? Which best supports "Even states with low uninsurance have counties that lag behind their neighbors"? Justify each choice in 1 to 2 sentences.

    * Lack of insurance concentrated:
    * Low uninsurance states have lagging counties:


18. Switch to **Continuous** and compare the color range options **Full data range** and **2nd to 98th percentile**. Name one region that looks different between the two. What does clamping the ends reveal, and what does it hide?




### Part 6. Counties or states? (Diagnosed diabetes)

19. Switch to Diagnosed diabetes, **States**, **Quantile**, 5 bins. Choose a state. Switch back to **Counties** and report the lowest and highest county values in your state. In 2 to 3 sentences, explain what the state map hides about your state and describe one situation where the state map would still be the better choice.

    Settings code: m-diabetes.g-s.s-b.b-quantile.k-5.f-seq.p-Blues.r-0.sb-1.v-none

    * State:
    * Highest county and value:
    * Lowest county and value:
    * What does the state view hide:
    * When is a state map a good choice:



## Part 7. Make the case

20. **An honest map.** Choose one of these messages:
    - A. "Lack of health insurance among working-age adults is concentrated in a few regions."
    - B. "In [choose a state], these counties are above the national average for [a measure you choose]."
    - C. "Colorectal cancer screening is lower in much of the West and Southwest than in the Northeast."

    Build the map that best supports the message without exaggerating it. Submit its settings code and the title you would give it. Then write 4 to 6 sentences justifying your choices of binning method and number of bins (or continuous), sequential or diverging scheme, palette, and midpoint if you used one. Name one alternative setting you tried and rejected, and why.


## Part 8. Takeaways

21. What are three lessons about color scales you'll take away from this assignment?

* 1)
* 2)
* 3)


