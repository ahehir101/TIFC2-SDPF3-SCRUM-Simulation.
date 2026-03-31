# males vs females in 1st class only  
# Survival counts Plot a bar chart showing for, 
# using the reshaped DataFrame.

import pandas as pd 
import matplotlib.pyplot as plt 

# Load the dataset 
df = pd.read_csv(
    "C:/Users/AdrianHehir/OneDrive - Generation/Documents/synch/"
    "da/python/RR-SP1a - Python Practical task Titanic/titanic3.csv")

# drop rows with missing values for class, sex or survived
df_drop = df.dropna(subset=['pclass', 'sex', 'survived'])

# drop duplicate names
df_drop_dup = df_drop.drop_duplicates(subset=["name"])

# reshape the dataframe using  .pivot_table
reshaped_pivot_table = df_drop_dup.pivot_table(
    index=['sex', 'pclass'],
    columns='survived',
    values='name',
    aggfunc='count',
    fill_value=0
)
print(reshaped_pivot_table)


# Filter rows where pclass == 1.0
first_class = reshaped_pivot_table[reshaped_pivot_table.index.get_level_values
                                   ('pclass') == 1.0]

# Select only the survived columns (0 and 1)
first_class = first_class[[0.0, 1.0]]
print(first_class)

#  Optional: rename columns for clarity
first_class.columns = ['Died', 'Survived']

# # Plot side-by-side bar chart
first_class.plot(kind='bar', rot=0)

plt.title('1st Class Survival Counts by Sex')
plt.xlabel('Sex')
plt.ylabel('Number of Passengers')
plt.xticks(ticks=range(len(first_class.index)), labels=first_class.index.get_level_values('sex'))
plt.show()