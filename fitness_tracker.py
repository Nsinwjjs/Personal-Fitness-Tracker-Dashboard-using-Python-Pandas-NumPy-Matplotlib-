import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# CSV file read
data = pd.read_csv(r"C:\Users\HP\Downloads\fitness_activities.csv")

# Dataset print
print("\n----- FITNESS DATA -----")
print(data)

# Total calories
total_calories = data["Calories Burned"].sum()
print("\nTotal Calories Burned:", total_calories)

# Average duration
avg_duration = data["Duration (Minutes)"].mean()
print("Average Duration:", avg_duration)

# Activity frequency
print("\nActivity Frequency:")
print(data["Activity Type"].value_counts())

# Bar Chart
activity_time = data.groupby("Activity Type")["Duration (Minutes)"].sum()

plt.figure()
activity_time.plot(kind='bar')
plt.title("Time Spent on Activities")
plt.xlabel("Activity Type")
plt.ylabel("Total Minutes")
plt.show()

# Line Graph
plt.figure()
plt.plot(data["Calories Burned"])
plt.title("Calories Burned Over Time")
plt.xlabel("Workout Number")
plt.ylabel("Calories")
plt.show()

# Pie Chart
plt.figure()
activity_time.plot(kind='pie', autopct='%1.1f%%')
plt.title("Activity Distribution")
plt.ylabel("")
plt.show()

# Heatmap
plt.figure()
corr = data[["Duration (Minutes)", "Calories Burned"]].corr()
sns.heatmap(corr, annot=True)
plt.title("Correlation Heatmap")
plt.show()