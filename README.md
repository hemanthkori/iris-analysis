# Iris Dataset Analysis 🌸

This project explores the famous Iris flower dataset using Python's Pandas and Matplotlib libraries. The dataset contains measurements of three species of Iris (setosa, versicolor, virginica) including sepal length/width and petal length/width.

## Tools & Libraries 🛠

- **Pandas** for data manipulation
- **NumPy** for numerical operations
- **Matplotlib** for visualisation
- Dataset from `sklearn.datasets`

## Steps/Methodology 📋

1. **Load the dataset**: Import the Iris dataset from `sklearn.datasets` and convert it to a Pandas DataFrame.
2. **Explore the data**: View the first few rows, check dimensions, and summarise the statistics.
3. **Visualise relationships**: Plot a scatter diagram of sepal length vs sepal width, coloured by species.
4. **Compute correlations**: Evaluate the correlation matrix to understand relationships between features.

## Key Insights 🌟

- *Setosa* flowers tend to have smaller sepal lengths and larger sepal widths compared to the other species.
- There is a positive correlation between sepal length and petal length across species, while sepal width is negatively correlated with petal length.

## Visuals 📊

![Sepal Length vs Width](images/iris_sepal_scatter.png)

## Running the Analysis 🧠

To reproduce this analysis, run the provided `analysis.ipynb` Jupyter notebook (or `analysis.py` script). Ensure you have the dependencies installed:

```bash
pip install pandas numpy matplotlib scikit-learn
```

Then execute the code to generate the plots and outputs.

