# Kaggle Learn: Pandas - Lesson 6: Renaming and Combining
# `reviews`, `gaming_products`, `movie_products`, `powerlifting_meets` and
# `powerlifting_competitors` are DataFrames loaded in the notebook.

# Q1: rename() with a dictionary changes column names.
renamed = reviews.rename(columns={'region_1': 'region', 'region_2': 'locale'})

# Q2: rename_axis() names the index itself.
reindexed = reviews.rename_axis('wines', axis='rows')

# Q3: concat() stacks DataFrames with the same columns on top of each other.
combined_products = pd.concat([gaming_products, movie_products])

# Q4: join() combines two tables side by side using a shared index.
# Both tables use MeetID as the key, so set it as the index first.
left = powerlifting_meets.set_index('MeetID')
right = powerlifting_competitors.set_index('MeetID')
powerlifting_combined = left.join(right)
