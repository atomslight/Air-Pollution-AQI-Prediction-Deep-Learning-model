# Air Quality Index (AQI) Prediction and Health Risk Assessment

## Description
This project aims to predict the Air Quality Index (AQI) and assess associated health risks. The problem is framed as a supervised learning task, specifically a multiple regression task, where the goal is to predict continuous values in real-time for multiple targets.

## Objectives
1.  **AQI Prediction:** Predict AQI based on concentrations of pollutants such as:
    *   Particulate Matter (PM2.5 and PM10)
    *   Nitrogen Dioxide (NO2)
    *   Sulphur Dioxide (SO2)
2.  **Health Risk Assessment:** Assess the health risks associated with the predicted AQI values.

## Methodology

### Data Preprocessing
*   **Missing Values:** Remove missing values or replace them with the mean (replacing is preferred to retain data).
*   **Outliers:** Detect and remove outliers using the Interquartile Range (IQR) method.

### Feature Extraction and Normalization
*   **Scaling:** Use Min-Max scaling to normalize feature values to a range of 0 to 1 or -1 to +1.

### Modeling
The project checklist suggests using deep learning techniques for the regression task, including but not limited to:
*   Convolutional Neural Networks (CNN)
*   Recurrent Neural Networks (RNN)
*   Long Short-Term Memory (LSTM)

## File Structure
*   **`ML Checklist.txt`**: Contains the project checklist, problem framing, and suggested models.
*   **`Steps to complete.txt`**: Outlines the steps for data preprocessing and feature extraction.
*   **`Complete dataset and other files/`**: A directory containing the dataset (in formats like `.doc`, `.xls`, `.docx`) and other related files such as reports and synopses.
