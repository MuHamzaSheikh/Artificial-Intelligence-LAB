import matplotlib.pyplot as plt

# Data
feature1 = [12, 11, 8, 6, 9, 6, 10]
feature2 = [4, 5, 1, 4, 3, 6, 2]

# Create scatter plot
plt.figure(figsize=(7, 5))
plt.scatter(feature1, feature2, color='blue', edgecolor='black', s=100)

# Labels and title
plt.title('Feature 1 vs Feature 2')
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')

# Grid for better readability
plt.grid(True, linestyle='--', alpha=0.6)

# Show the plot
plt.show()
