# Task 4

import shop_package.discount as disc
from shop_package.billing import calculate_total, apply_tax

print("discount price ", disc.apply_discount(1000,10))

print("flat discount ", disc.flat_discount(1000))

print("Sum of all prices is ", calculate_total([100,200,300]))

print("apply tax : ", apply_tax(1000))