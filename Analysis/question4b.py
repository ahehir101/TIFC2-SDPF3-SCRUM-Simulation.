# Average Fare Paid by Survivors vs. Non-Survivors 
# A bar chart comparing fares paid by survivors and non-survivors.

import pandas as pd 
import matplotlib.pyplot as plt 

# Load the dataset 
df = pd.read_csv(
    "C:/Users/AdrianHehir/OneDrive - Generation/Documents/synch/"
    "da/python/RR-SP1a - Python Practical task Titanic/titanic3.csv"
)

# --- Visualization 2: Average Fare Paid by Survivors vs. Non-Survivors --- 
# Drop missing values in 'fare' or 'survived' 
fare_survival = df[df['fare'].notnull() & df['survived'].notnull()] 

# Group by survival status and compute average fare 
fare_by_survival = fare_survival.groupby('survived')['fare'].mean() 

# Rename index for readability: 0 = Died, 1 = Survived 
fare_by_survival.index = ['Did Not Survive', 'Survived'] 

# Plot 
plt.figure(figsize=(8, 5)) 
fare_by_survival.plot(kind='bar', color=['salmon', 'mediumseagreen'], edgecolor='black') 
plt.title('Average Fare Paid: Survivors vs. Non-Survivors') 
plt.xlabel('Passenger Status') 
plt.ylabel('Average Fare ($)') 
plt.xticks(rotation=0) 
plt.grid(axis='y') 
plt.tight_layout() 
plt.show() 
