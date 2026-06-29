def leap_year(year):
     if year %100==0 and year%400==0 or year%100!=0 and year%4==0:
          return True
     
     else:
          return False
     
print(leap_year(2024))
print(leap_year(2018))
print(leap_year(2004))
print(leap_year(2009))