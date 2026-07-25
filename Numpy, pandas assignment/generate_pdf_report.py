import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fpdf import FPDF
import os

BASE = os.path.dirname(os.path.abspath(__file__))

df = pd.read_csv(os.path.join(BASE, 'StudentsPerformance.csv'))

math_arr = df['math score'].to_numpy()
reading_arr = df['reading score'].to_numpy()
writing_arr = df['writing score'].to_numpy()
df['Average Score'] = np.mean([math_arr, reading_arr, writing_arr], axis=0)

class PDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, 'Student Performance Analysis Report', align='R', new_x='LMARGIN', new_y='NEXT')
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', align='C')

    def section_title(self, title):
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(44, 62, 80)
        self.set_fill_color(236, 240, 241)
        self.cell(0, 10, title, new_x='LMARGIN', new_y='NEXT', fill=True)
        self.ln(3)

    def sub_title(self, title):
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(52, 73, 94)
        self.cell(0, 8, title, new_x='LMARGIN', new_y='NEXT')
        self.ln(1)

    def body_text(self, text):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def add_table(self, headers, data, col_widths=None):
        if col_widths is None:
            col_widths = [190 / len(headers)] * len(headers)
        self.set_font('Helvetica', 'B', 9)
        self.set_fill_color(52, 73, 94)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 7, str(h), border=1, fill=True, align='C')
        self.ln()
        self.set_font('Helvetica', '', 9)
        self.set_text_color(0, 0, 0)
        fill = False
        for row in data:
            if self.get_y() > 265:
                self.add_page()
                self.set_font('Helvetica', 'B', 9)
                self.set_fill_color(52, 73, 94)
                self.set_text_color(255, 255, 255)
                for i, h in enumerate(headers):
                    self.cell(col_widths[i], 7, str(h), border=1, fill=True, align='C')
                self.ln()
                self.set_font('Helvetica', '', 9)
                self.set_text_color(0, 0, 0)
                fill = False
            if fill:
                self.set_fill_color(245, 245, 245)
            else:
                self.set_fill_color(255, 255, 255)
            for i, val in enumerate(row):
                self.cell(col_widths[i], 6, str(val), border=1, fill=True, align='C')
            self.ln()
            fill = not fill
        self.ln(3)


pdf = PDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=20)

# ── TITLE PAGE ──
pdf.add_page()
pdf.ln(50)
pdf.set_font('Helvetica', 'B', 28)
pdf.set_text_color(44, 62, 80)
pdf.cell(0, 15, 'Student Performance Analysis', align='C', new_x='LMARGIN', new_y='NEXT')
pdf.set_font('Helvetica', '', 16)
pdf.set_text_color(52, 152, 219)
pdf.cell(0, 10, 'Using NumPy, Pandas, and Matplotlib', align='C', new_x='LMARGIN', new_y='NEXT')
pdf.ln(10)
pdf.set_draw_color(52, 152, 219)
pdf.line(60, pdf.get_y(), 150, pdf.get_y())
pdf.ln(15)
pdf.set_font('Helvetica', '', 12)
pdf.set_text_color(100, 100, 100)
pdf.cell(0, 8, 'Dataset: Students Performance (Kaggle)', align='C', new_x='LMARGIN', new_y='NEXT')
pdf.cell(0, 8, f'Total Students: {len(df)}', align='C', new_x='LMARGIN', new_y='NEXT')
pdf.cell(0, 8, 'Generated with Python', align='C', new_x='LMARGIN', new_y='NEXT')

# ── PART A ──
pdf.add_page()
pdf.section_title('Part A - Loading and Exploring Data')

pdf.sub_title('1. First 5 Rows')
show_cols = list(df.columns[:8])
data = df[show_cols].head().values.tolist()
data = [[str(v) for v in row] for row in data]
pdf.add_table(show_cols, data, [28, 20, 36, 18, 32, 20, 20, 20])

pdf.sub_title('2. Last 5 Rows')
data = df[show_cols].tail().values.tolist()
data = [[str(v) for v in row] for row in data]
pdf.add_table(show_cols, data, [28, 20, 36, 18, 32, 20, 20, 20])

pdf.sub_title('3. Dataset Dimensions')
pdf.body_text(f'Number of rows: {df.shape[0]}\nNumber of columns: {df.shape[1]}')

pdf.sub_title('4. Column Names')
for col in df.columns:
    pdf.body_text(f'  - {col}')

pdf.sub_title('5. Data Types')
dtypes_data = [[col, str(df[col].dtype)] for col in df.columns]
pdf.add_table(['Column', 'Data Type'], dtypes_data, [100, 90])

# ── PART B ──
pdf.add_page()
pdf.section_title('Part B - Data Cleaning')

pdf.sub_title('1. Missing Values Check')
missing = df.isnull().sum()
total_missing = missing.sum()
pdf.body_text(f'Total missing values: {total_missing}')
missing_data = [[col, str(val)] for col, val in missing.items()]
pdf.add_table(['Column', 'Missing Count'], missing_data, [100, 90])

pdf.sub_title('2. Duplicate Rows')
pdf.body_text(f'Rows before removing duplicates: {len(df)}')
df.drop_duplicates(inplace=True)
pdf.body_text(f'Rows after removing duplicates: {len(df)}')

pdf.sub_title('3. Verification')
pdf.body_text(f'Missing values: {df.isnull().sum().sum()}')
pdf.body_text(f'Duplicate rows: {df.duplicated().sum()}')
pdf.body_text('Dataset is clean and ready for analysis.')

# ── PART C ──
pdf.add_page()
pdf.section_title('Part C - NumPy Analysis')

pdf.sub_title('NumPy Arrays Created')
pdf.body_text(f'math score array shape: {math_arr.shape}')
pdf.body_text(f'reading score array shape: {reading_arr.shape}')
pdf.body_text(f'writing score array shape: {writing_arr.shape}')

pdf.sub_title('Statistical Summary')
stats_headers = ['Statistic', 'Math', 'Reading', 'Writing']
stats_data = [
    ['Mean', f'{np.mean(math_arr):.2f}', f'{np.mean(reading_arr):.2f}', f'{np.mean(writing_arr):.2f}'],
    ['Median', f'{np.median(math_arr):.2f}', f'{np.median(reading_arr):.2f}', f'{np.median(writing_arr):.2f}'],
    ['Maximum', str(np.max(math_arr)), str(np.max(reading_arr)), str(np.max(writing_arr))],
    ['Minimum', str(np.min(math_arr)), str(np.min(reading_arr)), str(np.min(writing_arr))],
    ['Std Deviation', f'{np.std(math_arr):.2f}', f'{np.std(reading_arr):.2f}', f'{np.std(writing_arr):.2f}'],
]
pdf.add_table(stats_headers, stats_data, [40, 50, 50, 50])

pdf.sub_title('Average Score Column')
pdf.body_text('A new column "Average Score" was created using np.mean() across all three subject scores for each student.')

# ── PART D ──
pdf.add_page()
pdf.section_title('Part D - Data Analysis with Pandas')

pdf.sub_title('1. Student with Highest Average Score')
top_idx = df['Average Score'].idxmax()
top = df.loc[top_idx]
pdf.body_text(
    f'Index: {top_idx}\n'
    f'Gender: {top["gender"]}\n'
    f'Race/Ethnicity: {top["race/ethnicity"]}\n'
    f'Parental Education: {top["parental level of education"]}\n'
    f'Math: {top["math score"]}, Reading: {top["reading score"]}, Writing: {top["writing score"]}\n'
    f'Average Score: {top["Average Score"]:.2f}'
)

pdf.sub_title('2. Subject with Highest Average Marks')
sa = {'Math': df['math score'].mean(), 'Reading': df['reading score'].mean(), 'Writing': df['writing score'].mean()}
best = max(sa, key=sa.get)
pdf.body_text(f'Math: {sa["Math"]:.2f}\nReading: {sa["Reading"]:.2f}\nWriting: {sa["Writing"]:.2f}\nHighest: {best} ({sa[best]:.2f})')

pdf.sub_title('3. Students Scoring Above 90 in Mathematics')
above90 = df[df['math score'] > 90].shape[0]
pdf.body_text(f'Number of students: {above90}')

pdf.sub_title('4. Average Score by Gender')
ga = df.groupby('gender')[['math score', 'reading score', 'writing score', 'Average Score']].mean()
ga_data = [[g, f'{r["math score"]:.2f}', f'{r["reading score"]:.2f}', f'{r["writing score"]:.2f}', f'{r["Average Score"]:.2f}'] for g, r in ga.iterrows()]
pdf.add_table(['Gender', 'Math', 'Reading', 'Writing', 'Average'], ga_data, [30, 40, 40, 40, 40])

pdf.sub_title('5. Average Score by Parental Level of Education')
pa = df.groupby('parental level of education')[['math score', 'reading score', 'writing score', 'Average Score']].mean()
pa_data = [[g, f'{r["math score"]:.2f}', f'{r["reading score"]:.2f}', f'{r["writing score"]:.2f}', f'{r["Average Score"]:.2f}'] for g, r in pa.iterrows()]
pdf.add_table(['Parental Education', 'Math', 'Reading', 'Writing', 'Average'], pa_data, [45, 35, 35, 35, 35])

pdf.sub_title('6. Lunch Type Comparison')
la = df.groupby('lunch')[['math score', 'reading score', 'writing score', 'Average Score']].mean()
la_data = [[g, f'{r["math score"]:.2f}', f'{r["reading score"]:.2f}', f'{r["writing score"]:.2f}', f'{r["Average Score"]:.2f}'] for g, r in la.iterrows()]
pdf.add_table(['Lunch Type', 'Math', 'Reading', 'Writing', 'Average'], la_data, [35, 38, 38, 38, 38])
best_lunch = la['Average Score'].idxmax()
pdf.body_text(f'Higher average marks: "{best_lunch}" lunch type ({la["Average Score"].max():.2f})')

pdf.sub_title('7. Test Preparation Course Comparison')
tp = df.groupby('test preparation course')[['math score', 'reading score', 'writing score', 'Average Score']].mean()
tp_data = [[g, f'{r["math score"]:.2f}', f'{r["reading score"]:.2f}', f'{r["writing score"]:.2f}', f'{r["Average Score"]:.2f}'] for g, r in tp.iterrows()]
pdf.add_table(['Test Prep', 'Math', 'Reading', 'Writing', 'Average'], tp_data, [35, 38, 38, 38, 38])
pdf.body_text(f'Completed test prep scored higher: {tp.loc["completed", "Average Score"]:.2f} vs {tp.loc["none", "Average Score"]:.2f}')

# ── PART E ──
pdf.add_page()
pdf.section_title('Part E - Visualization')

def save_and_add(fig, fname, w=170):
    path = os.path.join(BASE, fname)
    fig.savefig(path, dpi=150, bbox_inches='tight')
    plt.close(fig)
    if pdf.get_y() + 90 > 270:
        pdf.add_page()
    pdf.image(path, x=20, w=w)
    pdf.ln(5)

pdf.sub_title('1. Histogram - Distribution of Math Scores')
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(df['math score'], bins=20, color='steelblue', edgecolor='black', alpha=0.7)
ax.set_title('Distribution of Math Scores', fontsize=16, fontweight='bold')
ax.set_xlabel('Math Score', fontsize=12)
ax.set_ylabel('Frequency', fontsize=12)
ax.axvline(df['math score'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["math score"].mean():.1f}')
ax.legend(fontsize=11)
ax.grid(axis='y', alpha=0.3)
save_and_add(fig, 'histogram_math_scores.png')

pdf.sub_title('2. Bar Chart - Average Score by Subject')
fig, ax = plt.subplots(figsize=(8, 6))
subjects = ['Math', 'Reading', 'Writing']
averages = [df['math score'].mean(), df['reading score'].mean(), df['writing score'].mean()]
colors = ['#e74c3c', '#3498db', '#2ecc71']
bars = ax.bar(subjects, averages, color=colors, edgecolor='black', width=0.5)
for bar, avg in zip(bars, averages):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, f'{avg:.1f}', ha='center', va='bottom', fontsize=12, fontweight='bold')
ax.set_title('Average Score by Subject', fontsize=16, fontweight='bold')
ax.set_xlabel('Subject', fontsize=12)
ax.set_ylabel('Average Score', fontsize=12)
ax.set_ylim(0, max(averages) + 10)
ax.grid(axis='y', alpha=0.3)
save_and_add(fig, 'bar_chart_avg_scores.png')

if pdf.get_y() > 120:
    pdf.add_page()

pdf.sub_title('3. Scatter Plot - Reading Score vs Writing Score')
fig, ax = plt.subplots(figsize=(10, 7))
ax.scatter(df['reading score'], df['writing score'], alpha=0.5, c='purple', edgecolors='black', s=40)
ax.set_title('Reading Score vs Writing Score', fontsize=16, fontweight='bold')
ax.set_xlabel('Reading Score', fontsize=12)
ax.set_ylabel('Writing Score', fontsize=12)
z = np.polyfit(df['reading score'], df['writing score'], 1)
p = np.poly1d(z)
x_line = np.linspace(df['reading score'].min(), df['reading score'].max(), 100)
ax.plot(x_line, p(x_line), 'r--', linewidth=2, label=f'Trend (slope={z[0]:.2f})')
ax.legend(fontsize=11)
ax.grid(alpha=0.3)
save_and_add(fig, 'scatter_reading_vs_writing.png')

pdf.add_page()
pdf.sub_title('4. Pie Chart - Distribution of Students by Gender')
fig, ax = plt.subplots(figsize=(8, 8))
gc = df['gender'].value_counts()
ax.pie(gc, labels=gc.index, autopct='%1.1f%%', colors=['#ff6b6b', '#4ecdc4'], startangle=90, explode=[0.03, 0.03], textprops={'fontsize': 14})
ax.set_title('Distribution of Students by Gender', fontsize=16, fontweight='bold')
save_and_add(fig, 'pie_chart_gender.png', w=120)

pdf.sub_title('5. Line Plot - Average Score of Every Student (Sorted)')
fig, ax = plt.subplots(figsize=(12, 6))
sorted_avg = df['Average Score'].sort_values().reset_index(drop=True)
ax.plot(sorted_avg, color='teal', linewidth=1.5)
ax.set_title('Average Score of Every Student (Sorted Lowest to Highest)', fontsize=16, fontweight='bold')
ax.set_xlabel('Student Rank', fontsize=12)
ax.set_ylabel('Average Score', fontsize=12)
ax.axhline(sorted_avg.mean(), color='red', linestyle='--', linewidth=1.5, label=f'Mean: {sorted_avg.mean():.1f}')
ax.legend(fontsize=11)
ax.grid(alpha=0.3)
save_and_add(fig, 'line_plot_sorted_avg.png')

# ── PART F ──
pdf.add_page()
pdf.section_title('Part F - Interpretation')

pdf.sub_title('1. Which subject appears easiest for students?')
pdf.body_text(
    'Reading has the highest average marks among all three subjects (approximately 69.17), followed closely by '
    'writing (approximately 68.05), and math has the lowest average (approximately 66.09). This suggests that reading '
    'appears to be the easiest subject for students overall, while math tends to be the most challenging. The higher '
    'standard deviation in math scores also indicates greater variability in student performance.'
)

pdf.sub_title('2. Does test preparation improve performance?')
pdf.body_text(
    'Yes, students who completed the test preparation course scored consistently higher across all three subjects '
    'compared to those who did not. On average, students who completed test prep scored approximately 7.63 points '
    'higher overall (72.67 vs 65.04). This indicates that test preparation has a significant positive impact on '
    'student performance, with improvements seen across math, reading, and writing scores.'
)

pdf.sub_title('3. Which visualization provided the most useful insight?')
pdf.body_text(
    'The scatter plot of Reading Score vs Writing Score provided the most useful insight because it clearly shows '
    'a strong positive correlation between the two subjects. The tight clustering around the trend line suggests '
    'that students who perform well in reading also tend to perform well in writing, indicating these skills are '
    'closely related. This visualization makes it easy to identify patterns and outliers in the data.'
)

pdf.sub_title('4. Suggest one improvement schools could make based on the data')
pdf.body_text(
    'Based on the data, schools should implement mandatory test preparation programs for all students. The data '
    'clearly shows that students who completed the test preparation course performed significantly better than those '
    'who did not. Additionally, since math scores are consistently the lowest across all demographics (mean 66.09 vs '
    '69.17 for reading), schools should allocate more resources to math tutoring and support programs, particularly '
    'for students from lower parental education backgrounds who tend to score lower overall.'
)

output_path = os.path.join(BASE, 'Student_Performance_Report.pdf')
pdf.output(output_path)
print(f'PDF report saved to: {output_path}')
