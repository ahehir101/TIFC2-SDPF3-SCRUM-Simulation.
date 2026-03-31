import pandas as pd 
import matplotlib.pyplot as plt 


# Load the dataset 
df = pd.read_csv(
    "C:/Users/AdrianHehir/OneDrive - Generation/Documents/synch/"
    "da/python/RR-SP1a - Python Practical task Titanic/titanic3.csv")

# The following lines of code was just used by me to investigate the data

# print(df['sex'].value_counts())
# # print(df.info())
# # print(df.isna())
# # print(df.isna().sum())
# # df_dropped = df.dropna()
# # print(df_dropped.isna().sum())
# # print(len(df), len(df_dropped))
# # print(df_dropped.shape)

# # drop rows with missing values for class, sex or survived
df_drop = df.dropna(subset=['pclass', 'sex', 'survived'])
# # print(df.shape)
# # print(df_drop.shape)
# # print(df_drop.isna().sum())
# # print(df_drop)

# # drop duplicate names
df_drop_dup = df_drop.drop_duplicates(subset=["name"])
# # print(len(df_drop), len(df_drop_dup))
# # print(df_drop_dup.head(1))

# # 3a and 3b Create a reshaped DataFrame that shows the number of passengers for 
# # each combination of: 
# #     Gender (sex) 
# #     Passenger class (pclass) 
# #     Survival status (survived)
# # Then display the reults as a dataframe 


reshaped_pivot_table = df_drop_dup.pivot_table(
    index=['sex', 'pclass'],
    columns='survived',
    values='name',
    aggfunc='count',
    fill_value=0
)
print(reshaped_pivot_table)

# Same thing using groupby
reshaped_df = (
    df
    .groupby(['sex', 'pclass', 'survived'])
    .size()
    .unstack(fill_value=0)
)
print(reshaped_df)


# Same thing just subsetting and filtering and NOT using groupby or pivottables

# Example: count passengers for each combination of sex, pclass, and survived

# Get all unique values first
sexes = df['sex'].dropna().unique()
pclasses = df['pclass'].dropna().unique()
survivals = df['survived'].dropna().unique()

# Initialize a dictionary to store counts
counts = []

# Loop through all combinations
for sex in sexes:
    for pclass in pclasses:
        for survived in survivals:
            count = df[
                (df['sex'] == sex) &
                (df['pclass'] == pclass) &
                (df['survived'] == survived)
            ].shape[0]  # number of rows matching the condition
            counts.append({
                'sex': sex,
                'pclass': pclass,
                'survived': survived,
                'passenger_count': count
            })

# Convert to a DataFrame
counts_df = pd.DataFrame(counts)
print(counts_df)