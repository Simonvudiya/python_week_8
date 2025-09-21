# -*- coding: utf-8 -*-
"""Data visualisationipynb





!streamlit run app.py &>/dev/null&

!streamlit run app.py &>/dev/null&

from google.colab import files
import pandas as pd

# Upload the CSV file
uploaded = files.upload()

# Assuming the first file in the uploaded dictionary is the one we want to process
file_name = list(uploaded.keys())[0]
df = pd.read_csv(file_name)
display(df.head())

missing_values = df.isnull().sum()
print("Missing values per column:")
print(missing_values)

df['Added On'] = pd.to_datetime(df['Added On'])
df['Month_Year'] = df['Added On'].dt.to_period('M')

studies_over_time = df.groupby('Month_Year').size().reset_index(name='count')
studies_over_time['Month_Year'] = studies_over_time['Month_Year'].astype(str)

plt.figure(figsize=(12, 6))
sns.lineplot(x='Month_Year', y='count', data=studies_over_time)
plt.title('Number of Studies Added Over Time')
plt.xlabel('Month and Year')
plt.ylabel('Number of Studies')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(10, 6))
sns.countplot(y='Study Type', data=df, order=df['Study Type'].value_counts().index)
plt.title('Distribution of Study Types')
plt.xlabel('Count')
plt.ylabel('Study Type')
plt.show()

display(df.tail())

"""# Task
Build a simple interactive web application using the provided data.

## Set up a web framework

### Subtask:
Choose a Python web framework (like Flask or Streamlit) and set up the basic structure for the application.

**Reasoning**:
Install the Streamlit library to build the web application.
"""

# Commented out IPython magic to ensure Python compatibility.
# %pip install streamlit

"""**Reasoning**:
Create a new Python file for the Streamlit application and add the basic structure with necessary imports and initial text.


"""

# Commented out IPython magic to ensure Python compatibility.
# %%writefile app.py
# import streamlit as st
# import pandas as pd
# 
# st.title('COVID-19 Asymptomatic Transmission Study Analysis')
# 
# st.write("This application analyzes studies related to asymptomatic and incubation period transmission of COVID-19.")
# 
# # Assuming the dataframe 'df' is available from the previous steps
# # In a real Streamlit app, you would load the data here
# # For this example, we'll use the existing dataframe structure for demonstration
# # st.dataframe(df.head()) # Uncomment this to display the dataframe
#

"""## Load and process data

### Subtask:
Integrate the data loading and processing steps from the notebook into the web application.

**Reasoning**:
Edit the `app.py` file to include the data loading and processing steps, specifically reading the CSV and creating the 'Month_Year' column, to make the processed DataFrame available for the Streamlit application.
"""

# Commented out IPython magic to ensure Python compatibility.
# %%writefile app.py
# import streamlit as st
# import pandas as pd
# 
# st.title('COVID-19 Asymptomatic Transmission Study Analysis')
# 
# st.write("This application analyzes studies related to asymptomatic and incubation period transmission of COVID-19.")
# 
# # Load the data
# file_path = 'Can the virus be transmitted asymptomatically or during the incubation period_.csv'
# try:
#     df = pd.read_csv(file_path)
# 
#     # Data processing steps
#     df['Added On'] = pd.to_datetime(df['Added On'])
#     df['Month_Year'] = df['Added On'].dt.to_period('M')
#     df['Month_Year'] = df['Month_Year'].astype(str)
# 
#     st.write("Data loaded and processed successfully.")
#     # Optional: Display the first few rows to verify
#     # st.dataframe(df.head())
# 
# except FileNotFoundError:
#     st.error(f"Error: The file '{file_path}' was not found.")
# except Exception as e:
#     st.error(f"An error occurred during data processing: {e}")
#

"""## Integrate visualizations

### Subtask:
Embed the generated visualizations (study type distribution and studies over time) into the web application.

**Reasoning**:
Recreate the plots within the Streamlit app using the processed dataframes and display them.
"""

# Commented out IPython magic to ensure Python compatibility.
# %%writefile app.py
# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# 
# st.title('COVID-19 Asymptomatic Transmission Study Analysis')
# 
# st.write("This application analyzes studies related to asymptomatic and incubation period transmission of COVID-19.")
# 
# # Load the data
# file_path = 'Can the virus be transmitted asymptomatically or during the incubation period_.csv'
# try:
#     df = pd.read_csv(file_path)
# 
#     # Data processing steps
#     df['Added On'] = pd.to_datetime(df['Added On'])
#     df['Month_Year'] = df['Added On'].dt.to_period('M')
#     df['Month_Year'] = df['Month_Year'].astype(str)
# 
#     st.write("Data loaded and processed successfully.")
# 
#     # Plot 1: Number of Studies Added Over Time
#     st.subheader('Number of Studies Added Over Time')
#     studies_over_time = df.groupby('Month_Year').size().reset_index(name='count')
#     plt.figure(figsize=(12, 6))
#     sns.lineplot(x='Month_Year', y='count', data=studies_over_time)
#     plt.title('Number of Studies Added Over Time')
#     plt.xlabel('Month and Year')
#     plt.ylabel('Number of Studies')
#     plt.xticks(rotation=45)
#     plt.tight_layout()
#     st.pyplot(plt)
#     plt.close() # Close the figure to prevent it from displaying twice
# 
#     # Plot 2: Distribution of Study Types
#     st.subheader('Distribution of Study Types')
#     plt.figure(figsize=(10, 6))
#     sns.countplot(y='Study Type', data=df, order=df['Study Type'].value_counts().index)
#     plt.title('Distribution of Study Types')
#     plt.xlabel('Count')
#     plt.ylabel('Study Type')
#     st.pyplot(plt)
#     plt.close() # Close the figure
# 
# except FileNotFoundError:
#     st.error(f"Error: The file '{file_path}' was not found.")
# except Exception as e:
#     st.error(f"An error occurred during data processing or plotting: {e}")
#

"""## Add interactivity (optional)

### Subtask:
Implement interactive elements, such as filters or dropdowns, to allow users to explore the data.

**Reasoning**:
Implement the interactive elements in the Streamlit app, including a sidebar with a study type filter and update the plots to use the filtered data.
"""

# Commented out IPython magic to ensure Python compatibility.
# %%writefile app.py
# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# 
# st.title('COVID-19 Asymptomatic Transmission Study Analysis')
# 
# st.write("This application analyzes studies related to asymptomatic and incubation period transmission of COVID-19.")
# 
# # Load the data
# file_path = 'Can the virus be transmitted asymptomatically or during the incubation period_.csv'
# try:
#     df = pd.read_csv(file_path)
# 
#     # Data processing steps
#     df['Added On'] = pd.to_datetime(df['Added On'])
#     df['Month_Year'] = df['Added On'].dt.to_period('M')
#     df['Month_Year'] = df['Month_Year'].astype(str)
# 
#     st.write("Data loaded and processed successfully.")
# 
#     # Add a sidebar filter for Study Type
#     st.sidebar.header('Filter Data')
#     study_types = ['All Study Types'] + list(df['Study Type'].unique())
#     selected_study_type = st.sidebar.selectbox('Select Study Type', study_types)
# 
#     # Filter the DataFrame based on the selected study type
#     if selected_study_type == 'All Study Types':
#         filtered_df = df
#     else:
#         filtered_df = df[df['Study Type'] == selected_study_type]
# 
#     # Plot 1: Number of Studies Added Over Time (using filtered data)
#     st.subheader('Number of Studies Added Over Time')
#     studies_over_time = filtered_df.groupby('Month_Year').size().reset_index(name='count')
#     # Ensure all months are present for consistent plotting, even if count is 0
#     all_months = df['Month_Year'].unique()
#     studies_over_time = studies_over_time.set_index('Month_Year').reindex(all_months, fill_value=0).reset_index()
#     studies_over_time = studies_over_time.rename(columns={'index': 'Month_Year'})
# 
# 
#     plt.figure(figsize=(12, 6))
#     sns.lineplot(x='Month_Year', y='count', data=studies_over_time)
#     plt.title(f'Number of Studies Added Over Time ({selected_study_type})')
#     plt.xlabel('Month and Year')
#     plt.ylabel('Number of Studies')
#     plt.xticks(rotation=45)
#     plt.tight_layout()
#     st.pyplot(plt)
#     plt.close() # Close the figure to prevent it from displaying twice
# 
#     # Plot 2: Distribution of Study Types (using filtered data - will show only selected type or all)
#     st.subheader('Distribution of Study Types')
#     plt.figure(figsize=(10, 6))
#     if selected_study_type == 'All Study Types':
#         sns.countplot(y='Study Type', data=filtered_df, order=filtered_df['Study Type'].value_counts().index)
#     else:
#          # Create a dataframe with only the selected study type and its count
#         selected_count = filtered_df.shape[0]
#         plot_data = pd.DataFrame({'Study Type': [selected_study_type], 'Count': [selected_count]})
#         sns.barplot(x='Count', y='Study Type', data=plot_data)
# 
# 
#     plt.title(f'Distribution of Study Types ({selected_study_type})')
#     plt.xlabel('Count')
#     plt.ylabel('Study Type')
#     st.pyplot(plt)
#     plt.close() # Close the figure
# 
# except FileNotFoundError:
#     st.error(f"Error: The file '{file_path}' was not found.")
# except Exception as e:
#     st.error(f"An error occurred during data processing or plotting: {e}")
#

!streamlit run app.py

!pkill streamlit

!pkill streamlit

"""## Run the application

### Subtask:
Provide instructions on how to run the web application locally.

## Summary:

### Data Analysis Key Findings

*   The application successfully loads and processes the COVID-19 study data, converting the 'Added On' column to datetime objects and creating a 'Month\_Year' column.
*   Two visualizations were integrated: a line plot showing the number of studies added over time and a count plot displaying the distribution of study types.
*   An interactive sidebar filter was implemented allowing users to select a specific 'Study Type' or view 'All Study Types'. The visualizations dynamically update based on the selected filter.

### Insights or Next Steps

*   Consider adding more interactive filters (e.g., by country, publication status) to allow for deeper exploration of the data.
*   Implement additional visualizations or summary statistics to provide more insights into the filtered data.
"""