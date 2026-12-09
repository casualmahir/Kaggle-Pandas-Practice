# Kaggle Learn: Pandas - Lesson 3: Summary Functions and Maps
# `reviews` is the wine reviews DataFrame loaded in the notebook.

# Q1: Median of a column.
median_points = reviews.points.median()

# Q2: unique() returns each distinct value once.
countries = reviews.country.unique()

# Q3: value_counts() counts how often each value appears.
reviews_per_country = reviews.country.value_counts()

# Q4: Centering: subtract the mean from every value.
centered_price = reviews.price - reviews.price.mean()

# Q5: idxmax() gives the index label of the highest value.
bargain_idx = (reviews.points / reviews.price).idxmax()
bargain_wine = reviews.loc[bargain_idx, 'title']

# Q6: map() applies a function to every value in a column.
n_trop = reviews.description.map(lambda desc: 'tropical' in desc).sum()
n_fruity = reviews.description.map(lambda desc: 'fruity' in desc).sum()
descriptor_counts = pd.Series([n_trop, n_fruity], index=['tropical', 'fruity'])

# Q7: apply() with axis='columns' runs a function on every row.
def stars(row):
    if row.country == "Canada":
        return 3
    elif row.points >= 95:
        return 3
    elif row.points >= 85:
        return 2
    else:
        return 1

star_ratings = reviews.apply(stars, axis='columns')
