import numpy as np
import matplotlib.pyplot as plt

study_hours = np.array([1, 2, 3, 4, 5])
scores = np.array([50, 55, 65, 70, 80])

plt.title("Study vs Score")
plt.scatter(study_hours, scores)
plt.show()