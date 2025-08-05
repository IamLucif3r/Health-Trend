import streamlit as st

def plot_metric(df, col_name, ylabel, title):
    if not df.empty:
        st.subheader(title)
        st.line_chart(df.set_index('date')[col_name])
    else:
        st.info(f"No data to display for {title}")

def plot_all(metrics):
    plot_metric(metrics.get('daily_steps', pd.DataFrame()), 'total_steps', "Steps", "Daily Steps Trend")
    plot_metric(metrics.get('daily_heart_rate', pd.DataFrame()), 'avg_heart_rate', "BPM", "Average Daily Heart Rate")
    plot_metric(metrics.get('daily_sleep', pd.DataFrame()), 'total_sleep_hours', "Hours", "Nightly Sleep Duration")
    plot_metric(metrics.get('daily_calories', pd.DataFrame()), 'active_calories_burned', "kcal", "Daily Active Calories Burned")
