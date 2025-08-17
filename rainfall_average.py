# Pseudocode:
# Ask the user how many years of data they want to enter.
# Use a loop to go through each year.
# Inside that loop, use another loop to go through 12 months.
# For each month, ask the user how many inches of rain fell.
# Add all rainfall to a total.
# After all data is entered, calculate:
# - the total number of months
# - the total rainfall
# - the average rainfall per month
# Display the results.
# Ask the user how many years of data they want to enter
years = int(input("Enter the number of years: "))

total_rainfall = 0
total_months = years * 12

# Loop through each year
for year in range(1, years + 1):
    print(f"\nYear {year}")
    # Loop through each month
    for month in range(1, 13):
        rainfall = float(input(f"Enter rainfall in inches for month {month}: "))
        total_rainfall += rainfall

# Calculate average rainfall
average_rainfall = total_rainfall / total_months

# Show results
print(f"\nNumber of months: {total_months}")
print(f"Total rainfall: {total_rainfall:.2f} inches")
print(f"Average rainfall per month: {average_rainfall:.2f} inches")