import sys

# Check if arguments are provided (Principal, Rate, Time)
if len(sys.argv) == 4:
    principal = float(sys.argv[1])
    rate = float(sys.argv[2])
    time = float(sys.argv[3])
else:
    # Default values (for Jenkins build if no parameters provided)
    principal = 5000
    rate = 5
    time = 2

# Calculate Simple Interest
simple_interest = (principal * rate * time) / 100

# Display Results
print("Simple Interest Calculation")
print(f"Principal: {principal}")
print(f"Rate: {rate}%")
print(f"Time: {time} years")
print(f"Simple Interest: {simple_interest}")
