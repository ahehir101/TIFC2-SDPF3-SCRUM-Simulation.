import pandas as pd
import matplotlib.pyplot as plt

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

import matplotlib.pyplot as plt

# Bar plot using Matplotlib
plt.figure(figsize=(6,4))
plt.bar(survival_rates.index, survival_rates, color=['lightblue', 'lightpink'])
plt.ylabel('Survival Rate (%)')
plt.title('Titanic Survival Rate by Gender')
plt.ylim(0, 100)  # Optional, ensures the y-axis goes from 0 to 100
for i, rate in enumerate(survival_rates):
    plt.text(i, rate + 2, f"{rate:.2f}%", ha='center')  # Adds value labels on top of bars
plt.show()