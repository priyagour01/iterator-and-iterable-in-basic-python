# yield : yield function ko pause kar deta h band nhi karta .
# agle call pr fuction wahi se resume hota h jahan se yield hua tha
# iska use tab hota h jab hume sequence of value ek - ek karke chahiye hote tab.(saare ek sathh nhi)
# ex.

def show_nums():
    for i in range(1,4):
        yield i
result = show_nums()
print(next(result))
print(next(result))
print(next(result))
# print(next(result))  # error

# second ex.
def square_numbers(nums):
    for i in nums:
        yield i * i
result = square_numbers([1,2,3,4,5])
for val in result:
    print(val)        
