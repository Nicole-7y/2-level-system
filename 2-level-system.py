import random
import math


def theoretical_p0(omega, t, c):
    c_x, c_y, c_z = c
    norm_c = math.sqrt(c_x**2 + c_y**2 + c_z**2)

    if norm_c == 0:
        raise ValueError("c cannot be the zero vector")

    c_x_hat = c_x / norm_c
    c_y_hat = c_y / norm_c
    c_z_hat = c_z / norm_c

    # Bloch vector of the evolved state
    n_x_hat = 0
    n_y_hat = -math.sin(2 * omega * t)
    n_z_hat = math.cos(2 * omega * t)

    dot = n_x_hat * c_x_hat + n_y_hat * c_y_hat + n_z_hat * c_z_hat

    return 0.5 * (1 + dot)


def func(omega, t, c, N):
    if len(c) != 3:
        raise ValueError("c must have 3 components")

    p0 = theoretical_p0(omega, t, c)
    p1 = 1 - p0

    population = ['0', '1']
    weights = [p0, p1]

    output = random.choices(population, weights=weights, k=N)
    return output


def probability(results, value):
    return results.count(value) / len(results)


def expected_val(results, c):
    c_x, c_y, c_z = c
    norm_c = math.sqrt(c_x**2 + c_y**2 + c_z**2)

    p0 = probability(results, '0')
    p1 = probability(results, '1')

    output = p0 * norm_c - p1 * norm_c
    return output


def var(results, c):
    c_x, c_y, c_z = c
    norm_c = math.sqrt(c_x**2 + c_y**2 + c_z**2)

    mean = expected_val(results, c)
    output = probability(results, '0') * ((norm_c - mean) ** 2) + probability(results, '1') * ((-norm_c - mean) ** 2)
    return output


def theoretical_expectation(omega, t, c):
    c_x, c_y, c_z = c

    n_x_hat = 0
    n_y_hat = -math.sin(2 * omega * t)
    n_z_hat = math.cos(2 * omega * t)

    return c_x * n_x_hat + c_y * n_y_hat + c_z * n_z_hat


def theoretical_variance(omega, t, c):
    c_x, c_y, c_z = c
    norm_c = math.sqrt(c_x**2 + c_y**2 + c_z**2)
    exp = theoretical_expectation(omega, t, c)
    return norm_c**2 - exp**2


def convergence_test(omega, t, c):
    N_values = [10, 100, 1000, 10000]

    exp_theory = theoretical_expectation(omega, t, c)
    var_theory = theoretical_variance(omega, t, c)

    print("=== Convergence Test ===")
    print(f"omega = {omega}, t = {t}, c = {c}")
    print(f"Theoretical ⟨O⟩ = {exp_theory:.5f}")
    print(f"Theoretical Var(O) = {var_theory:.5f}\n")

    for N in N_values:
        results = func(omega, t, c, N)

        exp_sim = expected_val(results, c)
        var_sim = var(results, c)

        print(f"N = {N}")
        print(f"⟨O⟩ = {exp_sim:.5f} | error = {abs(exp_sim - exp_theory):.5f}")
        print(f"Var = {var_sim:.5f} | error = {abs(var_sim - var_theory):.5f}")
        print("-" * 40)


def run_test_case(omega, t, c, N, label):
    print(f"=== {label} ===")
    print(f"Input: omega = {omega}, t = {t}, c = {c}, N = {N}")

    results = func(omega, t, c, N)

    print(results)

    p0 = probability(results, '0')
    p1 = probability(results, '1')

    print(f"P(0) = {p0:.5f}")
    print(f"P(1) = {p1:.5f}")

    val = expected_val(results, c)
    print(f"Simulated expectation value = {val:.5f}")
    print()

# Test case 1
run_test_case(
    omega=1,
    t=0,
    c=(0, 0, 1),
    N=100,
    label="Test Case 1"
)

# Test case 2
run_test_case(
    omega=1,
    t=math.pi / 4,
    c=(0, 1, 0),
    N=100,
    label="Test Case 2"
)

# Convergence test
convergence_test(
    omega=1,
    t=0.7,
    c=(0, 1, 1)
)

# ----------------------------
# User input
# ----------------------------

allowed = {
    "pi": math.pi,
    "arcsin": math.asin,
    "arccos": math.acos,
    "arctan": math.atan
}

print("\n=== User Input ===")
omega = float(input("Enter omega: "))
time = eval(input("Enter time (e.g. pi/4): "), {"__builtins__": None}, allowed)
c = tuple(map(float, input("Enter vector c as three numbers (e.g. 0 1 1): ").split()))
N = int(input("Enter N: "))

results = func(omega, time, c, N)

print(results)

p0 = probability(results, '0')
p1 = probability(results, '1')

print(f"P(0) = {p0:.5f}")
print(f"P(1) = {p1:.5f}")

val = expected_val(results, c)
print(f"Simulated expectation value = {val:.5f}")