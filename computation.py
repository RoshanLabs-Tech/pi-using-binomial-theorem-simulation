import math

# Accepted value of pi
actual_pi = math.pi

# Number of terms
N = 1000

# Initial coefficient
c = 1.0

# Initial sum
total = 0.0

# Calculate the series
for r in range(N):

    total += c / (2 * r + 1)

    c = c * (r - 0.5) / (r + 1)

# Approximation of pi
approx_pi = 4 * total

# Calculate absolute error
error = abs(actual_pi - approx_pi)

# Display results
print("Accepted value of pi:", actual_pi)
print("Calculated value of pi:", approx_pi)
print("Absolute error:", error)
print("Number of terms:", N)

input()