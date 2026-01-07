# Data Sources and Access

This project uses publicly available human behavioral datasets related to the Iowa Gambling Task (IGT).

## Primary Sources

The Iowa Gambling Task data can be obtained from the following legitimate sources:

1. **Open Behavioral Science Repositories**
   - OpenNeuro
   - OSF (Open Science Framework)
   - Cognitive and neuroscience lab repositories

2. **University Research Pages**
   - University of Iowa behavioral research archives
   - Supplementary data from peer-reviewed IGT studies

3. **Academic Publications**
   - Many IGT studies publish trial-level data as supplementary material

## Access Notes

- Some datasets require free academic accounts (OSF)
- Data is typically anonymized
- No personally identifiable information is included

## Expected File Formats

Common formats include:
- CSV (`.csv`)
- TSV (`.tsv`)
- Excel (`.xlsx`)

## Expected Structure (Typical)

Each row represents a single trial:

- subject_id
- trial_number
- deck_choice
- reward
- penalty
- net_outcome
- cumulative_score

Column names may vary across sources and will be standardized during preprocessing.

## Data Handling Policy

- Raw data will be placed in `data/raw/iowa_gambling_task`
- Raw data files are excluded from version control
- Processed datasets will be saved to `data/processed`
