# AI Project 02 (2026–2027) — Group 03
**Real Estate Market Analysis & Price Prediction**

🔗 **Repository:** <https://github.com/joaopvs99/IA26_P02_G03>

##  Team

| Name | Student Number |
| :--- | :--- |
| João Soares | 26593 |
| Edgar Casal | 31026 |
| João Machado | 31510 |
| Rafael Soares | 24869 |

##  Business Understanding & Preliminary Delivery

### Context
The real estate market is highly heterogeneous, and manual property valuations are slow, subjective, and prone to human error. Using a Kaggle real estate dataset (>100,000 properties) with Python (`scikit-learn`, `pandas`) on Google Colab, this project aims to provide data-driven tools to support buyers, investors, and agencies in making faster, more transparent decisions.

### 1. Exploratory Data Analysis (EDA)
* Analyze the selected real estate datasets to understand feature distributions, correlations, missing values, and outliers (e.g., area, location, property type, energy efficiency, and price).

### 2. Business Goal — Classification / Prediction
* **Objective:** Predict realistic property sale prices (and/or price tiers) based on physical attributes and location.
* **Success Criteria:** Achieve listing price estimates within a $\le 10\%$ deviation from market value (evaluated via **MAE**, **RMSE**, and $R^2$), reducing selling time and avoiding over- or undervaluation.

### 3. Business Goal — Clustering
* **Objective:** Segment the real estate market into distinct property profiles and regional clusters based on shared characteristics and price ranges.
* **Success Criteria:** Enable agencies and investors to identify target market segments, comparable properties, and investment opportunities.

### 4. Business Goal — Association Rules
* **Objective:** Discover frequent co-occurring property features and amenities (e.g., location, energy rating, typology) associated with specific price brackets or market segments.
* **Success Criteria:** Provide actionable, interpretable insights into which combinations of features most strongly drive property value.