# Import necessary libraries
# pandas is used for data manipulation and analysis. It provides data structures like DataFrame.
# matplotlib.pyplot is a plotting library that we'll use to create our visualizations.
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np # Import numpy for color generation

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
        'census_income_dataset.csv',
        header=None,
        names=column_names,
        na_values=' ?',
        sep=r'\s*,\s*',
        engine='python'
    )
except FileNotFoundError:
    print("Error: 'census_income_dataset.csv' not found. Please make sure the data file is in the same directory as the script.")
    exit()

# --- Data Cleaning ---
# The 'age' column might be read as a string (object type). We must convert it to a
# numeric type before performing mathematical operations like .max().
# pd.to_numeric handles this conversion. errors='coerce' will turn any values
# that can't be converted into 'NaN' (Not a Number), which can be dropped later.
df['age'] = pd.to_numeric(df['age'], errors='coerce')


# --- Step 2: Create and Save the Plots ---

# --- Aesthetic Improvements ---
# Apply a modern, clean style for all plots. This improves fonts, colors, and adds a grid.
plt.style.use('seaborn-v0_8-whitegrid')
# Set a larger font size for all plots to ensure readability, as requested in the homework.
plt.rcParams.update({'font.size': 14})

# --- Plot A: Age Distribution of Respondents (Histogram) ---
# A histogram is a great choice for visualizing the distribution of a single continuous variable like age.
# We create a figure and axes object for better control over the plot elements.
fig, ax = plt.subplots(figsize=(10, 6))
# Define clear, decade-based bins for the histogram to prevent clutter.
# This groups ages (e.g., 20-30, 30-40) making the plot cleaner.
bins = np.arange(10, df['age'].max() + 10, 10)
ax.hist(df['age'].dropna(), bins=bins, color='#3498db', edgecolor='black', rwidth=0.9) # rwidth adds a small gap between bars
ax.set_title('A: Age Distribution of Respondents', fontsize=16, fontweight='bold') # Make title stand out
ax.set_xlabel('Age', fontsize=12)
ax.set_ylabel('Frequency', fontsize=12)
# Set the x-axis ticks to match the bin edges for perfect alignment and clarity.
ax.set_xticks(bins)
fig.tight_layout() # Adjust plot to ensure everything fits without overlapping.
plt.savefig('age_distribution.svg') # Save the plot as an SVG file.
plt.close(fig) # Close the plot to free up memory.

print("Saved 'age_distribution.svg'")


# --- Plot B: Relationship Status Frequency (Bar Chart) ---
# A bar chart is ideal for showing the frequency of different categories, like relationship status.
fig, ax = plt.subplots(figsize=(10, 7)) # Create a figure and axes.
relationship_counts = df['relationship'].value_counts() # Count occurrences of each relationship status.
# Use a pleasant color palette for the bars.
colors = plt.cm.viridis(np.linspace(0, 1, len(relationship_counts)))
relationship_counts.plot(kind='bar', color=colors, edgecolor='black', ax=ax)
ax.set_title('B: Frequency of Each Relationship Status', fontsize=16, fontweight='bold')
ax.set_xlabel('Relationship Status', fontsize=12)
ax.set_ylabel('Number of Respondents', fontsize=12)
plt.xticks(rotation=45, ha='right') # Rotate x-axis labels for better readability.
fig.tight_layout()
plt.savefig('relationship_status.svg')
plt.close(fig)

print("Saved 'relationship_status.svg'")


# --- Plot C: Salary by Educational Level (Stacked Bar Chart) ---
# A stacked bar chart is effective here to compare the two income levels across different education categories.
# First, let's clean up the 'income' column to have consistent values.
df['income'] = df['income'].str.replace('.', '', regex=False)

# Group data by 'education' and 'income' and count the number of respondents in each group.
education_income = df.groupby(['education', 'income']).size().unstack(fill_value=0)

# Ensure the income columns are in a logical, consistent order for plotting.
if '<=50K' in education_income.columns and '>50K' in education_income.columns:
    education_income = education_income[['<=50K', '>50K']]

# To make the chart more informative, let's sort by the total number of respondents per education level.
education_income['total'] = education_income.sum(axis=1)
education_income = education_income.sort_values('total', ascending=False).drop('total', axis=1)

# Plotting the stacked bar chart.
fig, ax = plt.subplots(figsize=(12, 8))
# Use a specific, high-contrast color palette for the two income categories.
colors = ['#3498db', '#f39c12'] # Blue for <=50k, Orange for >50k
education_income.plot(kind='bar', stacked=True, color=colors, edgecolor='black', ax=ax)
ax.set_title('C: Respondent Salary by Educational Level', fontsize=16, fontweight='bold')
ax.set_xlabel('Educational Level', fontsize=12)
ax.set_ylabel('Number of Respondents', fontsize=12)
plt.xticks(rotation=45, ha='right')
ax.legend(title='Income')
fig.tight_layout()
plt.savefig('education_salary.svg')
plt.close(fig)

print("Saved 'education_salary.svg'")
print("\nAll plots have been generated and saved as SVG files.")

