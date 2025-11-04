import csv

# load adult dataset
with open("adult.data", "r") as f:
    reader = csv.reader(f)
    data = [row for row in reader if len(row) > 0]

# user input, answering questions based on fields in adult.data
print("=== Income Prediction using Rule-Based AI ===")
age = int(input("Enter your age: "))
education = input("Enter your education level (e.g., Bachelors, HS-grad, Masters): ").strip()
occupation = input("Enter your occupation (e.g., Exec-managerial, Sales, Tech-support): ").strip()
hours = int(input("Enter your average hours worked per week: "))

# simple rule-based prediction method
if education in ["Masters", "Doctorate", "Prof-school"] and hours > 40 and age > 28:
    prediction = ">50K"
elif education in ["Bachelors"] and hours >= 45:
    prediction = ">50K"
elif occupation in ["Exec-managerial", "Prof-specialty"] and hours >= 40:
    prediction = ">50K"
else:
    prediction = "<=50K"

# output
print("\n--- Results ---")
print(f"Predicted income category: {prediction}")
print("\nExplanation:")
print("This prediction is based on rule-based logic derived from common Adult dataset patterns.")
print("Rules use education level, occupation type, working hours, and age to decide likely income range.")
