import numpy as np

study_hours = np.array([1, 2, 3, 4, 5])
scores = np.array([50, 55, 65, 70, 80])

print(f"Average study hour: {np.mean(study_hours):4}")
print(f"Average score: {np.mean(scores):9}")
print(f"Pearson Correlation Coefficient: {np.corrcoef(study_hours, scores)[0, 1]}")