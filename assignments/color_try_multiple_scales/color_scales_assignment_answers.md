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
| Quantile | 12.9–23.8 | 610 |
| Equal interval | 20.24–23.8 | 11 |
| Natural breaks (Jenks) | 16.4–23.8 | 94 |

2. Look at the histogram under the legend for each of the three maps. In 2 to 3 sentences, explain why the darkest bin holds so many more counties under one method than another. Refer to where the break lines fall relative to where most counties are.

   Look for:

   * The distribution is right-skewed: most counties are between about 8 and 14, with a long tail out to 23.8.
   * Quantile puts the same number of counties (about 590) in each bin, so the top break (12.9) sits inside the bulk of the distribution and the darkest bin takes the whole upper fifth.
   * Equal interval splits the 6.0–23.8 range into equal 3.56-point widths, so the top break (20.24) falls far out in the tail where few counties are (n = 11).
   * Jenks puts its top break (16.4) at a gap in the upper tail, between the other two (n = 94).
   * Strong answers refer to the histogram (where the break lines sit relative to the tall bars), not just the method definitions.



3. Look at Illinois.  Find the counties with the highest and lowest diabetes values and pin them. Report each county's value. Under which of the three methods do these two counties look most different, and under which do they look most alike?

    * State: Illinois
    * Highest county: Pulaski, IL, 14.5
    * Lowest county: Monroe, IL, 7.8
    * Method most alike: Equal interval (bins 1 and 3 of 5)
    * Method most different: Quantile (bins 1 and 5 of 5, lightest vs. darkest). Jenks is in between (bins 1 and 4).


4. A state health department is deciding where to place a new diabetes prevention program. Which of the three maps would you give them, and why? (2 to 3 sentences)

   Look for:

   * Any of the three can be defended; grade the reasoning, which should tie the method to the decision.
   * Quantile: shows relative ranking, useful for picking the top 20% of counties to prioritize, but can make modest differences look large.
   * Equal interval: makes the size of the differences honest and highlights the few counties with very high prevalence (the 11 in the top bin), but leaves most of the country in two bins.
   * Jenks: a middle ground that separates the high tail (94 counties) without crowding most counties into one bin; harder to explain to a non-technical audience.
   * Mentions what the department would need (where need is highest, how many sites, whether to rank or to find outliers).




## Part 2. Small differences, different colors (Routine checkup)

View a map of Routine checkup in the past year using **Quantile**, 7 bins.

Settings code: m-checkup.g-c.s-b.b-quantile.k-7.f-seq.p-Blues.r-0.sb-1.v-none

5. On this map, color difference and value difference do not always go together.
    - \(a) Use the legend to find the bin with the widest range. Find and pin one county near the bottom of that bin and one near the top. Report both values and the difference the tool shows under the **Pinned areas** table. These two counties are the same color.

      * Widest bin: 60.2–71.0 (10.8 points wide)
      * County with a low value in bin:
      * County with a high value in bin:
      * Difference:

    - \(b) Unpin them. Now find two counties in **adjacent bins** whose values differ by **0.3 percentage points or less**. Pin both and report their values, their bins, and the difference. These two counties are different colors.

      * County 1:
      * County 2:
      * Difference:

    - \(c) In 1 to 2 sentences, compare the two pairs.

      Look for:

      * The same-color pair from (a) can differ by several points (up to 10.7 within the 60.2–71.0 bin), while the different-color pair from (b) differs by 0.3 points or less.
      * Conclusion: on a quantile map, a color change does not mean a large value change, and the same color does not mean similar values.
      * Uses the actual differences reported in (a) and (b).



6. Use **Zoom to state** to zoom to Illinois.
    - \(a) How many different colors do your the counties show?

      * Number of colors across counties: 5 (bins 3 to 7 of 7s)

    - \(b) Hover to find the highest and lowest counties in the state. Report both values and the range (highest minus lowest).

      * Highest county: St. Clair, IL, 78.3 (the only Illinois county in the top bin, because 78.3 is exactly the bin's lower break)
      * Lowest county: Kane, IL, 74.4
      * Range: 3.9 percentage points

    - \(c) Switch to **Equal interval** (7 bins), then to **Continuous** (full data range). How many colors does Illinois show under equal interval, and how varied does it look under continuous?

      * Equal interval number of colors: 2 (98 counties in the 73.8–77.2 bin, 4 in 77.2–80.6)
      * Continuous scale (full range) variation description: Nearly uniform. Illinois spans only 74.4–78.3 of a 60.2–84.0 color range, so counties show only slight shade differences.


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

   Look for:

   * Pushes back: the quantile map exaggerates variation because its middle bins are only about 1 point wide (narrowest 74.8–75.9, 1.1 points).
   * Uses numbers from Q5 to Q7, for example: neighboring counties 0.3 points or less apart get different colors; all 102 Illinois counties fall within 3.9 points but show 5 colors; equal interval shows Illinois in 2 colors and continuous looks nearly uniform.
   * May note that the full national range (60.2 to 84.0) is real, but most counties are tightly packed in the middle.
   * Suggests an alternative (equal interval, continuous, or fewer bins) or a caption that states the actual range.






## Part 3. Diverging scales: where is the middle? (Obesity)

9. Switch to Obesity, **Continuous**, **Diverging**, **RdBu**, and check **Reverse direction** so that red means higher. Set the midpoint to **Median of the areas shown**. Record the midpoint value, the number of counties above the midpoint, and the share of adults living in them (from the statistics line). Then change the midpoint to **U.S. adult-population-weighted average** and record the same three things.

    Settings code: m-obesity.g-c.s-c.rg-full.f-div.p-RdBu.r-1.mid-median.st-sym.sb-1.v-none

    Median of the areas shown:

    * Midpoint: 38.2
    * Number of counties above the midpoint: 1,462
    * Share of adults living in counties above the midpoint: 20%

    US adult population weighted average:

    * Midpoint: 33.32
    * Number of counties above the midpoint: 2,461
    * Share of adults living in counties above the midpoint: 51%


10. In your own words, explain why the county median and the U.S. population-weighted average differ by several percentage points, and why most counties are above the U.S. average even though only about half of adults live in those counties. Use the map to describe the kinds of places that are blue when the midpoint is the U.S. average.

    Look for:

    * The median treats every county equally; the population-weighted average weights counties by number of adults.
    * Most counties are small and rural, and many of them have higher obesity. A small number of large, populous counties (mostly urban and suburban) have lower obesity and pull the weighted average down.
    * So 2,461 of 2,956 counties are above the U.S. average, but they hold only about half (51%) of adults.
    * Blue counties with the U.S.-average midpoint: large metro areas and some affluent or resort areas, for example coastal California, the Northeast corridor, Colorado's Front Range and mountain counties, parts of Utah, and other big-city counties.
    * Strong answers connect the explanation to the numbers from Q9, not just a general definition.



11. Keep the midpoint at the U.S. average. Switch **Stretch** between **Symmetric** and **Each side to its extreme**. Which side of the map changes the most, and why? Which version could mislead a reader, and how? (2 to 3 sentences)

    Look for:

    * The blue (below-average) side changes most.
    * Why: the data extend about 16 points below the U.S. average (33.32 down to 17.1) but about 21 points above (up to 54.0). With symmetric stretch, the blue side never reaches the darkest blue; with each side stretched to its extreme, the lowest county (17.1) gets the darkest blue.
    * Misleading version: each side to its extreme. Equal color intensity no longer means equal distance from the midpoint, so below-average counties look as extreme as the highest red counties even though their deviation is smaller.
    * Symmetric keeps color distance proportional to value distance on both sides.



12. Set a **Custom** midpoint at a value you can defend. Give the value, your reason or source for it, and one sentence on how the map's story changes compared with the initial plot in question 9.

    Look for:

    * Any value is acceptable if the reason is stated and defensible: for example a round threshold, a published target such as a Healthy People 2030 objective, a state average, or a value from another source.
    * If they use a target or benchmark, check that they name the source. Note that Healthy People obesity targets are based on measured (NHANES) data, while these estimates are self-reported, so a good answer may acknowledge that the numbers are not directly comparable.
    * Describes how the map changes relative to Q9 (for example more or fewer red counties, a different region becoming the dividing line) and what story that tells.



## Part 4. Hue, rainbows, and color vision

13. Compare a rainbow palette and a perceptually ordered palette when the map is printed in black and white.
    - \(a) Set up the map: Depression, **Continuous**, **Full range**, **Sequential**, **Multi-hue**, **Turbo (rainbow)**, with **Simulate vision** set to **Typical**. Note which areas have the lowest values and which have the highest.

      Settings code: m-depression.g-c.s-c.rg-full.f-seq.p-Turbo.r-0.sb-1.v-none

      * Lowest value areas: Look for parts of Nebraska, New Jersey, Florida, Georgia, and some Alaska and Hawaii counties. The minimum is Aleutians East, AK (12.3).
      * Highest value areas: West Virginia and Tennessee (Appalachia), which hold almost all of the 100 highest counties. The maximum is Logan, WV (36.2).

    - \(b) Set **Simulate vision** to **Grayscale (photocopy)**. In grayscale, what do the lowest-value areas and the highest-value areas look like? Name one region of the country that a reader of a black-and-white printout would likely misread, and say what they would conclude.

      * Lowest- and highest-value areas appearance: Both are dark. Turbo's lightness rises from very dark at the low end to lightest in the middle, then falls again to dark at the high end, so the extremes look alike and mid-range values look lightest.
      * Region of potential confusion: Answers vary. Look for a low-value area (for example the darkest counties in Alaska or Hawaii, or low counties in Nebraska) that looks about as dark as Appalachia, so a reader assuming dark = high would conclude those areas have high depression. Or the reverse: West Virginia and Tennessee could be read as low.

    - \(c) Keeping Grayscale on, change the palette to **Viridis**. Can you still tell low values from high values? In 1 to 2 sentences, explain what Viridis does differently from Turbo that makes the difference.

      Look for:

      * Yes: with Viridis, low values are dark and high values are light, so the order survives in grayscale.
      * Viridis's lightness increases steadily from one end to the other (perceptually ordered); Turbo's lightness goes up and then back down, so its order depends on hue, which grayscale removes.
      * May mention that Turbo's hue changes also create false boundaries in color, but the key point is lightness order.




14. Set **Simulate vision** back to **Typical**. Switch to **Binned**, **Equal interval**, 7 bins, **Diverging**, **Multi-hue**, **RdYlGn**. Now set **Simulate vision** to **Deuteranopia**. Which bins become hardest to tell apart? Repeat with **Two hues**, **RdBu**. Which palette holds up better, and what does that suggest about red-green diverging palettes?

    Settings code: m-depression.g-c.s-b.b-equal.k-7.f-div.p-RdYlGn.r-0.mid-median.st-sym.mb-0.sb-1.v-none

    * Hardest to tell apart (RdYlGn, Deuteranopia): Bins 3 and 5 (19.13–22.54 and 25.96–29.37) become almost identical, even though they are on opposite sides of the midpoint. Bins 4 and 5 are the closest adjacent pair. The two ends (bins 1 and 7) also become much more similar than in typical vision.
    * Hardest to tell apart (RdBu, Deuteranopia): Bins 4 and 5 are the least distinct, but they are about as distinct as in typical vision; all bins remain distinguishable.
    * Which works better?: RdBu. Red-green diverging palettes lose the contrast between their two sides for viewers with red-green color vision deficiency, so values above and below the midpoint can look the same. A blue-based diverging palette keeps the two sides distinct.



15. Zoom to the whole US.  With **Typical** vision, **Binned**, **Quantile**, 9 bins, **Sequential**, **Single hue, Blues**, pin the county Cloud, KS using the **Find and pin an area** option on the left. Before hovering over the county or looking at the pinned details table, try to match its color to a bin in the legend, then hover to check. Then switch to **Multi-hue, YlGnBu**.  Report which palette made this easier and why you think so.

    Settings code: m-depression.g-c.s-b.b-quantile.k-9.f-seq.p-Blues.r-0.sb-1.v-none

    * Cloud, KS: 23.1, bin 4 of 9 (22.3–23.4)

    Look for:

    * Most students should find the multi-hue YlGnBu palette easier: with 9 bins, neighboring shades of a single blue are hard to tell apart, while multi-hue adds a hue change as well as a lightness change between bins.
    * An answer that single-hue was easier is acceptable if justified (for example, its order is more obvious).
    * Reports whether their guess before hovering was correct, and the bin they guessed.


## Part 5 or 6 (choose one)

### Part 5. Skewed data (No health insurance, ages 18 to 64)

16. Look at three versions of a map of No health insurance, binned, color scale of your choice.

    * **Equal interval**, 5 bins
    * **Head/tail breaks**; note how many bins it chooses.
    * **Quantile**, 5 bins

    For each of the three maps, write one sentence describing what a reader would most likely take away.

    * Number of bins head/tail: 4 (breaks at 11.67, 16.04, and 20.94)
    * Equal interval takeaway: Look for: almost the whole country looks low (94.8% of counties are in the two lightest bins); high uninsurance stands out only in south and west Texas (43 of the 44 counties in the two darkest bins are in Texas).
    * Head/tail takeaway: Look for: most of the country is in the lowest bin (1,824 counties below the mean of 11.67); a concentrated high group (126 counties, 98 of them in Texas) plus scattered elevated counties in the South and Southwest.
    * Quantile takeaway: Look for: variation everywhere, with Texas, Georgia, Florida, and much of the South and Southwest looking high, and the Upper Midwest (Iowa, Minnesota, North Dakota, Wisconsin), Michigan, and New York looking low. The top bin (14.4–43.7) lumps very different counties together.


17. Which of those three maps best supports the message "Lack of insurance among working-age adults is concentrated in a small number of places"? Which best supports "Even states with low uninsurance have counties that lag behind their neighbors"? Justify each choice in 1 to 2 sentences.

    * Lack of insurance concentrated: Equal interval or head/tail breaks. Both reserve the dark colors for the small number of counties with very high values, so concentration in Texas and a few other places stands out.
    * Low uninsurance states have lagging counties: Quantile. It spreads colors across the low end of the distribution, so differences among counties in low-uninsurance states (for example in the Midwest or Northeast) are visible.


18. Switch to **Continuous** and compare the color range options **Full data range** and **2nd to 98th percentile**. Name one region that looks different between the two. What does clamping the ends reveal, and what does it hide?

    Look for:

    * Region that changes: for example Georgia and Florida, Oklahoma, New Mexico and Arizona, or central Washington, which go from near-uniform light to visibly varied.
    * Reveals: variation among most counties that the extreme Texas values (up to 43.7) had compressed into the light end of the scale.
    * Hides: differences above 26.49, the 98th percentile. Much of south and west Texas becomes one uniform dark block, and the most extreme counties look the same as moderately high ones.
    * May note that the legend's ≤ and ≥ marks signal the clamping, and that a reader could miss them.




### Part 6. Counties or states? (Diagnosed diabetes)

19. Switch to Diagnosed diabetes, **States**, **Quantile**, 5 bins. Choose a state. Switch back to **Counties** and report the lowest and highest county values in your state. In 2 to 3 sentences, explain what the state map hides about your state and describe one situation where the state map would still be the better choice.

    Settings code: m-diabetes.g-s.s-b.b-quantile.k-5.f-seq.p-Blues.r-0.sb-1.v-none

    * State:
    * Highest county and value:
    * Lowest county and value:
    * What does the state view hide: Look for: the range of county values within the state (the spread between the counties they reported), and that a single state color averages away high-need counties.
    * When is a state map a good choice: Look for: when the audience or decision works at the state level (state policy or funding, comparing states), when county estimates are unavailable or less reliable, or when a simpler, less cluttered map is the point.



## Part 7. Make the case

20. **An honest map.** Choose one of these messages:
    - A. "Lack of health insurance among working-age adults is concentrated in a few regions."
    - B. "In [choose a state], these counties are above the national average for [a measure you choose]."
    - C. "Colorectal cancer screening is lower in much of the West and Southwest than in the Northeast."

    Build the map that best supports the message without exaggerating it. Submit its settings code and the title you would give it. Then write 4 to 6 sentences justifying your choices of binning method and number of bins (or continuous), sequential or diverging scheme, palette, and midpoint if you used one. Name one alternative setting you tried and rejected, and why.

    Look for:

    * Message A (uninsurance concentrated): equal interval or head/tail breaks with a sequential palette; quantile would make the whole South look high. Rejecting quantile, or rejecting a diverging scheme because there is no meaningful midpoint, is a good alternative to discuss.
    * Message B (above the national average): a diverging scheme with the midpoint set to the U.S. population-weighted average, zoomed to the chosen state; ideally symmetric stretch. A good answer explains why the median is the wrong midpoint for this message.
    * Message C (screening lower in the West and Southwest): a sequential scheme, binned or continuous; higher is better for this measure, so check that the color direction makes sense (for example, reversed so lower screening is darker, or a clear legend).
    * Title states the message.
    * The justification covers each choice asked for and is consistent with the settings code they submitted (paste the code into the tool to check).


## Part 8. Takeaways

21. What are three lessons about color scales you'll take away from this assignment?

* 1)
* 2)
* 3)

Look for:

* Three distinct lessons grounded in the assignment, for example: binning method changes the story; quantile bins can exaggerate small differences; equal interval can hide variation in skewed data; the midpoint of a diverging scale is a claim; rainbow palettes fail in grayscale; red-green palettes fail for color vision deficiency; aggregating to states hides within-state variation.
* Better answers connect a lesson to something specific they saw in the tool.



