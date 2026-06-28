import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rolls = np.random.randint(1,7, size=10000)

plt.hist(rolls, bins=6)
plt.title("Dice rolls")
plt.xlabel("Face value")
plt.ylabel("Frequency")
plt.savefig("Dice_roll")
plt.show()

empirical_mean = np.mean(rolls)
empirical_variance = np.var(rolls)
print(f"The comparision between mean and theoretical (3.5): {empirical_mean:.4f} | Theoretical: 3.5")
print(f"The comparision between variance and theoretical (3.5): {empirical_variance:.4f} | Theoretical: 2.95")

#Task 2 - 2 dice roll
die1 = np.random.randint(1,7,size=10000)
die2 = np.random.randint(1,7,size=10000)
sums = die1 + die2

plt.hist(sums, bins=11)
plt.title("Sum of 2 dice (10,000 rolls)")
plt.xlabel("Sum")
plt.ylabel("Frequency")
plt.savefig("2 dice roll")
plt.show()

empirical_mean1 = np.mean(sums)
empirical_variance1 = np.var(sums)
print(f"The comparision between mean 1 and theoretical (7): {empirical_mean1:.4f} | Theoretical: 7")
print(f"The comparision between variance 1 and theoretical (5.83): {empirical_variance1:.4f} | Theoretical: 5.83")

# Different way with final comparison Compare Empirical vs Theoretical (Mean & Variance)
# Step 1: Re-run dice simulations (or use values from Task 1 & 2)
rolls_1die = np.random.randint(1, 7, size=10000)
die1 = np.random.randint(1, 7, size=10000)
die2 = np.random.randint(1, 7, size=10000)
sums_2dice = die1 + die2

# Step 2: Compute empirical values
emp_mean_1 = np.mean(rolls_1die)
emp_var_1 = np.var(rolls_1die)
emp_mean_2 = np.mean(sums_2dice)
emp_var_2 = np.var(sums_2dice)

# Step 3: Theoretical values (constants)
theo_mean_1, theo_var_1 = 3.5, 2.92
theo_mean_2, theo_var_2 = 7, 5.83

# Step 4: Build DataFrame
data = {
    "Metric": ["1 Die Mean", "1 Die Variance", "2 Dice Mean", "2 Dice Variance"],
    "Empirical": [emp_mean_1, emp_var_1, emp_mean_2, emp_var_2],
    "Theoretical": [theo_mean_1, theo_var_1, theo_mean_2, theo_var_2]
}
df = pd.DataFrame(data)
df["Difference"] = abs(df["Empirical"] - df["Theoretical"])

# Step 5: Print the table
print(df)