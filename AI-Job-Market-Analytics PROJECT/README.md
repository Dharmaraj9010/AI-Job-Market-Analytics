# AI Job Market Analytics

## Project Overview

AI Job Market Analytics is a data analytics project that analyzes AI and Data Analyst job postings using Python, Pandas, MySQL, and Matplotlib. The project cleans the dataset, performs exploratory data analysis, visualizes hiring trends, and stores the cleaned data in a MySQL database for SQL analysis.

---

## Technologies Used

- Python
- Pandas
- Matplotlib
- MySQL
- SQL
- VS Code

---

## Dataset

The dataset contains **2,252 AI and Data Analyst job postings** with information such as:

- Job Title
- Company Name
- Location
- Salary Estimate
- Company Rating
- Industry
- Sector
- Revenue
- Company Size
- Easy Apply Status

---

## Project Structure

```
AI-Job-Market-Analytics PROJECT
│
├── data
├── image
├── notebooks
├── powerbi
├── python
├── reports
├── sql
└── README.md
```

---

## Python Analysis

The project performs:

- Data Loading
- Data Cleaning
- Missing Value Analysis
- Salary Analysis
- Highest Paying Companies
- Highest Paying Locations
- Data Visualization
- Export Cleaned Dataset

---

## SQL Analysis

The SQL queries include:

- Total Jobs
- Top Hiring Companies
- Top Hiring Locations
- Top Industries
- Top Sectors
- Highest Rated Companies
- Easy Apply Analysis
- Company Size Analysis
- Revenue Analysis

---

## Key Findings

- Total Job Postings: **2252**
- More than **1500 unique companies**
- **New York, NY** has the highest number of job postings.
- Information Technology is the largest hiring sector.
- Staffigo Technical Services, LLC has the highest number of job postings in the dataset.

---

## How to Run

### Python

Run the Python scripts:

```bash
python python/load_data.py
python python/clean_data.py
python python/project_analysis.py
```

### SQL

Open MySQL Workbench and execute the queries available in:

```
sql/analysis.sql
```

---

## Future Improvements

- Build an interactive Power BI dashboard.
- Add machine learning models to predict salaries.
- Connect the project to a live job API.
- Deploy the project as a web application.

---

## Author

**Dharma Raj**