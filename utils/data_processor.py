import pandas as pd
import numpy as np

def preprocess_data(df):
    """Clean and prepare the data for analysis"""
    
    # Convert to datetime
    df['booking_date'] = pd.to_datetime(df['booking_date'])
    df['check_in_date'] = pd.to_datetime(df['check_in_date'])
    df['check_out_date'] = pd.to_datetime(df['check_out_date'])
    
    # Calculate lead time (days between booking and check-in)
    df['lead_time'] = (df['check_in_date'] - df['booking_date']).dt.days
    
    # Calculate stay duration
    df['stay_duration'] = (df['check_out_date'] - df['check_in_date']).dt.days
    
    # Extract date components for analysis
    df['booking_month'] = df['booking_date'].dt.month
    df['booking_day_of_week'] = df['booking_date'].dt.day_name()
    df['check_in_month'] = df['check_in_date'].dt.month
    df['check_in_day_of_week'] = df['check_in_date'].dt.day_name()
    
    # Create season categories
    seasons = {
        1: 'Winter', 2: 'Winter', 3: 'Spring', 4: 'Spring', 5: 'Spring',
        6: 'Summer', 7: 'Summer', 8: 'Summer', 9: 'Autumn', 10: 'Autumn',
        11: 'Autumn', 12: 'Winter'
    }
    df['season'] = df['check_in_month'].map(seasons)
    
    # Create booking categories based on lead time
    conditions = [
        (df['lead_time'] <= 7),
        (df['lead_time'] > 7) & (df['lead_time'] <= 30),
        (df['lead_time'] > 30) & (df['lead_time'] <= 90),
        (df['lead_time'] > 90)
    ]
    categories = ['Last-minute (≤7 days)', 'Short-term (8-30 days)',
                  'Medium-term (31-90 days)', 'Long-term (>90 days)']
    df['booking_category'] = np.select(conditions, categories, default='Unknown')
    
    # Remove invalid data (lead time < 0 or unreasonably high)
    df = df[(df['lead_time'] >= 0) & (df['lead_time'] <= 365)]
    
    return df

def calculate_descriptive_stats(df):
    """Calculate descriptive statistics for lead time"""
    
    stats = {
        'Mean Lead Time': df['lead_time'].mean(),
        'Median Lead Time': df['lead_time'].median(),
        'Mode Lead Time': df['lead_time'].mode()[0],
        'Min Lead Time': df['lead_time'].min(),
        'Max Lead Time': df['lead_time'].max(),
        'Std Deviation': df['lead_time'].std(),
        'Variance': df['lead_time'].var(),
        '25th Percentile': df['lead_time'].quantile(0.25),
        '50th Percentile (Median)': df['lead_time'].quantile(0.50),
        '75th Percentile': df['lead_time'].quantile(0.75),
        '90th Percentile': df['lead_time'].quantile(0.90),
        '95th Percentile': df['lead_time'].quantile(0.95)
    }
    
    # Create DataFrame for better display
    stats_df = pd.DataFrame(list(stats.items()), columns=['Metric', 'Value'])
    stats_df['Value'] = stats_df['Value'].round(2)
    
    return stats_df

def advanced_analysis(df):
    """Perform advanced lead time analysis"""
    
    analysis_results = {}
    
    # 1. Lead Time by Season
    season_stats = df.groupby('season')['lead_time'].agg(['mean', 'median', 'count']).round(1)
    season_stats['percentage'] = (season_stats['count'] / season_stats['count'].sum() * 100).round(1)
    analysis_results['season_stats'] = season_stats
    
    # 2. Lead Time by Booking Channel
    channel_stats = df.groupby('booking_channel')['lead_time'].agg(['mean', 'median', 'count']).round(1)
    channel_stats = channel_stats.sort_values('mean', ascending=False)
    analysis_results['channel_stats'] = channel_stats
    
    # 3. Monthly Trends
    monthly_stats = df.groupby('check_in_month')['lead_time'].mean().round(1)
    analysis_results['monthly_stats'] = monthly_stats
    
    # 4. Correlation Analysis
    numeric_cols = ['lead_time', 'total_price', 'guests', 'stay_duration']
    correlation = df[numeric_cols].corr().round(3)
    analysis_results['correlation'] = correlation
    
    # 5. Lead Time vs Cancellation
    cancellation_stats = df.groupby('is_canceled')['lead_time'].agg(['mean', 'median', 'count'])
    cancellation_stats['percentage'] = (cancellation_stats['count'] / len(df) * 100).round(1)
    analysis_results['cancellation_stats'] = cancellation_stats
    
    return analysis_results

def generate_demand_insights(df):
    """Generate business insights for demand prediction"""
    
    median_lt = df['lead_time'].median()
    mean_lt = df['lead_time'].mean()
    q25 = df['lead_time'].quantile(0.25)
    q75 = df['lead_time'].quantile(0.75)
    
    # Calculate booking windows for different segments
    segments = {
        'Last-minute': df[df['lead_time'] <= 7],
        'Short-term': df[(df['lead_time'] > 7) & (df['lead_time'] <= 30)],
        'Medium-term': df[(df['lead_time'] > 30) & (df['lead_time'] <= 90)],
        'Long-term': df[df['lead_time'] > 90]
    }
    
    insights = {
        'median_lt': median_lt,
        'mean_lt': mean_lt,
        'q25': q25,
        'q75': q75,
        'segments': segments
    }
    
    return insights