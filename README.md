# Air Quality Index (AQI) Prediction & Health Risk Assessment

## Overview
This project focuses on analyzing air quality data to predict the Air Quality Index (AQI) and assess associated health risks. The project involves supervised learning, specifically treated as a multiple regression task to predict continuous values for multiple target variables.

## Goals
1. **AQI Prediction**: Predict the AQI based on concentrations of pollutants such as PM2.5, PM10, NO2, and SO2.
2. **Health Risk Assessment**: Analyze and assess health risks based on the predicted air quality data.

## Methodology
### Data Preprocessing
- **Missing Values**: Handling missing data, preferably by replacing with the mean.
- **Outliers**: Identifying and removing outliers (e.g., using IQR).
- **Normalization**: Feature extraction and normalization using Min-Max scaling.

### Modeling
The project aims to utilize Deep Learning techniques for prediction, including:
- Convolutional Neural Networks (CNN)
- Recurrent Neural Networks (RNN)
- Long Short-Term Memory (LSTM)

## Dataset
The dataset is located in the `Complete dataset and other files/` directory and includes air quality reports from various cities in Chhattisgarh, India:
- Bilaspur
- Durg
- Korba
- Raigarh
- Raipur

The data includes original reports (.doc, .xls) and converted Excel files in the `Converteed/` subdirectory. A `filter.py` script is available for data cleaning.

## File Structure
- `ML Checklist.txt`: High-level project checklist and problem framing.
- `Steps to complete.txt`: Detailed implementation steps.
- `Complete dataset and other files/`: Raw and processed data files.
