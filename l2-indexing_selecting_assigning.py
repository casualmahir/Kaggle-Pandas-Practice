# Kaggle Learn: Pandas - Lesson 2: Indexing, Selecting and Assigning
# `reviews` is the wine reviews DataFrame loaded in the notebook.

# Q1: Select one column.
desc = reviews['description']

# Q2: iloc selects by position. This gets the first value of a column.
first_description = reviews['description'].iloc[0]

# Q3: The first row of data (a Series).
first_row = reviews.iloc[0]

# Q4: The first 10 values of a column. iloc excludes the end position.
first_descriptions = reviews['description'].iloc[:10]

# Q5: loc selects by index label. Pass a list to pick several rows.
indices = [1, 2, 3, 5, 8]
sample_reviews = reviews.loc[indices]

# Q6: loc with rows and columns: loc[rows, columns].
columns = ['country', 'province', 'region_1', 'region_2']
indices = [0, 1, 10, 100]
df = reviews.loc[indices, columns]

# Q7: First 100 records. loc includes the end label, so :99 gives 100 rows.
columns = ['country', 'variety']
df = reviews.loc[:99, columns]

# Q8: Conditional selection: keep rows where the condition is True.
italian_wines = reviews[reviews.country == 'Italy']

# Q9: Combine conditions with & (and) and wrap each in parentheses.
# isin() checks whether a value is in a list.
top_oceania_wines = reviews.loc[
    (reviews.country.isin(['Australia', 'New Zealand'])) & (reviews.points >= 95)
]
