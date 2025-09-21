import pandas as pd

df = pd.read_csv("Can the virus be transmitted asymptomatically or during the incubation period_.csv")
print(df.head())
import pandas as pd

# Load the CSV file (make sure it's in the same folder as this script)
df = pd.read_csv("Can the virus be transmitted asymptomatically or during the incubation period_.csv")

# Display the first 5 rows
print(df.head())
import pandas as pd

# Load your CSV file
df = pd.read_csv("Can the virus be transmitted asymptomatically or during the incubation period_.csv")

# Count missing values per column
print("Missing values per column:")
print(df.isnull().sum())

# Total missing values in the whole dataset
print("\nTotal missing values:", df.isnull().sum().sum())
import matplotlib.pyplot as plt
import seaborn as sns
print("Libraries are working ✅")
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("Can the virus be transmitted asymptomatically or during the incubation period_.csv")
print(df.head())   # check columns

# Example: scatter plot (replace col1, col2 with real column names)
sns.scatterplot(x="Age", y="Score", data=df)
plt.show()
df = pd.read_csv("Can the virus be transmitted asymptomatically or during the incubation period_.csv")



