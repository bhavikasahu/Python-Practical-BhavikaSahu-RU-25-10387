# Name: Bhavika Sahu | Roll No: RU-25-10387 | Unit: 4 | Question: 4.3
# NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(42)  # Reproducible sample values
values = np.random.randint(100, 501, size=120)
matrix = values.reshape(30, 4)  # 30 days and 4 stores/cities
weekly_view = matrix.reshape(3, 10, 4)  # Three 10-day blocks

print("30-day matrix (30 x 4):\n", matrix)
print("\nThree-block view (3 x 10 x 4):\n", weekly_view)
print("\nRow-wise totals:", np.sum(matrix, axis=1))
print("Row-wise means:", np.round(np.mean(matrix, axis=1), 2))
print("Column-wise totals:", np.sum(matrix, axis=0))
print("Column-wise means:", np.round(np.mean(matrix, axis=0), 2))
print("Column-wise standard deviation:", np.round(np.std(matrix, axis=0), 2))
print("Highest-value store index for each day:", np.argmax(matrix, axis=1))
print("First 10 days of Store 1:", matrix[:10, 0])
print("Second 10-day block:", weekly_view[1])

threshold = np.percentile(matrix, 90)
outliers = matrix[matrix > threshold]
print("90th percentile threshold:", threshold)
print("Values above 90th percentile:", outliers)

# Broadcasting: calculate each store's percentage share of its daily total.
row_totals = matrix.sum(axis=1, keepdims=True)
percentage_share = np.divide(matrix, row_totals, out=np.zeros_like(matrix, dtype=float), where=row_totals != 0) * 100
print("\nPercentage share matrix (broadcasting):\n", np.round(percentage_share, 2))

# Demonstrate invalid-value replacement using each column's median.
data_with_invalid = matrix.astype(float)
data_with_invalid[0, 0] = np.nan
data_with_invalid[5, 2] = np.nan
column_medians = np.nanmedian(data_with_invalid, axis=0)
rows, cols = np.where(np.isnan(data_with_invalid))
data_with_invalid[rows, cols] = column_medians[cols]
print("\nColumn medians used:", column_medians)
print("Invalid values replaced; first six rows:\n", data_with_invalid[:6])
