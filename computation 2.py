import math

# Accepted value of pi
actual_pi = math.pi

# Number of terms to investigate
term_counts = [1, 2, 3, 5, 10, 20, 50, 100, 500, 1000]

# Function to calculate pi using the infinite series
def calculate_pi(N):
    c = 1.0
    total = 0.0

    for r in range(N):
        total += c / (2 * r + 1)
        c = c * (r - 0.5) / (r + 1)

    return 4 * total


# Generate Observation Table 1
print("\nOBSERVATION TABLE 1")
print("-" * 55)
print(f"{'Number of Terms':<20}{'Approximate Value of Pi'}")
print("-" * 55)

for N in term_counts:
    approx_pi = calculate_pi(N)
    print(f"{N:<20}{approx_pi:.10f}")


# Generate Observation Table 2
print("\nOBSERVATION TABLE 2")
print("-" * 55)
print(f"{'Number of Terms':<20}{'Absolute Error'}")
print("-" * 55)

for N in term_counts:
    approx_pi = calculate_pi(N)
    error = abs(actual_pi - approx_pi)
    print(f"{N:<20}{error:.10f}")

print("-" * 55)
print("\nAccepted value of pi:", actual_pi)

input()