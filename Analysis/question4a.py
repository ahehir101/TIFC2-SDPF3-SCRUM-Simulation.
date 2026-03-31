# Using matplotlib and pandas create the following visualisations:
# Survival Rate by Passenger Class – A bar chart comparing survival 
# rates across 1st, 2nd, and 3rd class.

import pandas as pd 
import matplotlib.pyplot as plt 

 

# Load the dataset 
df = pd.read_csv(
    "C:/Users/AdrianHehir/OneDrive - Generation/Documents/synch/"
    "da/python/RR-SP1a - Python Practical task Titanic/titanic3.csv"
)


# --- Visualization 1: Survival Rate by Passenger Class --- 
# Drop missing values in relevant columns 
class_survival = df[df['pclass'].notnull() & df['survived'].notnull()] 


# Group by passenger class and compute survival rate 
survival_by_class = class_survival.groupby('pclass')['survived'].mean() * 100 

 

# Plot 
plt.figure(figsize=(8, 5)) 
survival_by_class.plot(kind='bar', color='green', edgecolor='black') 
plt.title('Survival Rate by Passenger Class') 
plt.xlabel('Passenger Class') 
plt.ylabel('Survival Rate (%)') 
plt.xticks([0, 1, 2], ['1st Class', '2nd Class', '3rd Class'], rotation=0) 
plt.ylim(0, 100) 
plt.grid(axis='y') 
plt.tight_layout() 
plt.show() 