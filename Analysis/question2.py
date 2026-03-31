import pandas as pd 

#  Which gender had a higher survival rate, male or female? Show this as
#  a bar chart.

# Load the dataset 
df = pd.read_csv(
    "C:/Users/AdrianHehir/OneDrive - Generation/Documents/synch/"
    "da/python/RR-SP1a - Python Practical task Titanic/titanic3.csv"
)

# Drop rows with missing 'sex' or 'survived' values 
df = df[df['sex'].notnull() & df['survived'].notnull()] 


# Group by sex and calculate survival rate in percentage 

survival_rates = df.groupby('sex')['survived'].mean() * 100 
print("Survival rates by gender (in %):") 
print(survival_rates.round(2)) 


# Determine which gender had a higher survival rate 

higher_survival_gender = survival_rates.idxmax() 

print(f"\nGender with higher survival rate: {higher_survival_gender.capitalize()}") 