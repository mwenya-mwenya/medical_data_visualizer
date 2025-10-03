## Medical Data Visualizer

This project analyzes and visualizes medical data using Python. It generates two key visualizations—a **categorical bar plot** and a **correlation heat map**—to explore health indicators and their relationship to cardiovascular disease.

---

### Technologies Used

- **Python**
- **Pandas** – data manipulation
- **NumPy** – numerical operations
- **Matplotlib & Seaborn** – data visualization

---

### Dataset

The project expects a CSV file named `provide_CSV_to_read.csv` containing medical records with the following columns:

- `id`, `height`, `weight`, `ap_hi`, `ap_lo`, `cholesterol`, `gluc`, `smoke`, `alco`, `active`, `cardio`

---

### Visualizations

#### 1. **Categorical Plot (`catplot.png`)**
- Shows counts of health indicators (`cholesterol`, `gluc`, `smoke`, etc.) split by `cardio` status (0 or 1).
- Helps compare lifestyle and health factors between individuals with and without cardiovascular disease.

#### 2. **Heat Map (`heatmap.png`)**
- Displays correlations between numerical features (e.g. blood pressure, weight, height).
- Filters outliers and invalid entries before computing the correlation matrix.

---

### Data Preprocessing

- **BMI Calculation**: Adds an `overweight` column based on BMI > 25.
- **Normalization**: Converts `cholesterol` and `gluc` values to binary (0 = normal, 1 = elevated).
- **Filtering**: Removes outliers based on height and weight percentiles; ensures valid blood pressure readings.

---

### How to Run

1. Place your CSV file in the project directory and name it `provide_CSV_to_read.csv`.
2. Run the script:
   ```bash
   python medical_data_visualizer.py
   ```
3. Two image files will be generated:
   - `catplot.png`
   - `heatmap.png`

---


Let me know if you’d like help turning this into a GitHub README with badges, links, or a demo GIF—I’d be happy to help you polish it further.
