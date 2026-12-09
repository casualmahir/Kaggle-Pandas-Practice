# Kaggle Learn: Pandas - Lesson 1: Creating, Reading and Writing

import pandas as pd

# Q1: A DataFrame is built from a dictionary: keys are column names,
# values are lists of data.
fruits = pd.DataFrame({'Apples': [30], 'Bananas': [21]})

# Q2: The index argument sets custom row labels.
fruit_sales = pd.DataFrame(
    {'Apples': [35, 41], 'Bananas': [21, 34]},
    index=['2017 Sales', '2018 Sales']
)

# Q3: A Series is a single column of data. It can have an index and a name.
ingredients = pd.Series(
    ['4 cups', '1 cup', '2 large', '1 can'],
    index=['Flour', 'Milk', 'Eggs', 'Spam'],
    name='Dinner'
)

# Q4: Read a CSV file. index_col=0 uses the first column as the row index.
reviews = pd.read_csv("../input/wine-reviews/winemag-data_first150k.csv", index_col=0)

# Q5: Save a DataFrame to disk as a CSV file.
animals = pd.DataFrame({'Cows': [12, 20], 'Goats': [22, 19]}, index=['Year 1', 'Year 2'])
animals.to_csv("cows_and_goats.csv")
