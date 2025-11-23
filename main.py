import pandas as pd
import numpy as np
from scipy.stats import skew, kurtosis
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# Generate synthetic data
np.random.seed(42)
n_samples = 100

data = {
    'latitude': np.random.uniform(34, 42, n_samples),  # Latitude (example range)
    'longitude': np.random.uniform(-118, -71, n_samples),  # Longitude (example range)
    'avg_price_last_year': np.random.normal(250000, 50000, n_samples),  # Avg house price last year
    'price_std_last_year': np.random.normal(20000, 5000, n_samples),  # Std dev of house prices last year
    'price_skew_last_year': np.random.normal(0.5, 0.3, n_samples),  # Skewness of house prices last year
    'price_kurtosis_last_year': np.random.normal(3, 1, n_samples),  # Kurtosis of house prices last year
    'population_density': np.random.randint(100, 5000, n_samples),  # Population density
    'crime_rate': np.random.uniform(0.01, 0.1, n_samples),  # Crime rate
    'volatility': np.random.uniform(0.05, 0.2, n_samples) # Target variable: Price volatility
}

df = pd.DataFrame(data)

# Feature Engineering (example)
df['lat_lon'] = df['latitude'] * df['longitude']
df['price_cv'] = df['price_std_last_year'] / df['avg_price_last_year']

# Define features (X) and target (y)
X = df[['latitude', 'longitude', 'avg_price_last_year', 'price_std_last_year',
        'price_skew_last_year', 'price_kurtosis_last_year', 'population_density',
        'crime_rate', 'lat_lon', 'price_cv']]
y = df['volatility']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Random Forest Regressor model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"Mean Squared Error: {mse}")
print(f"R-squared: {r2}")

# Visualize predictions vs actual values
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Volatility")
plt.ylabel("Predicted Volatility")
plt.title("Actual vs Predicted Volatility")
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'k--', lw=2) # Diagonal line
plt.show()

# Feature Importance
feature_importances = model.feature_importances_
feature_names = X.columns
importance_df = pd.DataFrame({'Feature': feature_names, 'Importance': feature_importances})
importance_df = importance_df.sort_values('Importance', ascending=False)

print("\nFeature Importances:")
print(importance_df)

sns.barplot(x='Importance', y='Feature', data=importance_df)
plt.title('Feature Importances')
plt.show()