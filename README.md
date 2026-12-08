# group1-data-analysis-project

**Team Name:** Group 1  
**Module:** TIFC2-SDPF3 (DA) — Data Analysis  
**Project Type:** Scrum / Agile Sprint Simulation  

---

## Project Summary

This project analyses the **Titanic passenger dataset** to uncover survival patterns based on factors such as passenger class, gender, age, and embarkation point. The goal is to practise the full data analysis lifecycle — from data collection and cleaning, through to exploratory analysis and visualisation — using Python and MS VSC, managed collaboratively via GitHub.

---

## Objectives

- Collect and load the Titanic dataset (CSV format)
- Clean the data by handling missing values and fixing data types
- Perform exploratory data analysis (EDA) to identify key patterns
- Engineer useful features (e.g. age groups, family size)
- Visualise findings using charts and graphs
- Document and version-control all work through GitHub

---

## Repository Structure

```
group1-data-analysis-project-repos/
│
├── Data/                   # Raw and cleaned CSV datasets
├── Analysis/               # Python scripts for cleaning and EDA
├── Visualisations/         # Output charts and graphs
├── Doc/                    # Project Outline and questions
└── README.md               # Project overview (this file)
```

---

## Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python (Pandas, NumPy) | Data cleaning and analysis |
| Matplotlib / Seaborn | Data visualisation |
| MS Visual Studio Code  | Integrated Development environment |
| GitHub | Version control and collaboration |
| GitHub Projects | using Kanban board template for task tracking |

---

### Dataset

- **Source:** [Titanic Dataset — Kaggle](https://www.kaggle.com/c/titanic/data)
- **Format:** CSV
- **Key columns:** `Survived`, `Pclass`, `Sex`, `Age`, `SibSp`, `Parch`, `Fare`, `Embarked`

---

## Project Brief/Questions

In 1912, the ship RMS Titanic struck an iceberg on its maiden voyage and sank, resulting in the deaths of most of its passengers and crew.


### Questions
1. What is the average age of the people who survived?

2. Which gender had a higher survival rate, male or female? Show this as a bar chart

3. Survival Count by Gender and Passenger Class (Data Reshaping Task)
Using the Titanic dataset:
   - Create a reshaped DataFrame that shows the number of passengers for each combination of:
      - Gender (sex)
      - Passenger class (pclass)
      - Survival status (survived)
   By using the .pivot_table method 
   Tip! Your pivot table parameters could be 
      `index=['sex', 'pclass'],`
      `columns='survived',`
      `values='name',`
      `aggfunc='count',`
      `fill_value=0`

   - Display the final reshaped DataFrame.
   - Can you use the groupby method on the original dataframe to do the same thing?

4. Using matplotlib and pandas create the following visualisations:

   - Survival Rate by Passenger Class – A bar chart comparing survival rates across 1st, 2nd, and 3rd class.

   - Average Fare Paid by Survivors vs. Non-Survivors – A bar chart comparing fares paid by survivors and non-survivors.

   - Plot a bar chart showing males vs females in 1st class only survival counts.

## Scrum Board Tasks

| Task | Status |
|------|--------|
| Data Collection | Done |
| Data Cleaning | In Progress |
| Feature Engineering | Product Backlog |
| Exploratory Analysis | Product Backlog |
| Visualisation | Product Backlog |
| Presentation | Product Backlog |

---

## Team

| Member | Role |
|--------|------|
| ahehir101 | Scrum Master / Product Owner /Repository Owner |
| ademfm | Team Member / Data Cleaning |
| ademfm | Team Member / Exploratory Analysis |
| ademfm | Team Member / Visualisation |

---

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/ahehir101/group1-data-analysis-project-repos.git
   ```
2. Navigate to the `Analysis/` folder and create and run the Python files:

3. Create and run python programs in order to reproduce the analysis.

4. Store python anaysis output, reports and visualisations in `data/`

---

*Group 1 — TIFC2-SDPF3 (DA) | Data Analysis Project*
