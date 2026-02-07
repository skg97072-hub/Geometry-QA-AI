# Geometry-QA-AI  
### AI-Assisted Geometry Quality Assurance for Cartographic Data

## Problem
Cartographic generalization can introduce subtle geometric errors in vector data that are hard to detect visually and currently require manual quality assurance.

## Solution
This project is an AI-assisted geometry validation system that automatically detects abnormal road geometries using a hybrid intelligence approach:
1. Deterministic rule-based validation
2. Machine learning–based anomaly detection

The system focuses on **one specific error type**:
-- Abnormal road geometry caused by over-generalization.

**Training/future improvement Instructions**
To improve the system:
- Add more WKT files representing correct outputs.
- The anomaly model automatically updates its understanding of normal geometry.
- No manual labeling required.

**Scalability**
Each geometry is processed independently, allowing the system to scale to millions of road segments.


## Error Definition
A road is flagged as abnormal if it exhibits:
- Extreme turn angles
- Abnormally short line segments
- High curvature variance
These properties violate how real-world roads behave and indicate geometric corruption.

## Architecture

WKT Geometry Data
        ↓
Geometry Parser (Shapely)
        ↓
Feature Extraction Engine
        ↓
Rule Intelligence Engine  ←→  ML Anomaly Engine
        ↓
Decision Fusion Layer
        ↓
Error Report + Visualization

## Technology Stack
- Python
- Shapely (GIS geometry processing)
- NumPy / Pandas
- Scikit-learn (Isolation Forest)
- Matplotlib (Visualization)


## How to Run
```bash
pip install -r requirements.txt
cd src
python main.py
