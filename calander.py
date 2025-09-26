def is_leap_year(year):
    """Return True if the given year is a leap year, else False."""
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False

def day_of_week(year, month, day):
    """Return the day of the week for a given date using Zeller's Congruence."""
    if month < 3:
        month += 12
        year -= 1
    k = year % 100
    j = year // 100
    h = (day + 13 * (month + 1) // 5 + k + k // 4 + j // 4 + 5 * j) % 7
    return h

def get_day_name(day_code):
    """Return the name of the day of the week based on the day code."""
    days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    return days[day_code]

def print_calendar(year):
    """Print the calendar for the given year."""
    months = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    days_in_month = [31, 29 if is_leap_year(year) else 28, 31, 30, 31, 30, 
                      31, 31, 30, 31, 30, 31]

    for month in range(12):
        print(f"\n{months[month]} {year}")
        print("Su Mo Tu We Th Fr Sa")
        
        start_day = day_of_week(year, month + 1, 1)
        
        print("   " * start_day, end="")
        
        for day in range(1, days_in_month[month] + 1):
            print(f"{day:2}", end=" ")
            if (start_day + day) % 7 == 0:
                print()
        
        print("\n" + "-" * 20)

if __name__ == "__main__":
    # Input year and display the calendar
    year = int(input("Enter the year: "))
    print_calendar(year)

    # Input date and determine the day of the week
    month = int(input("Enter month (1-12): "))
    day = int(input("Enter day (1-31): "))
    
    # Check if the date is valid
    if month < 1 or month > 12:
        print("Invalid month.")
    elif day < 1 or (day > 31 and month in [1, 3, 5, 7, 8, 10, 12]) or (day > 30 and month in [4, 6, 9, 11]) or (day > 29 and month == 2 and is_leap_year(year)) or (day > 28 and month == 2):
        print("Invalid day.")
    else:
        day_code = day_of_week(year, month, day)
        day_name = get_day_name(day_code)
        print(f"The day of the week for {month}/{day}/{year} is {day_name}.")

