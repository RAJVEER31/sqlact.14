#solve (y=2x+1 & y=2x^2+2) these two equations using Line Chart
import matplotlib.pyplot as plt
import numpy as np
# Define the range of x values
x = np.linspace(-10, 10, 400)
# Define the two equations
y1 = 2 * x + 1
y2 = 2 * x**2 + 2
# Create a line graph for both equations
plt.plot(x, y1, label='y = 2x + 1')
plt.plot(x, y2, label='y = 2x^2 + 2')
# Add labels and title
plt.xlabel('x')
plt.ylabel('y')
plt.title('Graph of the Equations')
plt.axhline(0, color='black', lw=0.5, ls='--')
plt.axvline(0, color='black', lw=0.5, ls='--')
plt.grid()
plt.legend()
# Show the graph
plt.show()