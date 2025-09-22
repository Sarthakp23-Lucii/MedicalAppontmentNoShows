# Medical Appointment No Shows - Data Cleaning

# Task
Clean and preprocess the Medical Appointment No Shows dataset using Python (Pandas).

# Steps Performed
- Removed duplicate rows
- Cleaned PatientId (handled invalid IDs and scientific notation)
- Standardized text columns (Gender, No-show)
- Converted date columns to datetime
- Renamed columns to lowercase with underscores
- Checked and fixed data types (age as int)
- Removed negative ages

# Files
- `clean_noshow_data.py` → Python cleaning script
- `Medical_AppointmentNoShows.csv` → Original dataset
- `cleaned_Medical_AppointmentNoShows.csv` → Cleaned dataset
