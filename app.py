import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt

# Import custom modules
from utils.data_generator import generate_sample_data
from utils.data_processor import preprocess_data, calculate_descriptive_stats, advanced_analysis, generate_demand_insights
from utils.visualizer import (
    create_interactive_lead_time_chart,
    create_booking_category_chart,
    create_room_type_analysis,
    create_seasonal_analysis,
    create_channel_analysis,
    create_cumulative_distribution,
    create_dashboard_summary
)

# Page configuration
st.set_page_config(
    page_title="Hotel Booking Lead Time Analysis",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
def load_css():
    st.markdown("""
    <style>
    /* Global Styles - White Mode */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }
    
    /* Force white background everywhere */
    .main, .block-container, [data-testid="stAppViewContainer"] {
        background-color: #ffffff !important;
        padding: 2rem;
    }
    
    [data-testid="stHeader"] {
        background-color: #ffffff !important;
    }
    
    /* Headers - Black text */
    h1, h2, h3, h4, h5, h6 {
        font-weight: 700 !important;
        color: #000000 !important;
        letter-spacing: -0.02em;
    }
    
    h1 {
        font-size: 2.5rem !important;
        font-weight: 800 !important;
        margin-bottom: 0.5rem !important;
        color: #000000 !important;
    }
    
    h2 {
        font-size: 1.875rem !important;
        font-weight: 700 !important;
        margin-top: 1.5rem !important;
        color: #000000 !important;
    }
    
    h3 {
        font-size: 1.5rem !important;
        font-weight: 700 !important;
        color: #000000 !important;
    }
    
    /* Paragraph and Text - Black */
    p, span, div, label {
        font-weight: 500 !important;
        color: #000000 !important;
        line-height: 1.6;
    }
    
    /* Tabs - White background with black text */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background-color: #ffffff;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #f8f9fa;
        border-radius: 8px 8px 0px 0px;
        padding: 12px 24px;
        font-weight: 600 !important;
        font-size: 0.95rem;
        color: #000000 !important;
        border: 2px solid #d1d5db;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #e5e7eb;
        border-color: #667eea;
        color: #000000 !important;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #667eea !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        border: 2px solid #667eea;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
    }
    
    /* Metrics - Black text */
    [data-testid="stMetricValue"] {
        font-size: 1.75rem !important;
        font-weight: 800 !important;
        color: #000000 !important;
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 0.95rem !important;
        font-weight: 700 !important;
        color: #000000 !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    [data-testid="stMetricDelta"] {
        font-weight: 600 !important;
        color: #000000 !important;
    }
    
    /* Metric Cards - White background with black text */
    .metric-card {
        background-color: #ffffff;
        border: 2px solid #667eea;
        border-radius: 12px;
        padding: 24px;
        color: #000000;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }
    
    .metric-card h3, .metric-card h4 {
        color: #000000 !important;
        font-weight: 700 !important;
    }
    
    /* Insight Boxes - White with black text */
    .insight-box {
        background-color: #ffffff;
        border-left: 5px solid #667eea;
        padding: 20px;
        border-radius: 8px;
        margin: 12px 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        border: 1px solid #e5e7eb;
    }
    
    .insight-box h4 {
        font-weight: 700 !important;
        color: #000000 !important;
        margin-bottom: 12px !important;
        font-size: 1.1rem !important;
    }
    
    .insight-box p {
        font-weight: 500 !important;
        color: #000000 !important;
        margin: 8px 0 !important;
        line-height: 1.7;
    }
    
    /* Buttons - Purple with white text */
    .stButton > button {
        font-weight: 700 !important;
        border-radius: 8px;
        padding: 0.6rem 1.2rem;
        transition: all 0.3s ease;
        border: none;
        font-size: 0.95rem;
        color: #ffffff !important;
        background-color: #667eea !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4);
        color: #ffffff !important;
        background-color: #5568d3 !important;
    }
    
    /* Dataframes - White with black text */
    .dataframe {
        font-weight: 500 !important;
        border-radius: 8px;
        overflow: hidden;
        background-color: #ffffff !important;
    }
    
    .dataframe th {
        font-weight: 700 !important;
        background-color: #f3f4f6 !important;
        color: #000000 !important;
        padding: 12px !important;
        font-size: 0.9rem !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        border-bottom: 2px solid #667eea !important;
    }
    
    .dataframe td {
        font-weight: 500 !important;
        padding: 10px !important;
        color: #000000 !important;
        background-color: #ffffff !important;
    }
    
    /* Sidebar - White background */
    [data-testid="stSidebar"] {
        background-color: #ffffff !important;
        border-right: 2px solid #e5e7eb;
    }
    
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        font-weight: 700 !important;
        color: #000000 !important;
    }
    
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span {
        color: #000000 !important;
    }
    
    /* Expander - Black text */
    .streamlit-expanderHeader {
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        color: #000000 !important;
        background-color: #f9fafb !important;
    }
    
    /* Progress bars */
    .stProgress > div > div {
        background-color: #667eea;
    }
    
    /* Info/Warning/Success boxes */
    .stAlert {
        font-weight: 600 !important;
        border-radius: 8px;
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #d1d5db;
    }
    
    /* Plotly Charts - Clean white backgrounds */
    .js-plotly-plot {
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        background-color: #ffffff !important;
        padding: 10px;
        border: 1px solid #e5e7eb;
    }
    
    /* Radio buttons and checkboxes - Black text */
    .stRadio label, .stCheckbox label {
        font-weight: 600 !important;
        color: #000000 !important;
    }
    
    /* Multiselect - Black text */
    .stMultiSelect label {
        font-weight: 700 !important;
        color: #000000 !important;
    }
    
    /* Slider - Black text */
    .stSlider label {
        font-weight: 700 !important;
        color: #000000 !important;
    }
    
    /* File uploader - Black text */
    .stFileUploader label {
        font-weight: 700 !important;
        color: #000000 !important;
    }
    
    /* Text input - Black text */
    .stTextInput label {
        font-weight: 700 !important;
        color: #000000 !important;
    }
    
    /* Select box - Black text */
    .stSelectbox label {
        font-weight: 700 !important;
        color: #000000 !important;
    }
    
    /* All text elements */
    .element-container, .stMarkdown {
        color: #000000 !important;
    }
    
    /* Caption text */
    .caption {
        color: #4b5563 !important;
        font-weight: 500 !important;
    }
    </style>
    """, unsafe_allow_html=True)

load_css()

# Initialize session state
if 'df' not in st.session_state:
    st.session_state.df = None
if 'processed' not in st.session_state:
    st.session_state.processed = False
if 'stats' not in st.session_state:
    st.session_state.stats = None
if 'insights' not in st.session_state:
    st.session_state.insights = None

# Sidebar
with st.sidebar:
    st.title("🏨 Hotel Analytics")
    st.markdown("---")
    
    st.header("Data Configuration")
    
    # Data source selection
    data_source = st.radio(
        "Select Data Source:",
        ["Generate Sample Data", "Upload CSV File"]
    )
    
    if data_source == "Generate Sample Data":
        num_records = st.slider(
            "Number of Records:",
            min_value=500,
            max_value=10000,
            value=1500,
            step=500
        )
        
        if st.button("🚀 Generate Data", width='stretch'):
            with st.spinner("Generating sample data..."):
                st.session_state.df = generate_sample_data(num_records)
                st.session_state.processed = False
                st.success(f"✅ Generated {num_records} sample records!")
    
    else:  # Upload CSV File
        uploaded_file = st.file_uploader(
            "Upload your hotel booking data (CSV):",
            type=['csv']
        )
        
        if uploaded_file is not None:
            if st.button("📂 Load Data", width='stretch'):
                with st.spinner("Loading data..."):
                    st.session_state.df = pd.read_csv(uploaded_file)
                    st.session_state.processed = False
                    st.success("✅ Data loaded successfully!")
    
    st.markdown("---")
    
    # Analysis options
    st.header("Analysis Options")
    
    if st.session_state.df is not None:
        if st.button("🔧 Process Data", width='stretch', 
                    disabled=st.session_state.processed):
            with st.spinner("Processing data..."):
                st.session_state.df = preprocess_data(st.session_state.df)
                st.session_state.processed = True
                st.session_state.stats = calculate_descriptive_stats(st.session_state.df)
                st.session_state.advanced_stats = advanced_analysis(st.session_state.df)
                st.session_state.insights = generate_demand_insights(st.session_state.df)
                st.success("✅ Data processed successfully!")
    
    st.markdown("---")
    
    # Export options
    st.header("Export Results")
    if st.session_state.df is not None and st.session_state.processed:
        if st.button("📊 Export to CSV", width='stretch'):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            st.session_state.df.to_csv(f'hotel_analysis_{timestamp}.csv', index=False)
            st.success("✅ Data exported successfully!")
    
    st.markdown("---")
    st.caption("© 2024 Hotel Analytics Dashboard")

# Main content
st.title("🏨 Hotel Booking Lead Time Analysis")
st.markdown("Analyze booking patterns and predict demand based on advance booking behavior")

# Display status
if st.session_state.df is None:
    st.info("👈 Please generate or upload data from the sidebar to get started!")
else:
    if not st.session_state.processed:
        st.warning("⚠️ Data loaded but not processed. Click 'Process Data' in the sidebar.")
    
    # Display dataset info
    with st.expander("📋 Dataset Overview", expanded=False):
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Records", f"{len(st.session_state.df):,}")
        with col2:
            st.metric("Columns", f"{len(st.session_state.df.columns)}")
        with col3:
            st.metric("Data Types", f"{len(st.session_state.df.dtypes.unique())}")
        with col4:
            st.metric("Missing Values", f"{st.session_state.df.isnull().sum().sum()}")
        
        st.dataframe(st.session_state.df.head(10), width='stretch')
    
    if st.session_state.processed:
        # Create tabs for different analyses
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📈 Overview", 
            "📊 Descriptive Stats", 
            "🔍 Advanced Analysis", 
            "🎯 Business Insights",
            "📱 Dashboard"
        ])
        
        with tab1:  # Overview Tab
            st.header("Lead Time Distribution Analysis")
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Interactive histogram
                fig = create_interactive_lead_time_chart(st.session_state.df)
                st.plotly_chart(fig, width='stretch', key="overview_lead_time_chart")
            
            with col2:
                # Key metrics
                st.subheader("Key Metrics")
                
                metrics_data = {
                    "Average Lead Time": f"{st.session_state.df['lead_time'].mean():.1f} days",
                    "Median Lead Time": f"{st.session_state.df['lead_time'].median():.1f} days",
                    "Most Common": f"{st.session_state.df['lead_time'].mode()[0]} days",
                    "Std Deviation": f"{st.session_state.df['lead_time'].std():.1f} days"
                }
                
                for metric, value in metrics_data.items():
                    st.metric(metric, value)
                
                # Booking categories
                st.subheader("Booking Categories")
                category_counts = st.session_state.df['booking_category'].value_counts()
                for category, count in category_counts.items():
                    percentage = (count / len(st.session_state.df)) * 100
                    st.progress(int(percentage/100), 
                               text=f"{category}: {count:,} ({percentage:.1f}%)")
            
            # Cumulative distribution
            st.subheader("Cumulative Distribution")
            fig_cdf = create_cumulative_distribution(st.session_state.df)
            st.plotly_chart(fig_cdf, width='stretch', key="cumulative_distribution_chart")
        
        with tab2:  # Descriptive Stats Tab
            st.header("Descriptive Statistics")
            
            if st.session_state.stats is not None:
                # Display statistics table
                st.dataframe(st.session_state.stats, width='stretch')
                
                # Visual representation of statistics
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Percentile Analysis")
                    percentiles = [25, 50, 75, 90, 95]
                    percentile_values = [st.session_state.df['lead_time'].quantile(p/100) for p in percentiles]
                    
                    fig_percentiles = go.Figure(data=[
                        go.Bar(x=[f"{p}%" for p in percentiles], 
                              y=percentile_values,
                              marker_color=px.colors.sequential.Viridis)
                    ])
                    
                    fig_percentiles.update_layout(
                        title="Lead Time Percentiles",
                        xaxis_title="Percentile",
                        yaxis_title="Lead Time (Days)",
                        plot_bgcolor='white',
                        height=400
                    )
                    st.plotly_chart(fig_percentiles, width='stretch', key="percentiles_chart")
                
                with col2:
                    st.subheader("Distribution Statistics")
                    
                    stats_summary = {
                        'Mean': st.session_state.df['lead_time'].mean(),
                        'Median': st.session_state.df['lead_time'].median(),
                        'Mode': st.session_state.df['lead_time'].mode()[0],
                        'Range': st.session_state.df['lead_time'].max() - st.session_state.df['lead_time'].min()
                    }
                    
                    fig_stats = go.Figure(data=[
                        go.Indicator(
                            mode="number+delta",
                            value=stats_summary['Mean'],
                            title={"text": "Mean"},
                            domain={'row': 0, 'column': 0}
                        ),
                        go.Indicator(
                            mode="number",
                            value=stats_summary['Median'],
                            title={"text": "Median"},
                            domain={'row': 0, 'column': 1}
                        ),
                        go.Indicator(
                            mode="number",
                            value=stats_summary['Mode'],
                            title={"text": "Mode"},
                            domain={'row': 1, 'column': 0}
                        ),
                        go.Indicator(
                            mode="number",
                            value=stats_summary['Range'],
                            title={"text": "Range"},
                            domain={'row': 1, 'column': 1}
                        )
                    ])
                    
                    fig_stats.update_layout(
                        grid={'rows': 2, 'columns': 2, 'pattern': "independent"},
                        height=400
                    )
                    st.plotly_chart(fig_stats, width='stretch', key="distribution_stats_chart")
        
        with tab3:  # Advanced Analysis Tab
            st.header("Advanced Analysis")
            
            if st.session_state.advanced_stats:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("📅 Seasonal Analysis")
                    fig_seasonal = create_seasonal_analysis(st.session_state.df)
                    st.plotly_chart(fig_seasonal, width='stretch', key="seasonal_analysis_chart")
                    
                    st.subheader("📱 Channel Analysis")
                    fig_channel = create_channel_analysis(st.session_state.df)
                    st.plotly_chart(fig_channel, width='stretch', key="channel_analysis_chart")
                
                with col2:
                    st.subheader("🏨 Room Type Analysis")
                    fig_room = create_room_type_analysis(st.session_state.df)
                    st.plotly_chart(fig_room, width='stretch', key="room_type_analysis_chart")
                    
                    st.subheader("📊 Booking Categories")
                    fig_category = create_booking_category_chart(st.session_state.df)
                    st.plotly_chart(fig_category, width='stretch', key="booking_category_chart")
                
                # Correlation matrix
                st.subheader("🔗 Correlation Analysis")
                if 'correlation' in st.session_state.advanced_stats:
                    fig_corr = px.imshow(
                        st.session_state.advanced_stats['correlation'],
                        text_auto=True,
                        color_continuous_scale='RdBu',
                        aspect="auto"
                    )
                    fig_corr.update_layout(height=400)
                    st.plotly_chart(fig_corr, width='stretch', key="correlation_matrix_chart")
        
        with tab4:  # Business Insights Tab
            st.header("Business Insights & Recommendations")
            
            if st.session_state.insights:
                insights = st.session_state.insights
                
                # Key insights in cards
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric(
                        "Median Lead Time",
                        f"{insights['median_lt']:.1f} days",
                        "Key planning metric"
                    )
                
                with col2:
                    st.metric(
                        "Peak Booking Window",
                        f"{insights['q25']:.0f}-{insights['q75']:.0f} days",
                        "25th to 75th percentile"
                    )
                
                with col3:
                    last_minute_count = len(insights['segments']['Last-minute'])
                    last_minute_pct = (last_minute_count / len(st.session_state.df)) * 100
                    st.metric(
                        "Last-minute Bookings",
                        f"{last_minute_pct:.1f}%",
                        f"{last_minute_count:,} bookings"
                    )
                
                with col4:
                    long_term_count = len(insights['segments']['Long-term'])
                    long_term_pct = (long_term_count / len(st.session_state.df)) * 100
                    st.metric(
                        "Long-term Planners",
                        f"{long_term_pct:.1f}%",
                        f"{long_term_count:,} bookings"
                    )
                
                st.markdown("---")
                
                # Recommendations
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("🎯 Revenue Management")
                    st.markdown("""
                    <div class="insight-box">
                    <h4>📈 Dynamic Pricing Strategy</h4>
                    <p>• Implement surge pricing for last-minute bookings (≤7 days)</p>
                    <p>• Offer early-bird discounts for long-term planners (>90 days)</p>
                    <p>• Adjust prices based on booking velocity</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown("""
                    <div class="insight-box">
                    <h4>📅 Inventory Management</h4>
                    <p>• Release rooms in batches based on lead time patterns</p>
                    <p>• Reserve inventory for high-value channels</p>
                    <p>• Optimize overbooking based on cancellation patterns</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.subheader("📢 Marketing Strategy")
                    st.markdown("""
                    <div class="insight-box">
                    <h4>🎯 Targeted Campaigns</h4>
                    <p>• Launch promotions {:.0f} days before peak seasons</p>
                    <p>• Retarget customers {:.0f} days before their typical booking window</p>
                    <p>• Focus on {} for maximum reach</p>
                    </div>
                    """.format(
                        insights['mean_lt'],
                        insights['median_lt'],
                        st.session_state.df['booking_channel'].mode()[0]
                    ), unsafe_allow_html=True)
                    
                    st.markdown("""
                    <div class="insight-box">
                    <h4>📊 Channel Optimization</h4>
                    <p>• Prioritize high-performing booking channels</p>
                    <p>• Optimize mobile app for last-minute bookings</p>
                    <p>• Enhance website for advance planners</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Detailed segment analysis
                st.subheader("📊 Segment Analysis")
                
                segments_data = []
                for segment_name, segment_df in insights['segments'].items():
                    segment_info = {
                        'Segment': segment_name,
                        'Bookings': len(segment_df),
                        'Percentage': (len(segment_df) / len(st.session_state.df)) * 100,
                        'Avg Lead Time': segment_df['lead_time'].mean(),
                        'Avg Price': segment_df['total_price'].mean(),
                        'Cancellation Rate': (segment_df['is_canceled'].sum() / len(segment_df)) * 100
                    }
                    segments_data.append(segment_info)
                
                segments_df = pd.DataFrame(segments_data)
                st.dataframe(segments_df.style.format({
                    'Percentage': '{:.1f}%',
                    'Avg Lead Time': '{:.1f} days',
                    'Avg Price': '${:.2f}',
                    'Cancellation Rate': '{:.1f}%'
                }), width='stretch')
        
        with tab5:  # Dashboard Tab
            st.header("📱 Interactive Dashboard")
            
            # Create comprehensive dashboard
            fig_dashboard = create_dashboard_summary(
                st.session_state.df, 
                st.session_state.insights
            )
            st.plotly_chart(fig_dashboard, width='stretch', key="dashboard_summary_chart")
            
            # Additional filters for dashboard
            st.subheader("🔍 Filter Dashboard")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                room_filter = st.multiselect(
                    "Filter by Room Type:",
                    options=st.session_state.df['room_type'].unique(),
                    default=st.session_state.df['room_type'].unique()
                )
            
            with col2:
                season_filter = st.multiselect(
                    "Filter by Season:",
                    options=st.session_state.df['season'].unique(),
                    default=st.session_state.df['season'].unique()
                )
            
            with col3:
                channel_filter = st.multiselect(
                    "Filter by Booking Channel:",
                    options=st.session_state.df['booking_channel'].unique(),
                    default=st.session_state.df['booking_channel'].unique()
                )
            
            # Apply filters
            filtered_df = st.session_state.df.copy()
            if room_filter:
                filtered_df = filtered_df[filtered_df['room_type'].isin(room_filter)]
            if season_filter:
                filtered_df = filtered_df[filtered_df['season'].isin(season_filter)]
            if channel_filter:
                filtered_df = filtered_df[filtered_df['booking_channel'].isin(channel_filter)]
            
            if len(filtered_df) > 0:
                # Display filtered metrics
                st.subheader(f"📊 Filtered Analysis ({len(filtered_df):,} records)")
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Filtered Avg Lead Time", f"{filtered_df['lead_time'].mean():.1f} days")
                with col2:
                    st.metric("Filtered Total Revenue", f"${filtered_df['total_price'].sum():,.2f}")
                with col3:
                    st.metric("Avg Stay Duration", f"{filtered_df['stay_duration'].mean():.1f} days")
                with col4:
                    st.metric("Cancellation Rate", 
                             f"{(filtered_df['is_canceled'].sum() / len(filtered_df) * 100):.1f}%")
                
                # Show filtered distribution
                fig_filtered = create_interactive_lead_time_chart(filtered_df)
                st.plotly_chart(fig_filtered, width='stretch', key="filtered_lead_time_chart")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666;'>
    <p>🏨 Hotel Booking Lead Time Analysis Dashboard | 
    Built with ❤️ using Streamlit | 
    For business intelligence and revenue optimization</p>
    </div>
    """,
    unsafe_allow_html=True
)