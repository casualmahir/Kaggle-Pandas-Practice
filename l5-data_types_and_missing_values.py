# Kaggle Learn: Pandas - Lesson 5: Data Types and Missing Values
# `reviews` is the wine reviews DataFrame loaded in the notebook.

# Q1: The data type of a column.
dtype = reviews.points.dtype

# Q2: astype() converts a column to another type.
point_strings = reviews.points.astype('str')

# Q3: isnull() marks missing values. sum() counts the True values.
n_missing_prices = reviews.price.isnull().sum()

# Q4: fillna() replaces missing values, then value_counts() counts them.
reviews_per_region = reviews.region_1.fillna('Unknown').value_counts()
