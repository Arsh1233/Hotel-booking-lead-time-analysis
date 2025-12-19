# 🏨 Hotel Booking Lead Time Analysis Dashboard

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

An interactive web application for analyzing hotel booking patterns, predicting demand, and optimizing revenue through lead time analysis. Transform booking data into actionable insights.

## ✨ Features

### 📊 **Interactive Analytics**
- **Real-time Visualizations**: Interactive charts with zoom, pan, and hover details
- **Multiple Analysis Tabs**: Overview, Statistics, Advanced Analysis, Business Insights, Dashboard
- **Dynamic Filtering**: Filter by room type, season, booking channel
- **Data Export**: Download processed data and insights as CSV

### 📈 **Comprehensive Analysis**
- **Lead Time Distribution**: Analyze booking patterns across time horizons
- **Seasonal Trends**: Identify booking patterns by season
- **Channel Performance**: Compare booking channels
- **Room Type Analysis**: Understand demand for different categories
- **Cancellation Analysis**: Study patterns and correlations

### 🎯 **Key Insights**
- **Demand Prediction**: Forecast future booking patterns
- **Revenue Optimization**: Dynamic pricing strategies
- **Marketing Timing**: Optimal campaign scheduling
- **Segment Analysis**: Breakdown by booking categories

## 🚀 Quick Start

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/hotel-booking-analysis.git
cd hotel-booking-analysis
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run app.py
```

4. **Open in browser**: `http://localhost:8501`

## 📱 Application Tabs

### 1. **Overview**
- **Lead Time Distribution**: Histogram with mean/median indicators
- **Key Metrics**: Average, median, and mode lead times
- **Booking Categories**: Distribution across time horizons
- **Cumulative Distribution**: Percentile breakdown

### 2. **Descriptive Statistics**
- **Comprehensive Stats**: Mean, median, mode, std, variance
- **Percentile Analysis**: 25th, 50th, 75th, 90th, 95th percentiles
- **Visual Representation**: Interactive charts of statistical measures

### 3. **Advanced Analysis**
- **Seasonal Patterns**: Booking behavior by season
- **Channel Comparison**: Performance across booking channels
- **Room Type Insights**: Lead time variations by room category
- **Correlation Matrix**: Relationships between variables

### 4. **Business Insights**
- **Revenue Management**: Dynamic pricing strategies
- **Marketing Strategy**: Campaign timing recommendations
- **Segment Analysis**: Last-minute vs long-term planners
- **Actionable Recommendations**: Data-driven suggestions

### 5. **Interactive Dashboard**
- **Unified View**: All key metrics in one dashboard
- **Custom Filters**: Filter by room type, season, channel
- **Multi-chart Layout**: Comprehensive visualization grid

## 📁 Project Structure

```
hotel-booking-analysis/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
├── utils/                   # Core utility modules
│   ├── data_generator.py    # Generate sample data
│   ├── data_processor.py    # Data preprocessing
│   └── visualizer.py        # Visualization functions
├── assets/                  # Static assets
│   └── styles.css          # Custom CSS styling
└── data/                   # Data storage
    └── generated_data.csv  # Sample data
```

## 🛠️ Technical Stack

### **Frontend**
- **Streamlit**: Web application framework
- **Plotly**: Interactive visualizations
- **Custom CSS**: Enhanced UI styling

### **Backend**
- **Pandas**: Data manipulation
- **NumPy**: Numerical computations
- **Matplotlib/Seaborn**: Static visualizations

### **Key Functions**
```python
# Generate sample data
df = generate_sample_data(num_records=1000)

# Preprocess data
processed_df = preprocess_data(df)

# Create visualizations
fig = create_interactive_lead_time_chart(df)
```

## 📊 Metrics Analyzed

### **Lead Time Analysis**
- Average, median, mode lead times
- Distribution across booking categories
- Seasonal and monthly trends
- Channel-specific patterns

### **Business Metrics**
- Booking volume and revenue
- Cancellation rates
- Room type performance
- Channel effectiveness

### **Statistical Analysis**
- Descriptive statistics
- Percentile breakdown
- Correlation analysis
- Distribution characteristics

## 🔧 Data Requirements

For custom data upload, ensure CSV includes:
- `booking_date`: Booking creation date
- `check_in_date`: Check-in date
- `check_out_date`: Check-out date
- `room_type`: Type of room
- `total_price`: Booking price
- `booking_channel`: Booking source
- `is_canceled`: Cancellation status (0/1)

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**
3. **Commit your changes**
4. **Push to the branch**
5. **Open a Pull Request**

## 📝 License

MIT License - see [LICENSE](LICENSE) file for details.

---

<div align="center">
  
**If you find this project useful, please give it a ⭐️!**

Made with ❤️ for hotel analytics

</div>
