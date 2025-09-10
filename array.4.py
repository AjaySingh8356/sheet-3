arr = [10, 20, 30, 40, 50]
n = int(input("Enter an increment number: "))

# Create a new array by adding n to each element of arr
new_arr = [x + n for x in arr]

print("Original array:", arr)
print("Incremented array:", new_arr)
