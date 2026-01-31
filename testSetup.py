import pandas as pd
import numpy as np

print("--- 1. TESTING NUMPY (Math) ---")
arr = np.array([1,2,3,4])
print(f"Numpy Array: {arr}")

print("\n--- 2. TESTING PANDAS (Data Tables) ---")
data = {
    'Video Title' : ['vlog1','vlog2','vlog3'],
    'Views' : [1000,2000,1500]
}

df = pd.DataFrame(data)

print("Pandas DataFrame created successfully:")
print(df)