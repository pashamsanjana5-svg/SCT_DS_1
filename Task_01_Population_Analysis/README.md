# Task 01: Population Distribution Analysis

> **Synthetic practice data.** The dataset is randomly generated. Findings are NOT real-world statistics.

## Objective
Visualize the distribution of continuous and categorical variables.

## Dataset
`dataset/population.csv`, 600 records: Person_ID, Age, Gender, City, Age_Group.

## Technologies
Python 3, VS Code

## Libraries
pandas, numpy, matplotlib, seaborn

## Installation
From this task folder:

```bash
pip install -r requirements.txt
```

## How to run
```bash
python main.py
```
The dataset is created automatically if `dataset/` has no CSV file. Results go to `outputs/`.
To regenerate the data, delete the CSV and run again.

## Methodology
1. Generate ages from a bell-shaped (normal) distribution, limited to 1-90.
2. Group ages into five bands.
3. Calculate average, median and counts.
4. Plot the distributions.

## Expected visualizations
- `age_histogram.png`
- `gender_distribution.png`
- `age_group_distribution.png`

The text summary is in `summary.txt`.

## Key findings
- Average age is 33.7 and median age is 34.
- 31-45 is the largest group (213 people); 61+ is the smallest (36).
- There are 305 males, 278 females and 17 others.

## Conclusion
A histogram suits a continuous variable such as age, while bar charts suit categories such as gender.
