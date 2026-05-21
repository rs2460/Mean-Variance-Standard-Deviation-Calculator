import mean_var_std
from unittest import main

# Test the calculate function with the example from the requirements
print("Testing with [0,1,2,3,4,5,6,7,8]:")
result = mean_var_std.calculate([0,1,2,3,4,5,6,7,8])
print(result)

print("\n" + "="*50 + "\n")

# Test with another example
print("Testing with [2,6,2,8,4,0,1,5,7]:")
result2 = mean_var_std.calculate([2,6,2,8,4,0,1,5,7])
print(result2)

print("\n" + "="*50 + "\n")

# Test error handling
print("Testing error handling with list of 8 elements:")
try:
    result3 = mean_var_std.calculate([1,2,3,4,5,6,7,8])
except ValueError as e:
    print(f"ValueError caught: {e}")

print("\n" + "="*50 + "\n")
print("Running unit tests...\n")

# Run the unit tests
main(module='test_module', exit=False)
