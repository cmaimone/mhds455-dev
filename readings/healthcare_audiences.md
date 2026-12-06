# Healthcare Audiences

**Topics:** [Audience](../topics/topic_audience.md), [Visualization in Healthcare](../topics/topic_visualization_in_healthcare.md)  
**Status:** to be modified (text below is the page from the previous course, unchanged)  
**Length:** TBD

<!-- TODO: revise. -->

---

There are many different audiences you might create data visualizations for in the healthcare industry.  

  - Patients 
  - Personal caregivers 
  - Doctors 
  - Nurses 
  - Clinical technicians and patient care technicians 
  - Researchers 
  - Hospital administrators 
  - Insurance executives 
  - Public health officials (CDC, local health departments) 
  - Legislators and government leaders 
  - General public 
  - Potential customers/patients 
  - Members of an analytics team 

This is in addition to the different roles that exist in any business: finance, HR, executive leadership, operations, marketing, and sales. 

Why does the audience matter? Whether it’s in healthcare or other industries, audiences have different needs when it comes to data visualizations: 

  - **Why are they looking** at the data visualization? Are they seeking out information, or are you bringing information to them? 
  - **What do you want them to do** after viewing the visualization? Are you trying to motivate new behavior or action, or are they facing a choice you’re trying to help them make? 
  - What **prior knowledge** or context do they have to help them interpret the visualization? Are the details in written text, or does the visualization stand alone? Are they already familiar with the data or variables being used? Do they have a prior expectation about what they should see in the visualization (I.e. it should trend up)? 
  - **What do they care about? **A business metric? Their risk of side effects from a treatment? Patient outcomes? Can the visualization be tied to their primary interests? 
  - What **constraints **(e.g. time, stress, visual impairments) do they have that affect their ability to “read” the visualization? How can you address any issues? 
  - What is their **level of data literacy** and familiarity with different data visualization types? If they’re not familiar with a given type of visualization, do they have the time and knowledge needed to understand it? 
  - What **format **(e.g. print, on a screen, on a phone) will they be viewing the visualization in? 

Let's look at some of the considerations for different audiences. 

#### **Researchers** 

Researchers are most commonly looking at a data visualization either in the context of an academic paper or within their lab or research team as a part of the research process. Detailed information is available in the text or already known to the researcher. They are familiar with the data visualization methods used in their field and willing to spend an extended period of time deciphering complex visualizations. Precision and accuracy are important considerations. They are often using a data visualization to evaluate whether other research claims are plausible or true; the visualization is supporting evidence, but not the only source of information. They are most typically viewing static visualizations on paper or on a computer monitor. They are likely to be suspicious of overly stylized visualizations that hide details or obscure the uncertainty that may exist in data. Use of error bars, annotations denoting statistical test results, and other additional information are encouraged. They typically want to draw their own conclusions, so while the information should be clear, labels and titles should be relatively neutral; you can still use titles and captions to help people know what they’re supposed to get from the visualization though. Complex, information-dense visualizations are more acceptable here than for other audiences, especially when under publication constraints (page limits on journal articles or grant applications). Remember: these are relative tendencies, and this is not license to create bad visualizations for researchers\! Many (probably most) visualizations in academic publications could be drastically improved within these constraints. 

*More likely to use: *minor tick marks and grid lines; error bars; longer captions; simple colors and/or black and white (in print publications); plot types that show distributions (vs. only summary measures) 

*Less likely to use: *colors for highlighting (i.e. a single bar); action-focused titles; custom fonts; style choices that are only about style (vs. for clarity) 

 

#### **Doctors** 

Doctors may be viewing visualizations in a few situations, but a common one is to make some decision about patient care. This may be part of continuing education to evaluate new screening recommendations or prescription options, or to make an immediate decision based on a test result. They need the visualization to inform their actions and what they will recommend to their patients. Doctors have a great deal of contextual medical knowledge, but they may have only moderate levels of data literacy and familiarity with different types of data visualizations. They are often under time constraints. They typically do not need the level of precision of a researcher, but they do need to understand variability in risks, effects, or results. They may need paired visualizations to understand both benefits and potential risks. Like researchers, labels on such visualizations should typically be neutral (vs. guiding or leading), but summary recommendation information with recommended courses of action can be useful when paired with a visualization. Include any context that the viewer would need to make appropriate decisions (e.g. ranges of “normal” values, actionable thresholds). 

*More likely to use: *annotations that indicate normal or risky ranges of variables; multiple visualizations used together to show both positive and negative aspects; findings or action items repeated in text (in the visualization itself or accompanying text) to avoid any ambiguity or questions about interpretation; medical terminology and abbreviations  

*Less likely to use: *novel visualization types that take longer to interpret; visualizations that show only summary measures and ignore ranges in outcomes or results; colors that don’t have a specific meaning; special fonts 

 

#### **Patients** 

Patients may be viewing a visualization of a test result, consuming information intended to change their behavior, assessing or understanding the risk of a procedure, or learning about the long-term prognosis for a medical condition. While each of these circumstances has its own challenges, there are some common elements. Patients are often not at their best in various ways. They may have just received bad news or a new diagnosis, they may be actively dealing with a medical issue, or they be tired from dealing with the healthcare system. This means that clarity is of the utmost importance. Only include one message or idea per visualization. Do not include any information that is not directly needed. Concrete numbers (e.g. 1 in 4 people vs. 25%) can increase clarity in many situations. Beyond clarity, context is important. Patients are often at a knowledge and information deficit compared those in the healthcare system they are interacting with. Ensure they have the relevant context to make informed choices and fully understand the data. Personalization is also a strategy to consider for patient audiences. Where possible, combine general information with data specific to their background or situations. This requires close coordination with others involved in the analytics process to ensure the accuracy of any personalization. 

*More likely to use: *personalized visualizations that show an individual’s data as it relates to a broader distribution; discrete representations of proportions (e.g. colored blocks, 1 in X) or likelihoods instead of numeric proportions or odds-ratios; repetitive encodings of data to help with clarity (e.g. color and position; size and color); very simple visualizations and common plot types (i.e. bar, line) 

*Less likely to use: *visualizations that include statistical summary measures (e.g. percentiles, standard deviations); abbreviations or technical terms; color scales that are not color-blind friendly; visualizations that do not conform to expectations or intuition (for example, will someone naturally think up on a graph is good or bad?), error bars (represent uncertainty in other ways if needed) 

 

#### **Hospital Administrators** 

Administrators have many of the same concerns as business executives in general, but in addition to worrying about the financial and operational success of their organizations, they must also keep an eye on patient outcomes and well-being. As with creating data visualizations for other business leaders, make sure the message of the visualization is clear and it connects with actionable steps: what is happening, why do they care, and what can they do about it? To figure out what they can do about it, they may need secondary visualizations that go into supporting detail for the main message. Connect information to the measures, topics, and ideas they care about and have identified as important for the organization. Focus on common visualization types; there is a cost for deviating from what is familiar, so if it’s necessary, be prepared to compensate for that cost.  

*More likely to use: *leading/opinionated titles and annotations; organizational or brand colors, fonts, or styling; visualizations of how measures have evolved over time; aggregate or summary measures (vs. Individual observations); colors to highlight or focus attention 

*Less likely to use: *minor tick marks, grid lines, or other indicators of precision (the data should still be precise; less need to focus on that aspect of it though); visualizations that highlight individual cases (vs. those that focus on trends or patterns); visualizations that cannot be easily copied onto a PowerPoint slide (think about dimensions, font sizes, etc.); visualizations with legends instead of direct labels 

 

#### **General Public** 

If you think the general public is your audience, your visualization and the reason for creating it are probably not well defined. While there is a narrow case where you may be trying to create a data visualization to get traction on social media or bring attention to an issue, the factors that will likely lead to success in that situation are not well aligned with creating a visualization that is consistent with best practices. In such cases, consider whether you need an illustration of some type instead of a visualization of actual data.  Outside of such a situation, try narrowing the target down from “general public” to something more specific: (fill-in the blanks) *This visualization will be successful if \[target group of people\] view it and \[do something specific\] after. *It’s OK to define your audience; you do not need to use a predefined category. 

 

 

The most important thing is to take the time to think about your audience and how they will be using the visualization. Get feedback from people in your target audience where possible to check your assumptions.


---
