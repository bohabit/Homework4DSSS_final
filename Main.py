# Import necessary libraries
# pandas is used for data manipulation and analysis. It provides data structures like DataFrame.
# matplotlib.pyplot is a plotting library that we'll use to create our visualizations.
import pandas as pd
import matplotlib.pyplot as plt

# --- Step 1: Load the Dataset ---
# We need to define the column names because the CSV file doesn't have a header row.
# These names are based on the dataset's description.
column_names = [
    'age', 'workclass', 'fnlwgt', 'education', 'education-num', 'marital-status',
    'occupation', 'relationship', 'race', 'sex', 'capital-gain', 'capital-loss',
    'hours-per-week', 'native-country', 'income'
]

# Load the CSV data into a pandas DataFrame.
# We specify the filename 'adult.csv', tell pandas there's no header,
# provide the column names we defined, and indicate that ' ?' should be treated as a missing value (NaN).
# 'sep=', \s*'' is used to handle whitespace around the commas in the csv.
try:
    df = pd.read_csv(
        'adult.csv',
        header=None,
        names=column_names,
        na_values=' ?',
        sep=r'\s*,\s*',
        engine='python'
    )
except FileNotFoundError:
    print("Error: 'adult.csv' not found. Please make sure the data file is in the same directory as the script.")
    exit()


# --- Step 2: Create and Save the Plots ---

# Set a larger font size for all plots to ensure readability, as requested in the homework.
plt.rcParams.update({'font.size': 14})

# --- Plot A: Age Distribution of Respondents (Histogram) ---
# A histogram is a great choice for visualizing the distribution of a single continuous variable like age.
plt.figure(figsize=(10, 6))  # Create a new figure with a specific size for the plot.
plt.hist(df['age'].dropna(), bins=15, edgecolor='black') # dropna() removes any missing age values.
plt.title('A: Age Distribution of Respondents') # Set the plot title.
plt.xlabel('Age') # Set the label for the x-axis.
plt.ylabel('Frequency') # Set the label for the y-axis.
plt.grid(axis='y', alpha=0.75) # Add a grid to the y-axis for easier reading.
plt.tight_layout() # Adjust plot to ensure everything fits without overlapping.
plt.savefig('age_distribution.svg') # Save the plot as an SVG file.
plt.close() # Close the plot to free up memory.

print("Saved 'age_distribution.svg'")


# --- Plot B: Relationship Status Frequency (Bar Chart) ---
# A bar chart is ideal for showing the frequency of different categories, like relationship status.
plt.figure(figsize=(10, 7)) # Create a new figure.
relationship_counts = df['relationship'].value_counts() # Count occurrences of each relationship status.
relationship_counts.plot(kind='bar', color='skyblue', edgecolor='black') # Create a bar plot.
plt.title('B: Frequency of Each Relationship Status')
plt.xlabel('Relationship Status')
plt.ylabel('Number of Respondents')
plt.xticks(rotation=45, ha='right') # Rotate x-axis labels for better readability.
plt.grid(axis='y', alpha=0.75)
plt.tight_layout()
plt.savefig('relationship_status.svg')
plt.close()

print("Saved 'relationship_status.svg'")


# --- Plot C: Salary by Educational Level (Stacked Bar Chart) ---
# A stacked bar chart is effective here to compare the two income levels across different education categories.
# First, let's clean up the 'income' column to have consistent values.
df['income'] = df['income'].str.replace('.', '', regex=False)

# Group data by 'education' and 'income' and count the number of respondents in each group.
education_income = df.groupby(['education', 'income']).size().unstack(fill_value=0)

# To make the chart more informative, let's sort by the total number of respondents per education level.
education_income['total'] = education_income.sum(axis=1)
education_income = education_income.sort_values('total', ascending=False).drop('total', axis=1)


# Plotting the stacked bar chart.
plt.figure(figsize=(12, 8))
education_income.plot(kind='bar', stacked=True, colormap='viridis', edgecolor='black')
plt.title('C: Respondent Salary by Educational Level')
plt.xlabel('Educational Level')
plt.ylabel('Number of Respondents')
plt.xticks(rotation=45, ha='right')
plt.legend(title='Income')
plt.grid(axis='y', alpha=0.75)
plt.tight_layout()
plt.savefig('education_salary.svg')
plt.close()

print("Saved 'education_salary.svg'")
print("\nAll plots have been generated and saved as SVG files.")
