current_age = input("Enter your current age: ")
years_left = 100 - int(current_age)
months_left = years_left * 12
days_left = years_left * 365
weeks_left = years_left * 52

print(f"You have {years_left} years, {months_left} months, {days_left} days, and {weeks_left} weeks left until you turn 100.")