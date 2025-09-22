import pandas as pd

df = pd.read_csv('C:/Users/sarthak/Desktop/Task1_ MedicalAppointmentNoShows/Medical_AppointmentNoShows.csv')

print("Missing values per column:\n", df.isnull().sum())

df['Age'] = df['Age'].fillna(df['Age'].mean())

df['Gender'] = df['Gender'].fillna('UNKNOWN')
df['No-show'] = df['No-show'].fillna('UNKNOWN')

df = df.drop_duplicates()

df['Gender'] = df['Gender'].str.upper().str.strip()      
df['No-show'] = df['No-show'].str.upper().str.strip()    

df['ScheduledDay'] = pd.to_datetime(df['ScheduledDay'])
df['AppointmentDay'] = pd.to_datetime(df['AppointmentDay'])

df.rename(columns=lambda x: x.strip().lower().replace(' ', '_'), inplace=True)

df['age'] = df['age'].astype(int)  
df['patientid'] = pd.to_numeric(df['patientid'], errors='coerce')
df = df.dropna(subset=['patientid'])
df['patientid'] = df['patientid'].astype(int)

df.to_csv('C:/Users/sarthak/Desktop/cleaned_Medical_AppointmentNoShows.csv', index=False)

print("Data cleaning complete! Cleaned dataset saved.")
