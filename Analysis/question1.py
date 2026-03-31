import pandas as pd 

# Question 1: What is the average age of the people who survived? 

# Load the dataset
df = pd.read_csv(
    "C:/Users/AdrianHehir/OneDrive - Generation/Documents/synch/"
    "da/python/RR-SP1a - Python Practical task Titanic/titanic3.csv"
)



# Filter only the survivors (survived == 1) and exclude missing ages.
survivors = df[(df['survived'] == 1) & (df['age'].notnull())] 

# Calculate the average age 
average_age = survivors['age'].mean() 
print(f"Average age of survivors: {average_age:.2f} years") 