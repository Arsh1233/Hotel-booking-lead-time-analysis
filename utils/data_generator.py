import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_sample_data(num_records=1000):
    """Generate sample hotel booking data"""
    np.random.seed(42)

    # Generate dates for the next year
    end_date = datetime.now() + timedelta(days=365)
    date_range = pd.date_range(datetime.now(), end_date, freq='D')

    # Ensure booking_date is a Pandas Series of Timestamps
    booking_dates_series = pd.Series(np.random.choice(date_range, num_records))

    # Generate lead times as a Series of Timedeltas
    lead_times_days = np.random.randint(1, 365, num_records)
    lead_times_series = pd.to_timedelta(lead_times_days, unit='D')

    # Calculate check_in_date using vectorized operations
    check_in_dates_series = booking_dates_series + lead_times_series

    # Generate stay durations as a Series of Timedeltas
    stay_durations_days = np.random.randint(1, 14, num_records)
    stay_durations_series = pd.to_timedelta(stay_durations_days, unit='D')

    # Calculate check_out_date using vectorized operations
    check_out_dates_series = check_in_dates_series + stay_durations_series

    data = {
        'booking_id': range(1, num_records + 1),
        'customer_id': np.random.randint(1000, 9999, num_records),
        'booking_date': booking_dates_series,
        'check_in_date': check_in_dates_series,
        'check_out_date': check_out_dates_series,
        'room_type': np.random.choice(['Standard', 'Deluxe', 'Suite', 'Executive'], 
                                      num_records, p=[0.5, 0.3, 0.15, 0.05]),
        'guests': np.random.randint(1, 5, num_records),
        'total_price': np.random.uniform(80, 500, num_records).round(2),
        'booking_channel': np.random.choice(['Website', 'Mobile App', 'OTA', 'Phone', 'Walk-in'],
                                          num_records, p=[0.4, 0.3, 0.2, 0.05, 0.05]),
        'is_canceled': np.random.choice([0, 1], num_records, p=[0.85, 0.15])
    }

    df = pd.DataFrame(data)
    return df