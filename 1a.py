import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from openpyxl import load_workbook
from openpyxl.drawing.image import Image as ExcelImage
import os

# === Step 1: Create student data ===
data = {
    "StudentID": [101, 102, 103, 104, 105, 106, 107],
    "Name": ["Alice", "Bob", "Charlie", "David", "Emma", "Frank", "Grace"],
    "Math": [95, 72, 88, 55, 80, 99, 68],
    "Physics": [89, 65, 91, 62, 77, 95, 72],
    "Chemistry": [92, 70, 85, 58, 79, 97, 74],
    "Biology": [88, 60, 90, 61, 83, 96, 70]
}

df_students = pd.DataFrame(data)

# === Step 2: Compute Total, Average, Grade ===
subjects = ["Math", "Physics", "Chemistry", "Biology"]
scores = df_students[subjects].values

df_students['Total'] = np.sum(scores, axis=1)
df_students['Average'] = np.mean(scores, axis=1)

conditions = [
    df_students['Average'] >= 90,
    (df_students['Average'] >= 75) & (df_students['Average'] < 90),
    (df_students['Average'] >= 60) & (df_students['Average'] < 75),
    df_students['Average'] < 60
]
grades = ['A', 'B', 'C', 'F']
df_students['Grade'] = np.select(conditions, grades, default='F')

# === Step 3: Prepare Summary Data ===
summary_df = df_students[['StudentID', 'Name', 'Total', 'Average', 'Grade']]

# === Step 4: Top 3 Performers per Subject ===
top_performers = []
for subject in subjects:
    top3 = df_students.nlargest(3, subject)[['StudentID', 'Name', subject]].copy()
    top3['Subject'] = subject
    top_performers.append(top3)

top_df = pd.concat(top_performers, ignore_index=True)

# === Step 5: Create Bar Chart for Subject Averages ===
subject_averages = df_students[subjects].mean()

plt.figure(figsize=(8,6))
subject_averages.plot(kind='bar', color='lightblue', edgecolor='black')
plt.title("Average Marks per Subject")
plt.ylabel("Marks")
plt.xticks(rotation=0)
plt.tight_layout()

chart_file = "chart.png"
plt.savefig(chart_file)
plt.close()

# === Step 6: Write to Excel ===
output_file = "results.xlsx"

with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    # Sheet 1: Original student data
    df_students[["StudentID", "Name"] + subjects].to_excel(writer, sheet_name="Student Data", index=False)

    # Sheet 2: Results
    summary_df.to_excel(writer, sheet_name="Results", index=False, startrow=0)

    # Append Top Performers below the summary
    startrow = len(summary_df) + 3  # Leave 2 blank rows between summary and top performers
    top_df.to_excel(writer, sheet_name="Results", index=False, startrow=startrow)

# === Step 7: Insert chart into 'Results' sheet ===
wb = load_workbook(output_file)
results_sheet = wb["Results"]

img = ExcelImage(chart_file)
img.anchor = f"G2"  # Position near the top-right
results_sheet.add_image(img)

# Save workbook again
wb.save(output_file)

# === Step 8: Clean up chart image ===
os.remove(chart_file)

print("✅ 'results.xlsx' created with Student Data and Results (summary + top performers + chart) in one workbook.")
