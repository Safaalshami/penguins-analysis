
# Penguins Dataset Analysis

## 1. Project Overview

This project is a version-controlled Python data-processing application that cleans and analyzes the Palmer Penguins dataset using Pandas and NumPy.

The project transforms raw data into a clean CSV dataset and produces meaningful numerical analysis. Git and GitHub are used to manage and document the development process.

## 2. Dataset Information

- Dataset: Palmer Penguins
- Original rows: 344
- Original columns: 7
- Cleaned rows: 342
- Cleaned columns: 7
- Dataset source: https://github.com/mwaskom/seaborn-data/blob/master/penguins.csv
- Original dataset: https://allisonhorst.github.io/palmerpenguins/
- Original dataset license: Creative Commons Zero (CC0).
- Purpose: Educational data processing and numerical analysis.

The dataset contains numerical measurements and categorical information about three penguin species: Adelie, Chinstrap, and Gentoo.

### Dataset Columns

| Column | Description |
|---|---|
| species | Penguin species |
| island | Island name |
| bill_length_mm | Bill length in millimeters |
| bill_depth_mm | Bill depth in millimeters |
| flipper_length_mm | Flipper length in millimeters |
| body_mass_g | Body mass in grams |
| sex | Penguin sex |

## 3. Tools and Reproducibility

- Python: Implements the data-processing workflow.
- Pandas: Provides tabular data structures for inspecting, cleaning, filtering, and aggregating data.
- NumPy: Provides efficient array-based numerical calculations and vectorized operations.
- Git: Tracks changes and allows previous versions to be recovered.
- GitHub: Stores the repository and its development history.
- Virtual Environment (venv): Isolates project dependencies from other Python projects.
- requirements.txt: Records dependency versions for reproducible installation.
- Visual Studio Code: Used for development.

Together, these tools support reproducibility by allowing the same dataset, code, and dependency versions to be used when repeating the analysis.

## 4. Data Inspection and Cleaning

The dataset was inspected for:

- Dataset shape.
- Column data types.
- Missing values.
- Duplicate rows.
- Inconsistent categorical values.
- Non-positive numerical measurements.

### Cleaning Operations

1. Rows with missing numerical measurements were removed to avoid introducing estimated measurements into the analysis.
2. Missing sex values in the remaining rows were replaced with "Unknown" instead of guessing their values.
3. The DataFrame index was reset after removing rows.
4. Duplicate rows and invalid measurements were checked. No such records were found, so no additional removal was necessary.

### Before and After Cleaning

| Measurement | Before | After |
|---|---:|---:|
| Rows | 344 | 342 |
| Columns | 7 | 7 |
| Missing bill length | 2 | 0 |
| Missing bill depth | 2 | 0 |
| Missing flipper length | 2 | 0 |
| Missing body mass | 2 | 0 |
| Missing sex | 11 | 0 |
| Duplicate rows | 0 | 0 |

Two rows were removed because of missing numerical measurements. Nine remaining missing sex values were replaced with "Unknown".

The cleaned dataset is exported to `data/penguins_cleaned.csv`.

## 5. Data Analysis

### Pandas Operations

- Loading and inspecting the dataset.
- Handling missing values.
- Selecting rows and columns using loc and iloc.
- Filtering penguins using two conditions.
- Converting body mass from grams to kilograms.
- Sorting penguins by body mass.
- Grouping penguins by species.
- Calculating mean, count, and maximum values.
- Exporting the grouped summary to CSV.

### NumPy Operations

- Converting a DataFrame column into a NumPy array.
- Calculating mean body mass.
- Calculating standard deviation.
- Finding maximum body mass and its index.
- Classifying penguins using np.where().
- Normalizing body mass using broadcasting.
- Calculating Z-scores.
- Comparing NumPy and Pandas standard deviations.

NumPy uses ddof=0 by default, while Pandas uses ddof=1 by default. This explains the difference between their standard deviation results.

## 6. Research Questions and Findings

### Question 1

How many penguins weigh more than 4000 grams and have flippers longer than 200 millimeters?

Answer: 137 penguins satisfy both conditions.

### Question 2

Which penguin species has the highest average body mass?

Answer: Gentoo penguins have the highest average body mass.

| Species | Count | Mean Body Mass (g) | Maximum Body Mass (g) |
|---|---:|---:|---:|
| Adelie | 151 | 3700.66 | 4775 |
| Chinstrap | 68 | 3733.09 | 4800 |
| Gentoo | 123 | 5076.02 | 6300 |

### Overall Numerical Results

- Average body mass: 4201.75 g
- NumPy standard deviation: 800.78 g
- Pandas standard deviation: 801.95 g
- Maximum body mass: 6300 g
- Index of maximum body mass: 236

The results show that Gentoo penguins have a higher average body mass than the other two species in this dataset.

The Z-score represents how far each penguin's body mass is from the overall mean in standard deviation units.

## 7. Project Structure

    penguins-analysis/
    |-- data/
    |   |-- penguins.csv
    |   |-- penguins_cleaned.csv
    |-- results/
    |   |-- summary.csv
    |-- analysis.py
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

## 8. How to Run

Requirements: Python 3.13 and Git.

### Step 1: Clone the repository

    git clone https://github.com/Safaalshami/penguins-analysis.git

### Step 2: Open the project directory

    cd penguins-analysis

### Step 3: Create a virtual environment

    python -m venv .venv

### Step 4: Activate the virtual environment (Windows PowerShell)

    .\.venv\Scripts\Activate.ps1

If PowerShell blocks activation, run:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

Then activate the environment again.

### Step 5: Install dependencies

    python -m pip install -r requirements.txt

### Step 6: Run the analysis

    python analysis.py

### Generated Outputs

- `data/penguins_cleaned.csv`: Cleaned dataset.
- `results/summary.csv`: Grouped numerical analysis.
- Terminal output: Inspection, cleaning statistics, numerical calculations, and interpretation.

## 9. Git and GitHub Workflow

The project uses Git for version control and GitHub for repository hosting.

Branches used:

- main
- numpy-analysis
- add-summary
- improve-readme

Examples of meaningful commits:

- Initialize project and add penguins dataset.
- Load dataset and inspect it.
- Clean missing values.
- Add Pandas data analysis.
- Add NumPy statistics and normalization.
- Add grouped summary table.
- Add body mass Z-score column.
- Improve README instructions and limitations.

The project demonstrates branch creation, merging, pull requests, conflict resolution, and reverting changes.

Git history can be inspected using:

    git status
    git branch -a
    git log --oneline --all --graph

Repository:

https://github.com/Safaalshami/penguins-analysis

## 10. Limitations

- The dataset contains only three penguin species from three islands.
- The findings may not represent all penguin populations.
- Missing numerical measurements were removed, which may introduce a small selection bias.
- Unknown sex values were retained without estimation.
- The analysis is descriptive and does not establish causal relationships.

Machine learning and Matplotlib are outside the scope of this project phase.

## 11. AI Assistance Disclosure

OpenAI ChatGPT was used to assist with code development, explanations, debugging, documentation, and reviewing project requirements.

The project code was executed locally, and the generated results were reviewed.

## 12. References

1. Horst, A. M., Hill, A. P., and Gorman, K. B. (2020).
   Palmer Penguins.
   https://allisonhorst.github.io/palmerpenguins/

2. Seaborn Data Repository.
   https://github.com/mwaskom/seaborn-data

3. Pandas Documentation.
   https://pandas.pydata.org/docs/

4. NumPy Documentation.
   https://numpy.org/doc/

5. Git Documentation.
   https://git-scm.com/doc

6. Python Virtual Environments.
   https://docs.python.org/3/library/venv.html

## 13. Conclusion

This project demonstrates a reproducible workflow for transforming raw real-world data into a clean dataset and meaningful numerical analysis.

Pandas and NumPy support efficient data processing, while Git, GitHub, and an isolated Python environment support version control and reproducibility.
