import matplotlib.pyplot as plt

# Data
quarters = ['Q1', 'Q2', 'Q3', 'Q4']
profit = [15, 22, 18, 30]

# Create line chart with square markers ('s')
plt.plot(quarters, profit, marker='s', linestyle='-', color='green', markersize=8)

# Add title, axis labels, and grid lines
plt.title('Quarterly Profit of the Company')
plt.xlabel('Quarter')
plt.ylabel('Profit (₹ Lakhs)')
plt.grid(True, linestyle='--', alpha=0.7)

# Display the chart
plt.show()