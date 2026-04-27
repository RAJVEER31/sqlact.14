import matplotlib.pyplot as plt
# Sample data for time and velocity
time = [0, 1, 2, 3, 4, 5]  # Time in seconds
velocity = [5, 7, 2, 3, 15, 30]  # Velocity in m/s
# Create a line graph
plt.plot(time, velocity, marker='o')
# Add labels and title
plt.xlabel('Time (seconds)')
plt.ylabel('Velocity (m/s)')
plt.title('Time-Velocity Line Graph')
# Show the graph
plt.grid()
plt.show()
