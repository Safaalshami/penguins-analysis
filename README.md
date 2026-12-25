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

### NumPy

- Calculating mean, standard deviation, maximum, and argmax.
- Classifying penguins using np.where().
- Normalizing body mass using broadcasting.
- Comparing Pandas and NumPy standard deviations.

## How to Run

Install the required libraries:

```bash
python -m pip install pandas numpy
```

Run the Python script from the project folder:

```bash
python analysis.py
```

## Findings

The average body mass of the penguins was approximately 4201.75 grams. Gentoo penguins had the highest average body mass of 5076.02 grams compared with the other two species. The heaviest penguin weighed 6300 grams, and 137 penguins weighed more than 4000 grams and had flippers longer than 200 mm. One limitation is that the dataset includes only three penguin species from three islands, so the results may not represent all penguins.

## Conclusion

This project demonstrates how Pandas and NumPy can be used to clean, analyze, and understand real-world data, while Git and GitHub help track and manage project development.
## Results

The grouped summary table shows the mean and maximum body mass for each penguin species and is saved in results/summary.csv.
The body_mass_zscore column shows how far each penguin's body mass is from the overall mean in standard deviation units.
Edited on GitHub.
The project uses Git to track changes and safely manage development.