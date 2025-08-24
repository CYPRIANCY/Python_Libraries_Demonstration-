# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import requests
import json

print("=== Python Libraries Demonstration ===\n")

# Task 1: NumPy array operations
print("1. NumPy Array Operations:")
print("-" * 30)

# Create NumPy array from 1 to 10
numbers = np.arange(1, 11)
print(f"NumPy array: {numbers}")

# Calculate the mean
mean_value = np.mean(numbers)
print(f"Mean of the array: {mean_value}")

# Additional NumPy operations for demonstration
print(f"Sum: {np.sum(numbers)}")
print(f"Standard deviation: {np.std(numbers):.2f}")
print(f"Maximum value: {np.max(numbers)}")
print(f"Minimum value: {np.min(numbers)}")
print()

# Task 2: Pandas DataFrame operations
print("2. Pandas DataFrame Operations:")
print("-" * 35)

# Create a sample dataset
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'Age': [25, 30, 35, 28, 32],
    'Salary': [50000, 60000, 70000, 55000, 65000],
    'Department': ['IT', 'HR', 'Finance', 'IT', 'Marketing']
}

# Load into pandas DataFrame
df = pd.DataFrame(data)
print("Sample DataFrame:")
print(df)
print()

# Display summary statistics
print("Summary Statistics:")
print(df.describe())
print()

print("Data Types:")
print(df.dtypes)
print()

print("Department Value Counts:")
print(df['Department'].value_counts())
print()

# Task 3: API request using requests
print("3. API Data Fetching:")
print("-" * 25)

try:
    # Fetch data from JSONPlaceholder API (a free testing API)
    response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
    
    if response.status_code == 200:
        post_data = response.json()
        print("Successfully fetched data from API!")
        print(f"Post Title: {post_data['title']}")
        print(f"Post Body: {post_data['body'][:100]}...")  # First 100 characters
        print(f"User ID: {post_data['userId']}")
    else:
        print(f"Failed to fetch data. Status code: {response.status_code}")
        
except requests.exceptions.RequestException as e:
    print(f"Error making API request: {e}")

print()

# Task 4: Matplotlib visualization
print("4. Data Visualization:")
print("-" * 25)

# Create sample data for plotting
x_values = list(range(1, 11))
y_values = [x**2 for x in x_values]  # Square of each number

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(x_values, y_values, marker='o', linestyle='-', linewidth=2, markersize=8)
plt.title('Simple Line Graph: Square of Numbers', fontsize=16)
plt.xlabel('Numbers', fontsize=12)
plt.ylabel('Squares', fontsize=12)
plt.grid(True, alpha=0.3)
plt.xticks(x_values)

# Add some styling
plt.tight_layout()

# Save the plot
plt.savefig('line_graph.png', dpi=300, bbox_inches='tight')
print("Line graph created and saved as 'line_graph.png'")

# Display plot information
print(f"X values: {x_values}")
print(f"Y values (squares): {y_values}")

# Show the plot (this will display in environments that support it)
plt.show()

print("\n=== All tasks completed successfully! ===")

# Bonus: Create a more complex visualization using the DataFrame
plt.figure(figsize=(10, 6))
plt.bar(df['Name'], df['Salary'], color=['skyblue', 'lightgreen', 'lightcoral', 'gold', 'plum'])
plt.title('Employee Salaries by Name', fontsize=16)
plt.xlabel('Employee Name', fontsize=12)
plt.ylabel('Salary ($)', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('salary_chart.png', dpi=300, bbox_inches='tight')
print("Bonus: Salary bar chart created and saved as 'salary_chart.png'")
plt.show()
