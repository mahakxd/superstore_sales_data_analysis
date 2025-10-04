Superstore Sales Data Analysis and Profitability Forecasting
This repository documents an end-to-end data analysis project focusing on a large-scale sales dataset. The project demonstrates a full analytical workflow, starting with Data Cleaning and Exploratory Data Analysis (EDA), progressing to Predictive Modeling for profit forecasting, and concluding with a Business Intelligence (BI) dashboard for stakeholder reporting.

The core objective was to identify key sales performance drivers and deliver Actionable Recommendations for product and inventory strategy.

Technical Stack

Category	Tools and Libraries	Use Case
Data Manipulation & Core Analysis	Python, Pandas, NumPy	Data ingestion, cleaning, feature engineering, and KPI calculation.
Statistical Modeling	Scikit-learn (Linear Regression)	Building the Profit Forecasting model.
Data Visualization (Code-Based)	Matplotlib, Seaborn, Plotly	Generating custom charts for in-depth EDA and correlation analysis.
Business Intelligence	Power BI	Creating interactive dashboards for executive reporting and Drill−Down Analysis.

Export to Sheets
Analysis and Workflow Breakdown
1. Dataset Context and Initialization
Source: Utilized the ∼10,000-record Global Superstore Sales Dataset, including financial metrics (Sales, Profit), categorical data (Region, Category), and time stamps.

Key Performance Indicators (KPIs): Calculated core financial metrics, establishing a baseline of Total Sales ($2.3 Million), Total Profit ($286 Thousand), and an Average Profit Margin (12.4%).

2. Data Cleaning and Handling (Python)
Data Quality: Executed comprehensive Data Cleaning and Preprocessing using Python (Pandas), which involved removing Duplicate Records and handling missing values in critical columns.

Feature Engineering: Derived three new features: 'Profit Margin' (Profit/Sales), 'Year', and 'Month'. These features were essential for enabling Time−Series Analysis and detailed profitability segmentation.

3. Exploratory Data Analysis (EDA) via Python
Regional Performance: Generated a Plotly Bar Chart to visualize Sales by Region, confirming the West Region as the primary revenue generator.

Profitability Analysis: Developed a Seaborn Scatter Plot (Profit vs Discount by Category) to assess the impact of Discount Rate on Profitability, identifying specific product categories with unsustainable discounting practices.

Temporal Analysis: Created Time−Series Plots of Sales to analyze Seasonality and long-term growth trends.

4. Predictive Modeling and Python Output
Model Development: Constructed a Linear Regression model using Python (Scikit-learn) to predict Product Profit based on Sales, Quantity, and Discount features.

Model Performance: The model achieved an accuracy of R 
2
 =0.52, validating its utility for Sales Forecasting.

Insights: Identified the Top 5 and Bottom 5 products by Predicted Profit, translating model output into specific Actionable Recommendations for Inventory Management and Product Portfolio Optimization.

5. Business Intelligence and Power BI Reporting
Dashboard Creation: Developed an interactive Power BI Dashboard to visualize the Python findings and provide a user-friendly Business Intelligence (BI) reporting interface.

Reporting: The dashboard enabled dynamic filtering and Drill-Down \ Analysis across geographical and product segments, facilitating Data−Driven Decision Making for stakeholders.

Project Execution

Bash

pip install pandas numpy matplotlib seaborn plotly scikit-learn
Run the analysis script:

Bash

python main.py

This script handles all data cleaning, EDA chart generation, and the predictive modeling pipeline.
