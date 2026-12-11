import math

h = int(input("Enter height: "))
w = int(input("Enter width: "))
one_can_coverage = int(input("Enter one can coverage: "))

def cans(height,width,cover):
    Area = height * width
    total_cans = Area / cover

    print(f"You will need {math.ceil(total_cans)} to paint your wall")


cans(height = h,width = w,cover = one_can_coverage)
