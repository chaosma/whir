import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

csv_data1= """20,2,308.41,397.55,1572,108680
20,4,553.10,559.78,1561,150344
20,8,1190.51,677.93,1547,233896
20,16,2175.24,866.33,1560,402472
20,32,4093.99,1249.69,1568,739208"""

csv_data2="""10,16,65.59,10.52,247,287880
11,16,116.66,22.60,336,335384
12,16,126.09,38.22,483,355816
13,16,186.30,51.88,619,386280
14,16,263.26,80.68,749,373720
15,16,323.52,95.99,834,397480
16,16,506.66,162.59,1036,396600
17,16,671.79,232.76,1151,402040
18,16,825.87,331.08,1234,400072
19,16,1466.30,491.27,1359,400088
20,16,2018.33,821.73,1577,403176
21,16,4822.74,1512.59,1701,404936
22,16,8002.68,3269.00,1775,402680
23,16,17801.79,4198.34,1898,402632
24,16,26175.98,6711.74,2071,403608
25,16,53020.35,13222.66,2156,403640
26,16,84434.65,27409.65,2255,402472
27,16,180027.71,50565.09,2355,401656"""

# Convert the CSV data into a DataFrame
data1 = pd.read_csv(StringIO(csv_data1), header=None)
data2 = pd.read_csv(StringIO(csv_data2), header=None)

# Assign column names (optional for readability)
data1.columns = ["num_variables", "num_polys", "commit_time", "open_time", "num_verifier_hashes", "proof_size"]
data2.columns = ["num_variables", "num_polys", "commit_time", "open_time", "num_verifier_hashes", "proof_size"]

# Display the columns for user selection
print(f"[data1] x_axis = num_polys")
print(f"[data2] x_axis = num_variables")
print("available y_axis:")
for col in data1.columns[2:]:
    print(f"{data1[col].name}")

# User input to select x and y axes
which = input("Enter the dataset(1 or 2): ")
y_col = input("Enter the column name for the y-axis: ")

data = data2
x_col = "num_variables"
if which == "1":
    data = data1
    x_col = "num_polys"

# Check if the selected columns exist
if y_col not in data.columns:
    print("Invalid column selection. Please try again.")
else:
    # Plot the selected columns
    plt.figure(figsize=(10, 6))
    plt.plot(data[x_col], data[y_col], marker='o', linestyle='-', label=f'{x_col} vs {y_col}')
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    plt.title(f'Plot of {x_col} vs {y_col}')
    plt.legend()
    plt.grid()
    plt.show()

