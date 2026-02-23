#birth year from user
birth_year = int(input("Enter your birth year: "))

# set current year
current_year = 2026

# calculate current age
age = current_year - birth_year

print("Your current age is:", age)

# calculate age in months
months = age * 12
print("Age in months:", months)

# calculate age in days
days = age * 365
print("Age in days:", days)

# calculate age in hours
hours = days * 24
print("Age in hours:", hours)

# calculate age in minutes
minutes = hours * 60
print("Age in minutes:", minutes)

# calculate years left to reach 100
years_left = 100 - age
print("Years until age 100:", years_left)