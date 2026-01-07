# Column Mapping: Human Bandit Dataset

This document maps the original dataset columns to a standardized schema
used throughout the project.

## Standardized Schema

The project uses the following canonical column names:

- subject_id : unique participant identifier
- trial      : trial index within a subject
- arm        : chosen option (bandit arm)
- reward     : observed reward outcome

## Original Dataset Columns

Based on initial inspection of the human bandit dataset:

- The first column represents the participant identifier
- One column represents the trial number
- One column represents the chosen arm/action
- One column represents the reward received

Exact column names may vary depending on the dataset source.

## Mapping Strategy

During preprocessing, original columns will be mapped to the standardized schema
using an explicit column map defined in code.

This ensures:
- Reproducibility
- Dataset-agnostic modeling
- Clear separation between raw data and processed data

No raw data files are modified during this process.
