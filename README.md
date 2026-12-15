# Sales Prediction Using Linear Regression

A Python machine learning project that explores the relationship between advertising expenditure and product sales, then uses a **Linear Regression** model to predict sales.

The project works with three advertising channels — **TV, Radio, and Newspaper** — and includes data exploration, model training, evaluation, and visualizations.

---

## Project Overview

The goal of this project is to build a regression model that estimates sales from advertising data.

The Python script:

1. Loads the advertising dataset from `Advertising.csv`.
2. Displays sample records and basic dataset information.
3. Produces a statistical summary and removes duplicate records.
4. Prepares the input features and target variable for modelling.
5. Splits the data into training and testing sets.
6. Trains a Linear Regression model.
7. Evaluates the model using regression metrics, including MAE, MSE, and R².
8. Visualizes actual versus predicted sales and the advertising-channel impact values calculated by the script.

## Project Structure

```text
CodeAlpha_SalesPrediction/
│
├── Task 4.py
├── Advertising.csv
├── README.md
│
└── images/
    ├── actual-vs-predicted-sales.webp
    └── advertising-impact-on-sales.webp
```

> Keep `Advertising.csv` in the same folder as `Task 4.py`. The script reads the dataset using the relative path `Advertising.csv`.

## Tools and Libraries

- **Python** — programming language
- **Pandas** — loading and exploring tabular data
- **NumPy** — numerical operations
- **Matplotlib** — plotting and visualization
- **Seaborn** — statistical visualization
- **Scikit-learn** — train/test splitting, Linear Regression, and model evaluation

## Dataset

The project uses `Advertising.csv`. The script expects the dataset to contain advertising-spend input columns and a `Sales` target column. The advertising channels shown in the project output are:

- TV
- Radio
- Newspaper

Make sure the CSV file is present in the project directory before running the script. The filename must match exactly, including capitalization.

## Model and Evaluation

The project uses **Linear Regression** to model the relationship between advertising inputs and sales.

In the run shown in the supplied terminal screenshot, the model reported:

| Evaluation item | Reported result |
|---|---:|
| R² score | **0.899438024100912** |

An R² score describes how much of the variation in the target values is explained by the model on the evaluation data. This score is specific to the run shown; it may differ if the train/test split or code settings change.

The project also imports Mean Absolute Error (MAE) and Mean Squared Error (MSE) from Scikit-learn for model evaluation.

## Visualizations

### 1. Actual vs. Predicted Sales

This scatter plot compares the actual sales values with the values predicted by the Linear Regression model. Points closer to a diagonal actual-equals-predicted line would indicate closer predictions.

![Actual vs. Predicted Sales](images/actual-vs-predicted-sales.webp)

### 2. Impact of Advertising on Sales

This bar chart displays the channel impact values produced by the project script. In the shown run, Radio has the largest displayed value, followed by TV and Newspaper.

![Impact of Advertising on Sales](images/advertising-impact-on-sales.webp)

## Installation

Install Python, then install the required libraries from a terminal:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

## How to Run

1. Clone or download this repository.
2. Check that `Task 4.py` and `Advertising.csv` are in the same folder.
3. Open a terminal in the project directory.
4. Run the script:

```bash
python "Task 4.py"
```

The script will print dataset and model information in the terminal and display the generated plots.

## Important Notes

- The CSV file is required to run the script.
- Do not rename `Advertising.csv` unless you also update the filename in `Task 4.py`.
- The graph images in the `images/` folder are the visual outputs supplied with this project.
- The reported R² score is from the run shown in the project screenshot and is not a guarantee of performance on other data.

---

## Author

**CodeAlpha Sales Prediction Project**

