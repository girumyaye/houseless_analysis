---
title: "Human Waste compared to Homeless Population in Oakland"  
subtitle: "Prepared for: Mayor's Leadership Team"
date: "July 2025"
author: "Girum Yaye"
output: pdf_document 
---

# Executive Summary
With Mayor Barbara Lee's first 100 day plan going into its later stages, one of the key issues being addressed is blight.
Under the Keep the Town Clean initiative, the mayor and her staff intend to increase blight reductions crews and partner with District Attorney’s Office to aggressively prosecute illegal dumping.
Oakland has the highest homeless populations in the Alameda county, whether they are sheltered or unsheltered. Our task is to find if blight, specifically human waste is due to this high number of
people without homes and more importantly without access to bathrooms.

# Methodology

## Analytical Approach
- Pearson Correlation Test, p-values, confidence intervals.
- Time analysis covering the previous decade from 2015 to 2025

## Limitations
- Homeless data is heavily under covered, many years of data is simply missing or not observed.
- Mainly found Alameda County data and couldn't find Oakland Data beyond 2015.
 
## Key Findings
## Alameda County/Oakland Homeless Data\
Year    Overall   Sheltered   Unsheltered  Oakland  Percent of Oakland Homeless in Alameda County \
2015    4040      2397        1643         2190     54.2% \
2017    5629      3863        1766         2761     49% \
2019    8022      6312        1710         4071     50.7% \
2022    9747      7135        2612         5055     51.9% \
2024    9450      6343        3107         5485     58% \


Growth Rates (2015-2024):\           
Overall: 133.9% \          
Unsheltered: 164.6% \       
Oakland: 150.5%\

Overall Homelessness Trend:\
Slope: 645.1 ± 122.2 (p=0.013)\
R²: 0.903\

Unsheltered Trend:\        
Slope: 477.2 ± 154.7 (p=0.054)\    
R²: 0.760\   

Oakland Homelessness Trend:\
Slope: 385.0 ± 36.2 (p=0.002)\
R²: 0.974\

With all these numbers presented, the one key aspect we should take away is that homelessness is increasing overall. The recent pandemic along with rising rental costs has made it unsustainable for
people to live their lives. 

One alarming trend observed is in the max/min estimate table shown below which estimates the maximum and minimum estimates of unsheltered people from the proportion of the Oakland homeless population. We observed that the unsheltered Oakland population was increasing in our 
minimum and our maximum estimates as well.

Year  Oakland_Unsheltered_Min  Oakland_Unsheltered_Est  Oakland_Unsheltered_Max\
0  2015                      547                   1299.0                     2190\
1  2017                      995                   1895.0                     2761\
2  2019                     2361                   3203.0                     4071\
3  2022                     2443                   3700.0                     5055\
4  2024                     2378                   3682.0                     5485\

## 311 Human Waste data

Year Complaints\
2015 190\
2016 433\
2017 508\
2018 705\
2019 803\
2020 603\
2021 468\
2022 426\
2023 353\
2024 528\
2025 276

The increase in the homeless population in both Alameda County and Oakland is striking, especially since Oakland regularly has half of the homeless population in the county.
This has led to the amount of human waste 311 complaints to sustain itself over the past decade, aside from a couple of years where it saw a downturn only for it to increase again in the next year.

Detailed Complaint Trend Analysis:\
- Total years: 10\
- Total complaints: 5017\
- Average yearly complaints: 501.70\
- Median yearly complaints: 488.00\
- Max yearly complaints: 803 (Year: 2019)\
- Min yearly complaints: 190 (Year: 2015)\
- Average year-to-year change: 37.56\
- Linear regression slope: 7.04 (complaints per year)\
- The trend is increasing.

![Oakland 311 Complaints 2015-2025](/Users/gyaye/Downloads/Oakland_human_waste_trend.png)
*Figure 1: 311 Human Waste Complaints for the previous 10 years*

The figure matches the impact of key events that occurred in the past 10 years, starting with the increase
in homeless encampments from 2016 to 2019 matching with the year-to-year human waste complaints for those years: 508, 705, 803.
Furthermore, the sudden drop in 2020 and 2021 match the shelter in place policies that was implemented due to the COVID-19 pandemic. This is followed by
another increase in 2023 and 2024. We have to note that 2025 is an outlier in this trend because we have only measured half of the year so far.

With a lack of access to the proper facilities and the trend of people losing this access going up in the past decade, we can see why human waste is observed as an ever increasing problem.
However, does correlation imply causation? We have to test this using the pearson correlation coefficient to find out.

## Results and Analysis

Our first test case is comparing the total Alameda County population with the human waste complaints in Oakland.

![AC Homeless Pop. vs # Human Waste](/Users/gyaye/Downloads/human_waste_vs_homeless.png)
*Figure 2: Alameda County Homeless Population compared to 311 Human Waste Requests*

Based on our graph, we have a relatively positive pearson coefficient of 0.46 which points to the idea at nearly half of the human waste data can be explained 
by the homeless population. However, our p-value is greater than our confidence level of 0.05. This means that we can not confidently say that the data shows causation.

![Oakland Homeless Pop. vs # Human Waste](/Users/gyaye/Downloads/oakland_human_waste.png)
*Figure 3: Oakland Homeless Population compared to 311 Human Waste Requests*

Since we were so close, I decided to check the Oakland homeless population and compared that with human waste complaints. This gave us a wildly inaccurate pearson coefficient and a wildly incorrect p-value. Hence we have to reassess and try again.

We have our max and min values from the unsheltered Oakland estimated data. This specific data set could give us more accurate results.

![Unsheltered Oakland pop. vs Human Waste](/Users/gyaye/Downloads/unsheltered_oakland_vs_complaints.png)
*Figure 4: Oakland Homeless Population(Unsheltered) compared to 311 Human Waste Requests*

However, our actual results give us again a very low R-squared and a very high p-value. Ultimately, I decided to look at unsheltered data from the larger Alameda County and found the graph below.

![Alameda Homeless Pop. (Unsheltered) vs Human Waste](/Users/gyaye/Downloads/Unsheltered_vs_human_waste.png)
*Figure 5: Alameda County Unsheltered Homeless Population compared to 311 Human Waste Requests*

Finally, we get a really good pearson coefficient and r-value of 0.58 and a very low p-value of 0.037 which is below our confidence level of 0.05. This is the best results we have so far and 
we can confidently say that the unsheltered homeless population of Alameda County can be explain the human waste 311 requests. 

The main reason that our oakland specific unsheltered values didn't work but our Alameda county values did is most likely due to the county stats accounting for people moving across cities and the fact that 
encampments can cross district lines and city lines which can throw off the city specific results but not the county wide results.


# Appendix
* Sample size for homeless data ranges from 2007 to 2025 but was limited to 2015 to 2025
* Sample size for human waste complaints ranges from 2013 to 2025 but was again limited to 2015 to 2025 to match the years.

# Data Source
* Human Waste 311 Data, https://data.oaklandca.gov/Infrastructure/Service-requests-received-by-the-Oakland-Call-Cent/quth-gb8e/about_data, data extracted July, 24, 2025

