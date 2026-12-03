### UPI Growth and Festival Transaction-Volume Analysis
Live dashboard: https://upi-growth-and-festival-transaction-patterns-emwpchnuiygehciaf.streamlit.app
This project examines the growth of India's UPI payments from 2016 to 2026, and whether festival days are associated with changes in daily transaction volume. The results describe past patterns and are not forecasts.

### 1. Research question
Does UPI transaction volume continue to grow, and are festival days associated with changes in daily transaction volume? This project examines long-term growth, weekday patterns and festival-day differences from an estimated normal level.

### 2. Data
The analysis uses three datasets:
UPI_01 (monthly): 120 monthly records from April 2016 to March 2026, containing transaction volume, transaction value and banks live.
UPI_02 (daily): 1,887 dates from May 2021 to June 2026. There are 1,856 days with transaction values and 31 missing days, all in May 2021. The daily file is a third-party GitHub dataset attributed to knoxwave and has not been independently verified against NPCI daily statistics.
UPI_03 (festival): 177 festival calendar dates, including Core, Extended and Partial dates. The analysis identified 83 festival events, of which 81 were usable: 31 Core, 40 Extended and 10 Partial.
A total of 58 complete overlapping months were used for monthly and daily reconciliation. Transaction volume matched closely, while three months had transaction-value differences greater than 0.1%.

### 3. Methodology
Monthly growth was calculated using percentage changes, and CAGR was calculated over three-year periods using:
CAGR = (End Value ÷ Start Value)^(1 ÷ Years) − 1
Daily patterns were examined using a seven-day rolling average and weekday averages. Festival analysis used a window from seven days before to seven days after each festival. Each festival date was compared with the same weekday at 7, 14, 21 and 28 days before and after the event. Festival and listed-holiday dates were excluded from the baseline, and at least four comparison values were required.
The control analysis used 680 ordinary days with no festival or holiday within seven days. Sensitivity tests used narrow (±1–2 weeks), standard (±1–4 weeks) and wide (±1–8 weeks) baseline windows, producing average effects of −3.32%, −3.17% and −3.05%, respectively.

### 4. Findings
UPI transaction volume continued to grow, although the annual growth rate slowed from 132.2% in FY2019–20 to 30.0% in FY2025–26 (step 9). Volume CAGR declined from 88.4% in the earlier three-year period to 42.4% in the later period (step 11).
Average daily volume increased from 247.9 million transactions during June 2022–May 2023 to 698.4 million during July 2025–June 2026 (step 15). Average transaction value declined from about ₹3,557 in December 2016 to about ₹1,304 in March 2026 (step 12).
Weekday transaction counts were broadly similar. Sunday averaged 695.8 million transactions per day, 0.4% below the average of all seven days, while its average transaction value was ₹1,056.8 compared with ₹1,263.7–₹1,378.3 on other days (step 16).
Across 81 usable festival dates, the average festival-day effect was −3.17%, the median was −3.81%, and 66 dates were below their estimated normal level (step 19). None of 10,000 sampled ordinary-day groups had an average as low as the festival-day average (step 22).
Festival patterns differed. Holi averaged −11.3% across five years and was below normal in all five years. Diwali averaged +6.9%, influenced by a +23% result in 2024, and was below normal in only one of five years. Ganesh Chaturthi averaged −3.3% (step 21). These are observed associations and do not prove that festivals caused the changes.

### 5. Charts
<img width="847" height="445" alt="image" src="https://github.com/user-attachments/assets/50f90adb-dc8e-4786-b6bc-66cc81863c28" />
          
               Figure 1. Annual UPI transaction-volume growth by financial year, FY2019–20 to FY2025–26 (step 14a).
<img width="1003" height="445" alt="image" src="https://github.com/user-attachments/assets/b3ceeecc-50b4-4f0a-9b25-1ace8896d637" />
            
            Figure 2. Daily UPI transaction volume and seven-day average, May 2021 to June 2026 (step 15).
<img width="855" height="447" alt="image" src="https://github.com/user-attachments/assets/f26a3b7c-f20b-4532-9eeb-66deb8d69915" />
                  
                  Figure 3. Average transaction value by weekday, July 2025 to June 2026 (step 16).
<img width="927" height="468" alt="image" src="https://github.com/user-attachments/assets/32cf4e79-02c4-4316-83c7-7b11d7c23bb2" />
              
              Figure 4. Transaction-volume pattern around festival dates, 7 days before and after (step 20).


### 6. Limitations
The daily dataset covers approximately five years, and some festivals have only a small number of usable observations. Maha Shivaratri has two years and Ram Navami has three. Public holidays may influence transaction activity independently of festivals. The estimated effect changes slightly with the baseline window, although all three sensitivity estimates remain negative.
The analysis is observational and shows association, not causation. Weekends, salary dates, public holidays, seasonal activity and changes in payment behaviour may also affect transaction volume. May 2021 has 31 missing daily values, excluding Eid al-Fitr and Buddha Purnima from the festival calculations. Early monthly values rounded to zero also make some early growth calculations unreliable.
The daily dataset is from a third-party GitHub source rather than a direct NPCI daily download. Three months had transaction-value differences greater than 0.1%: April 2022 (−1.349%), May 2022 (−0.125%) and March 2023 (−0.389%). These differences require further verification.

### 7. Next steps
Obtain official NPCI daily figures for May 2021 and for the ten sample dates.
Verify state-level festival dates using official government notices.
Collect a longer history of daily UPI transaction data.
Develop a model that controls for weekday and holiday effects together.
Recheck the transaction-value differences against official records.

### 8. Sources
UPI_01 – Monthly UPI data: NPCI Product Statistics, UPI monthly sheets for April 2016 to March 2026. https://www.npci.org.in/product/upi/product-statistics. Downloaded 9 November 2026. All 120 months match NPCI for banks, volume and value.
UPI_02 – Daily UPI data: third-party GitHub dataset attributed to knoxwave. Downloaded 9 November 2026. Official daily verification is pending.
UPI_03 – Festival data: produced with AI assistance from the Python holidays library (version 0.108). All 177 dates reproduce exactly from the library. State-level dates still require verification against official notices.
Analysis and charts were produced in the project notebook using Python, pandas and matplotlib. The dashboard uses Streamlit and Plotly.

### 9. AI-use statement
Claude was used during development of the project notebook and the dashboard, and ChatGPT was used to review and edit parts of the report. AI assistance included explaining and developing Python code, discussing analytical methods such as baseline comparisons and control tests, generating the festival calendar workbook, suggesting revised wording for parts of the interpretation and limitations, and improving the clarity and structure of the report. I ran the notebook, reviewed the results, selected the methods used, corrected errors, and take responsibility for verifying the sources and ensuring that the conclusions are supported by the analysis.

### Repository contents
File	What it is
`app.py`	Streamlit dashboard
`requirements.txt`	Packages needed by the dashboard
`UPI_Project_Notebook.ipynb`	Analysis notebook
`UPI_01_Monthly_Analysis.xlsx`	Monthly data (input to the notebook)
`UPI_02_Daily_Analysis.xlsx`	Daily data (third-party, see Sources)
`UPI_03_Festival_Analysis.xlsx`	Festival data (input to the notebook)
`dashboard_data/`	Results read by the dashboard
`figures/`	Charts used in this README
How to run
Dashboard (on your computer):
```
pip install -r requirements.txt
streamlit run app.py
```
Notebook: install pandas, matplotlib and openpyxl, then open `UPI_Project_Notebook.ipynb` in Jupyter and choose Restart & Run All. Keep the notebook in the same folder as the three Excel files.
Licence and reuse
The daily dataset (UPI_02) comes from a third-party source whose licence is unclear. Check its terms before reusing it.
