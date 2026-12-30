# Statistics and Graph Analysis

The visualizations below were produced from zone-level indicators in the [`Tigray_Zone_Indicators_Sourced.xlsx`](Tigray_Zone_Indicators_Sourced.xlsx) spreadsheet which included indicators from seven zones namely (Western, Northwestern, Central, Eastern, Southeastern, Southern and Mekelle). The information used to yield the visualizations comes from published sources: the IPC acute food insecurity analysis (May-June 2021) and a BMJ Global Health study of hospital and health centre functionality (June 2021). The spreadsheets contain live Excel formulas, which allows each result to be traced back to its data source.

**Methods used:** Descriptive statistics (Analysis ToolPak), and population-weighted averages (`SUMPRODUCT`) combining IPC's cluster results into zone values. Correlations were not calculated: with five to seven zones and indicators from different years, they would not be reliable. A composite index was also not calculated.

**About the context notes:** Each chart also includes the **Context from documented reporting** section taken from reports in the project's [Reference Library](../references/Reference-Library.md). The given references in these reports are the documented support evidence, as described in this section, in order to illustrate to the reader how conditions came to be and the extent to which these conditions impacted the civilian population not involved in the armed conflict.

---

## Food Insecurity by Zone

![Food Insecurity by Zone](charts/Food_Insecurity_IPC_by_Zone.png)

_This chart shows the share of people in IPC Phase 3+ (Crisis or worse conditions) and Phase 4+ (Emergency or worse) in each zone, May-June 2021. The data in this chart cover 5 zones, Western Tigray and Mekelle (capital) were not analyzed._

- **Key takeaway:** 
  - _The **Northwestern** zone displayed the highest share in Phase 3+ **(83.4%)**, and over half its people **(53.0%)** were in Phase 4+_
  - _Central followed with **75.0%** in Phase 3+ and **45.0%** in Phase 4+_
  - _Southern had the lowest share of all, though nearly half the civilians in that zone were still in Crisis or worse (45.0%)_
  - _The range across the 5 zones analyzed was 45.0% to 83.4% a **38-point disparity**. The median was **67.1%**_
  - _Within the **entirety of Tigray 70.4%** of the 5.77 million people analyzed **(4,061,486)** were reported to be in Phase 3+._
  - Nearly **10%** of the people in the Northwestern zone (9.6%) and central (10.0%) were categorized to be in **Phase 5 (Catastrophe).** Tigray-wide that accounts for **352,896** people.

- **Data calculation:** 
  - _IPC reports results by cluster: Central, Eastern and Northwestern each have two clusters._
  - _Entered each cluster's population analyzed and its Phase 3, 4 and 5 counts from IPC's table (page 2)._
  - _Phase 3+ was calculated as Phase 3 + 4 + 5, and Phase 4+ as Phase 4 + 5._
  - _Combined clusters into zones using population-weighted averages ('SUMPRODUCT'), for larger clusters to count more._
  - _Checks: cluster populations add up to IPC's Tigray total figures **(5,765,914)**, and each cluster's calculated shares match IPC's published percentages._

- **Context from reported data:** The [GEOGLAM Crop Monitor](https://www.cropmonitor.org/conflict-reports) mentions that people had problems accessing land for sowing and harvesting, stealing of seeds and farm equipment, and killing of livestock. In 2021, [UNICEF](https://www.unicef.org/press-releases/least-33000-children-parts-tigray-ethiopia-imminent-risk-death-conflict-increases) raised concerns that at least **33,000 children were suffering from hunger and facing the possibility of death.** The [Al Jazeera](https://www.aljazeera.com/features/2026/1/23/hunger-death-devastation-no-respite-in-tigray-a-year-after-us-aid-cuts) report from 2026 stated that [WFP](https://www.wfp.org/) estimated at least **80%** of the Tigray population requires emergency assistance. [Humanitarian Outcomes (2021)](https://humanitarianoutcomes.org/sites/default/files/score/score_tigray_report_2021_v2.pdf) estimated that at the most only **39%** of those in need were able to access any aid. Respondents most often pointed to government restrictions (again), and insecurity, as obstacles. [GEOGLAM Crop Monitor](https://www.cropmonitor.org/conflict-reports) reports that market infrastructure was either damaged or destroyed in **85 out of the 200** Tigray markets; **83% of households** faced challenges getting to the market in January 2022, with aid only being received by air starting in December 2021.

---

## Health Facility Status by Zone

![Health Facility Status by Zone](charts/Health_Facility_Status_by_Zone.png)

_Visualizes the status of hospitals and health centres found in each zone in June 2021 **(fully functional, partially functional, not functional, no communication)**._
_It encompasses **266** hospitals and health centres Health posts are excluded in this data._

- **Key takeaway:**
  - _Only **36 of 266 (13.5%)** hospitals and health centres were fully functional. Counting partly functional centres too, it was **96 of 266 (36.1%)**._
  -  n- _Mekelle was the only exception being that it is the capital city with **12 of 16 (75%)** fully functional. As well as being the city with the main referral hospital **(Ayder Comprehensive Specialized Hospital).**_
  - _Outside Mekelle, no zone had more than **16.2%** fully functional (Southern). Southeastern and Western had only **4%**_
  - _Not functional was the largest group in **Northwestern (24 of 46)** and **Central (31 of 71),** the same zones with severe food insecurity._
  - _**Western: 22 of 25** facilities **(88%)** had **no communication**, so their status was unknown. Which shows how little information came out of Western Tigray, not that facilities confirmed operational or crippled._
  - _Across all seven zones, the median zone had **40%** of facilities fully or partially functional._

- **Data calculation:**
  - _The counts are directly derived from Table 3 of Gebregziabher et al., BMJ Global Health (2022)._
  - _The percentages are each status count divided by the zone's total facilities _
  - _Checks: the zone counts add up to 266, and fully operational facilities to 36 (13.5%), matching the paper's figures._

- **Context from reporting:** a [study published in Frontiers in Public Health (2024)](https://doi.org/10.3389/fpubh.2024.1271028) found that of all health posts, health centers, and hospitals in the areas it reached, **81% were fully or partially destroyed or looted** (not Western Tigray), which had implications for chronic condition treatments and caused spikes in **infectious diseases, as well as cases of severe acute malnutrition and maternal and child deaths.** [Humanitarian Outcomes (2021)](https://humanitarianoutcomes.org/sites/default/files/score/score_tigray_report_2021_v2.pdf) found many of the country's health facilities were destroyed or vandalized. [Doctors Without Borders (MSF)](https://www.doctorswithoutborders.org/latest/tigray-crisis-we-are-suffering-lack-medical-care) reported the displaced not having access to health care for extended periods. Following the resumption of violence, the [WHO issued a warning](https://www.aljazeera.com/news/2026/11/2/violence-in-northern-ethiopia-pushing-health-system-towards-collapse-who) that the system was teetering on the edge due to a shortage of health workers, supplies, and medicines.

---

## Statistical Notes
- **Sources:** IPC Acute Food Insecurity Analysis (May–Sept 2021) and Gebregziabher et al., BMJ Global Health (2022). Both are linked in the workbook's *Sources* sheet.
- **Correction (December 2026):** the earlier zone indicators (food need, medical need, access, health facilities, markets) couldn't be traced to a published source and used zone names that did not match the official boundaries used in this project (it included a 'Southwest' zone and omitted Mekelle). They were removed, along with the severity index and correlations built on them.
- **Reporting is context, not data:** the articles cited above come from the Reference Library and are used as documented evidence of causes and effects. The workbook's figures come from the HDX datasets and other humanitarian sources behind the QGIS maps, described in the IPC analysis and BMJ Global Health study listed above.
- **Small sample:** with only six zones, these results describe patterns in this data. They are not tests of statistical significance, and correlation does not show cause. See the project's [assessment analysis](../reports/Tigray_Humanitarian_Assessment_and_Sources/Tigray_Assessment_Analysis.md) for wider data limitations.
