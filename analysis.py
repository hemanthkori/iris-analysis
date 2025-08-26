"""
analysis.py

This script performs basic exploratory data analysis on the Iris flower
dataset. It loads the dataset from the local `iris.csv`, prints a
summary, and generates a scatter plot showing sepal length versus
sepal width coloured by species.

Run this script from the root of the repository:

```
python analysis.py
```
"""

import pandas as pd
import matplotlib.pyplot as plt

def main():
    # Load the data
    df = pd.read_csv('iris.csv')
    # Display basic info
    print("Head of dataset:\n", df.head())
    print("\nSummary statistics:\n", df.describe())
    # Scatter plot sepal length vs sepal width by species
    plt.figure()
    for species in df['species'].unique():
        subset = df[df['species'] == species]
        plt.scatter(
            subset['sepal length (cm)'],
            subset['sepal width (cm)'],
            label=species,
        )
    plt.title('Iris Dataset: Sepal Length vs Sepal Width by Species')
    plt.xlabel('Sepal Length (cm)')
    plt.ylabel('Sepal Width (cm)')
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    main()