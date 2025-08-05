import pandas as pd

def clean_and_aggregate(df):
    df['start_date'] = pd.to_datetime(df['start_date'])
    df['end_date'] = pd.to_datetime(df['end_date'])

    results = {}

    
    steps = df[df['type'] == 'HKQuantityTypeIdentifierStepCount'].copy()
    if not steps.empty:
        steps['value'] = pd.to_numeric(steps['value'], errors='coerce')
        daily_steps = steps.groupby(steps['start_date'].dt.date)['value'].sum().reset_index()
        daily_steps.columns = ['date', 'total_steps']
        results['daily_steps'] = daily_steps

    
    hr = df[df['type'] == 'HKQuantityTypeIdentifierHeartRate'].copy()
    if not hr.empty:
        hr['value'] = pd.to_numeric(hr['value'], errors='coerce')
        daily_hr = hr.groupby(hr['start_date'].dt.date)['value'].mean().reset_index()
        daily_hr.columns = ['date', 'avg_heart_rate']
        results['daily_heart_rate'] = daily_hr

    
    sleep = df[df['type'] == 'HKCategoryTypeIdentifierSleepAnalysis'].copy()
    if not sleep.empty:
        sleep['duration'] = (sleep['end_date'] - sleep['start_date']).dt.total_seconds() / 3600
        daily_sleep = sleep.groupby(sleep['start_date'].dt.date)['duration'].sum().reset_index()
        daily_sleep.columns = ['date', 'total_sleep_hours']
        results['daily_sleep'] = daily_sleep

    
    calories = df[df['type'] == 'HKQuantityTypeIdentifierActiveEnergyBurned'].copy()
    if not calories.empty:
        calories['value'] = pd.to_numeric(calories['value'], errors='coerce')
        daily_cal = calories.groupby(calories['start_date'].dt.date)['value'].sum().reset_index()
        daily_cal.columns = ['date', 'active_calories_burned']
        results['daily_calories'] = daily_cal

    return results
