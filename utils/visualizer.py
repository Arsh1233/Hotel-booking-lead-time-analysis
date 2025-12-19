import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

# Common layout settings for all charts
CHART_LAYOUT = {
    'plot_bgcolor': 'white',
    'paper_bgcolor': 'white',
    'font': {
        'family': 'Inter, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif',
        'size': 14,
        'color': '#000000'
    },
    'title': {
        'font': {
            'size': 22,
            'color': '#000000',
            'family': 'Inter, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif'
        },
        'x': 0.5,
        'xanchor': 'center'
    },
    'xaxis': {
        'title': {
            'font': {'size': 15, 'color': '#000000'}
        },
        'tickfont': {'size': 13, 'color': '#000000'},
        'gridcolor': '#e5e7eb',
        'showgrid': True
    },
    'yaxis': {
        'title': {
            'font': {'size': 15, 'color': '#000000'}
        },
        'tickfont': {'size': 13, 'color': '#000000'},
        'gridcolor': '#e5e7eb',
        'showgrid': True
    }
}

def set_plot_style():
    """Set consistent plot style"""
    plt.style.use('seaborn-v0_8-darkgrid')
    sns.set_palette("husl")

def create_lead_time_histogram(df):
    """Create histogram of lead time distribution"""
    fig, ax = plt.subplots(figsize=(10, 6))
    n, bins, patches = ax.hist(df['lead_time'], bins=50, edgecolor='black', alpha=0.7, color='skyblue')
    ax.axvline(df['lead_time'].mean(), color='red', linestyle='--', linewidth=2,
                label=f'Mean: {df["lead_time"].mean():.1f} days')
    ax.axvline(df['lead_time'].median(), color='green', linestyle='--', linewidth=2,
                label=f'Median: {df["lead_time"].median():.1f} days')
    ax.set_xlabel('Lead Time (Days)', fontsize=14, fontweight='bold')
    ax.set_ylabel('Frequency', fontsize=14, fontweight='bold')
    ax.set_title('Distribution of Booking Lead Times', fontsize=16, fontweight='bold')
    ax.legend(fontsize=12)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    return fig

def create_interactive_lead_time_chart(df):
    """Create interactive lead time distribution using Plotly"""
    fig = px.histogram(df, x='lead_time', nbins=50,
                      title='<b>Distribution of Booking Lead Times</b>',
                      labels={'lead_time': 'Lead Time (Days)', 'count': 'Number of Bookings'},
                      color_discrete_sequence=['#667eea'])
    
    # Add mean and median lines
    mean_val = df['lead_time'].mean()
    median_val = df['lead_time'].median()
    
    fig.add_vline(x=mean_val, line_dash="dash", line_color="#e53e3e", line_width=3,
                  annotation_text=f"<b>Mean: {mean_val:.1f} days</b>", 
                  annotation_position="top right",
                  annotation_font=dict(size=13, color='#000000'))
    
    fig.add_vline(x=median_val, line_dash="dash", line_color="#38a169", line_width=3,
                  annotation_text=f"<b>Median: {median_val:.1f} days</b>", 
                  annotation_position="top left",
                  annotation_font=dict(size=13, color='#000000'))
    
    fig.update_layout(**CHART_LAYOUT, height=500)
    fig.update_xaxes(title_text='<b>Lead Time (Days)</b>')
    fig.update_yaxes(title_text='<b>Number of Bookings</b>')
    
    return fig

def create_booking_category_chart(df):
    """Create interactive booking category distribution"""
    category_counts = df['booking_category'].value_counts().reset_index()
    category_counts.columns = ['Booking Category', 'Count']
    
    fig = px.bar(category_counts, x='Booking Category', y='Count',
                title='<b>Bookings by Lead Time Category</b>',
                color='Booking Category',
                color_discrete_sequence=px.colors.qualitative.Bold)
    
    fig.update_layout(**CHART_LAYOUT, height=400, showlegend=False)
    fig.update_xaxes(title_text='<b>Booking Category</b>', tickangle=45)
    fig.update_yaxes(title_text='<b>Number of Bookings</b>')
    
    return fig

def create_room_type_analysis(df):
    """Create room type analysis chart"""
    room_type_stats = df.groupby('room_type')['lead_time'].agg(['mean', 'std']).sort_values('mean')
    room_type_stats = room_type_stats.reset_index()
    
    fig = px.bar(room_type_stats, x='room_type', y='mean',
                error_y='std',
                title='<b>Average Lead Time by Room Type</b>',
                labels={'mean': 'Average Lead Time (Days)', 'room_type': 'Room Type'},
                color='room_type',
                color_discrete_sequence=px.colors.qualitative.Vivid)
    
    fig.update_layout(**CHART_LAYOUT, height=400, showlegend=False)
    fig.update_xaxes(title_text='<b>Room Type</b>')
    fig.update_yaxes(title_text='<b>Average Lead Time (Days)</b>')
    
    return fig

def create_seasonal_analysis(df):
    """Create seasonal analysis chart"""
    seasonal_data = df.groupby('season')['lead_time'].mean().reset_index()
    
    fig = px.bar(seasonal_data, x='season', y='lead_time',
                title='<b>Average Lead Time by Season</b>',
                labels={'lead_time': 'Average Lead Time (Days)', 'season': 'Season'},
                color='season',
                color_discrete_sequence=px.colors.qualitative.Set3)
    
    fig.update_layout(**CHART_LAYOUT, height=400, showlegend=False)
    fig.update_xaxes(title_text='<b>Season</b>')
    fig.update_yaxes(title_text='<b>Average Lead Time (Days)</b>')
    
    return fig

def create_channel_analysis(df):
    """Create booking channel analysis chart"""
    channel_data = df.groupby('booking_channel')['lead_time'].mean().sort_values().reset_index()
    
    fig = px.bar(channel_data, x='lead_time', y='booking_channel',
                title='<b>Average Lead Time by Booking Channel</b>',
                labels={'lead_time': 'Average Lead Time (Days)', 'booking_channel': 'Booking Channel'},
                color='booking_channel',
                color_discrete_sequence=px.colors.qualitative.Prism,
                orientation='h')
    
    fig.update_layout(**CHART_LAYOUT, height=400, showlegend=False)
    fig.update_xaxes(title_text='<b>Average Lead Time (Days)</b>')
    fig.update_yaxes(title_text='<b>Booking Channel</b>')
    
    return fig

def create_cumulative_distribution(df):
    """Create cumulative distribution function chart"""
    sorted_lead = np.sort(df['lead_time'])
    cdf = np.arange(1, len(sorted_lead) + 1) / len(sorted_lead)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=sorted_lead,
        y=cdf,
        mode='lines',
        line=dict(color='#667eea', width=4),
        name='CDF'
    ))
    
    # Add percentiles
    percentiles = [25, 50, 75, 90]
    for p in percentiles:
        value = np.percentile(df['lead_time'], p)
        fig.add_vline(x=value, line_dash="dash", line_color="#718096", line_width=2,
                     annotation_text=f"<b>{p}% = {value:.0f} days</b>",
                     annotation_font=dict(size=12, color='#000000'))
    
    fig.update_layout(**CHART_LAYOUT, height=400)
    fig.update_layout(title='<b>Cumulative Distribution Function</b>')
    fig.update_xaxes(title_text='<b>Lead Time (Days)</b>')
    fig.update_yaxes(title_text='<b>Cumulative Probability</b>')
    
    return fig

def create_dashboard_summary(df, insights):
    """Create comprehensive dashboard with multiple charts"""
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('<b>Lead Time Distribution</b>', '<b>Booking Categories</b>',
                       '<b>Room Type Analysis</b>', '<b>Seasonal Analysis</b>'),
        vertical_spacing=0.15,
        horizontal_spacing=0.15
    )
    
    # 1. Lead Time Histogram (static for subplot)
    fig.add_trace(
        go.Histogram(x=df['lead_time'], nbinsx=50, name='Lead Time',
                    marker_color='#667eea'),
        row=1, col=1
    )
    
    # Add mean and median lines
    fig.add_vline(x=df['lead_time'].mean(), line_dash="dash", line_color="#e53e3e", 
                  line_width=2, row=1, col=1)
    fig.add_vline(x=df['lead_time'].median(), line_dash="dash", line_color="#38a169", 
                  line_width=2, row=1, col=1)
    
    # 2. Booking Categories
    category_counts = df['booking_category'].value_counts()
    fig.add_trace(
        go.Bar(x=category_counts.index, y=category_counts.values,
              name='Bookings', marker_color='#764ba2'),
        row=1, col=2
    )
    
    # 3. Room Type Analysis
    room_type_stats = df.groupby('room_type')['lead_time'].mean().sort_values()
    fig.add_trace(
        go.Bar(x=room_type_stats.index, y=room_type_stats.values,
              name='Avg Lead Time', marker_color='#f093fb'),
        row=2, col=1
    )
    
    # 4. Seasonal Analysis
    seasonal_data = df.groupby('season')['lead_time'].mean()
    fig.add_trace(
        go.Bar(x=seasonal_data.index, y=seasonal_data.values,
              name='Season', marker_color='#4facfe'),
        row=2, col=2
    )
    
    # Update layout with bold fonts
    fig.update_layout(
        height=700,
        showlegend=False,
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(
            family='Inter, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif',
            size=13,
            color='#000000'
        )
    )
    
    # Update subplot titles to be bold
    for annotation in fig['layout']['annotations']:
        annotation['font'] = dict(size=15, color='#000000')
    
    # Update axes
    fig.update_xaxes(tickangle=45, row=1, col=2, tickfont=dict(size=11, color='#000000'))
    fig.update_xaxes(tickangle=0, row=2, col=1, tickfont=dict(size=11, color='#000000'))
    fig.update_xaxes(tickangle=0, row=2, col=2, tickfont=dict(size=11, color='#000000'))
    fig.update_xaxes(gridcolor='#e5e7eb', showgrid=True)
    fig.update_yaxes(gridcolor='#e5e7eb', showgrid=True, tickfont=dict(size=11, color='#000000'))
    
    return fig
