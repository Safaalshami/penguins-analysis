
# Penguins Dataset Analysis

## Project Overview

This project analyzes a real penguins dataset using Pandas and NumPy. Git and GitHub are used to track the development process.

## Dataset

- Dataset: Palmer Penguins
- Original rows: 344
- Original columns: 7
- Rows after cleaning: 342
- Source: https://github.com/mwaskom/seaborn-data/blob/master/penguins.csv

## Tools Used

- Python
- Pandas
- NumPy
- Git
- GitHub
- Visual Studio Code

## Data Analysis

### Pandas

- Loading and inspecting the dataset.
- Handling missing values.
- Selecting data using loc and iloc.
- Filtering data using two conditions.
- Creating a calculated column.
- Sorting data by body mass.
- Grouping data by species and calculating mean and count.
- Creating a grouped summary table with mean and maximum values.
- Exporting the summary table to a CSV file.

### NumPy

- Calculating mean, standard deviation, maximum, and argmax.
- Classifying penguins using np.where().
- Normalizing body mass using broadcasting.
- Comparing Pandas and NumPy standard deviations.
- Calculating Z-scores and storing them in a DataFrame column.

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/Safaalshami/penguins-analysis.git
   ```

2. Open the project folder:

   ```bash
   cd penguins-analysis
   ```

3. Install the required libraries:

   ```bash
   python -m pip install pandas numpy
   ```

4. Run the analysis:

   ```bash
   python analysis.py
   ```

The grouped summary will be saved in `results/summary.csv`.

## Findings

The average body mass of the penguins was approximately 4201.75 grams. Gentoo penguins had the highest average body mass of 5076.02 grams compared with the other two species. The heaviest penguin weighed 6300 grams, and 137 penguins weighed more than 4000 grams and had flippers longer than 200 mm.

## Results

The grouped summary table shows the mean and maximum body mass for each penguin species and is saved in `results/summary.csv`.

The `body_mass_zscore` column shows how far each penguin's body mass is from the overall mean in standard deviation units.

## Limitations

The dataset includes only three penguin species from three islands, so the findings may not represent all penguin populations.

## Conclusion

This project demonstrates how Pandas and NumPy can be used to clean, analyze, and understand real-world data, while Git and GitHub help track and manage project development.

The project uses Git to track changes and safely manage development.

Edited on GitHub.
