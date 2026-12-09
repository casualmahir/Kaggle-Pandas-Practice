# Kaggle Learn: Pandas - Lesson 4: Grouping and Sorting
# `reviews` is the wine reviews DataFrame loaded in the notebook.

# Q1: Number of reviews written by each reviewer.
reviews_written = reviews.groupby('taster_twitter_handle').taster_twitter_handle.count()

# Q2: Best (maximum) points for each price, sorted by price.
best_rating_per_price = reviews.groupby('price')['points'].max().sort_index()

# Q3: agg() runs several summary functions at once.
price_extremes = reviews.groupby('variety').price.agg(['min', 'max'])

# Q4: Sort by several columns: min price first, then max price to break ties.
sorted_varieties = price_extremes.sort_values(by=['min', 'max'], ascending=False)

# Q5: Average score given by each reviewer.
reviewer_mean_ratings = reviews.groupby('taster_name').points.mean()

# Q6: Group by two columns to get a MultiIndex, then sort by count.
country_variety_counts = (
    reviews.groupby(['country', 'variety']).size().sort_values(ascending=False)
)
