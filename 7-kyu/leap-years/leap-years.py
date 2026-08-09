def is_leap_year(year):
    # your code here
    ans = True if year % 400 == 0 else False if year % 100 == 0 else True if year % 4 == 0 else False
​
    return ans