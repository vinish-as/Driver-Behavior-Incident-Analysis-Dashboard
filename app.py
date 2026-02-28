import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Page Configuration
st.set_page_config(
    page_title="Incident Analysis Dashboard", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    /* Main container styling */
    .main {
        padding: 0rem 1rem;
    }
    
    /* Title styling */
    .title-container {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .title-container h1 {
        color: white;
        margin-bottom: 0.5rem;
        font-size: 2.5rem;
    }
    
    .title-container p {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1.1rem;
    }
    
    /* Metric cards styling */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        text-align: center;
        transition: transform 0.3s ease;
        border: 1px solid #e0e0e0;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
    }
    
    .metric-label {
        color: #666;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.5rem;
    }
    
    .metric-value {
        color: #333;
        font-size: 1.8rem;
        font-weight: bold;
        margin: 0;
    }
    
    /* Section headers */
    .section-header {
        background: linear-gradient(90deg, #f8f9fa 0%, #e9ecef 100%);
        padding: 0.8rem 1.5rem;
        border-radius: 5px;
        margin: 1.5rem 0 1rem 0;
        border-left: 4px solid #667eea;
    }
    
    .section-header h3 {
        margin: 0;
        color: #495057;
    }
    
    /* Chart containers */
    .chart-container {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        margin-bottom: 1.5rem;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #f8f9fa;
    }
    
    .sidebar-header {
        color: #667eea;
        font-size: 1.2rem;
        font-weight: bold;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #667eea;
    }
    
    /* Dataframe styling */
    .dataframe-container {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        padding: 1.5rem;
        background: linear-gradient(90deg, #f8f9fa 0%, #e9ecef 100%);
        border-radius: 10px;
        margin-top: 2rem;
        color: #666;
    }
    </style>
""", unsafe_allow_html=True)

# Custom title with gradient background
st.markdown("""
    <div class="title-container">
        <h1>Driver Behavior Incident Analysis Dashboard</h1>
        <p>Interactive analysis of Historical Incident Reports | Real-time insights for better decision making</p>
    </div>
""", unsafe_allow_html=True)

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("historical_incident_reports.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["Year"] = df["timestamp"].dt.year
    df["Month"] = df["timestamp"].dt.month
    df["Weekday"] = df["timestamp"].dt.day_name()
    return df

df = load_data()

# Sidebar Filters with improved styling
st.sidebar.markdown('<div class="sidebar-header">🔎 Filter Dashboard</div>', unsafe_allow_html=True)

incident_type_filter = st.sidebar.multiselect(
    "📋 Incident Type",
    options=df["incident_type"].unique(),
    default=df["incident_type"].unique()
)

location_filter = st.sidebar.multiselect(
    "📍 Location Type",
    options=df["location_type"].unique(),
    default=df["location_type"].unique()
)

severity_filter = st.sidebar.multiselect(
    "⚠️ Severity Level",
    options=df["incident_severity"].unique(),
    default=df["incident_severity"].unique()
)

# Add filter summary
st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Filter Summary")
st.sidebar.info(f"Showing data with {len(incident_type_filter)} incident types, {len(location_filter)} locations, and {len(severity_filter)} severity levels.")

filtered_df = df[
    (df["incident_type"].isin(incident_type_filter)) &
    (df["location_type"].isin(location_filter)) &
    (df["incident_severity"].isin(severity_filter))
]

# KPI Section with improved cards
st.markdown('<div class="section-header"><h3>📊 Key Performance Indicators</h3></div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Incidents</div>
            <div class="metric-value">{len(filtered_df):,}</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Average Claim ($)</div>
            <div class="metric-value">${round(filtered_df["claim_amount_usd"].mean(), 2):,}</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Average Speed (mph)</div>
            <div class="metric-value">{round(filtered_df["vehicle_speed_mph"].mean(), 2)}</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Avg Driver Experience</div>
            <div class="metric-value">{round(filtered_df["driver_experience_years"].mean(), 2)} years</div>
        </div>
    """, unsafe_allow_html=True)

# Charts in columns layout
st.markdown('<div class="section-header"><h3>📈 Distribution Analysis</h3></div>', unsafe_allow_html=True)

# First row of charts
col_left, col_right = st.columns(2)

with col_left:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown("##### 📌 Incident Type Distribution")
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    
    # Enhanced styling
    colors = plt.cm.Set3(np.linspace(0, 1, len(filtered_df["incident_type"].unique())))
    filtered_df["incident_type"].value_counts().plot(kind="bar", ax=ax1, color=colors, edgecolor='black', linewidth=0.5)
    plt.xticks(rotation=45, ha='right')
    plt.ylabel("Count", fontsize=11)
    plt.xlabel("Incident Type", fontsize=11)
    
    # Add value labels on bars
    for i, v in enumerate(filtered_df["incident_type"].value_counts().values):
        ax1.text(i, v + 0.5, str(v), ha='center', fontweight='bold')
    
    plt.tight_layout()
    st.pyplot(fig1)
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown("##### 📍 Location Distribution")
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    
    colors = plt.cm.Pastel1(np.linspace(0, 1, len(filtered_df["location_type"].unique())))
    filtered_df["location_type"].value_counts().plot(kind="bar", ax=ax2, color=colors, edgecolor='black', linewidth=0.5)
    plt.xticks(rotation=45, ha='right')
    plt.ylabel("Count", fontsize=11)
    plt.xlabel("Location Type", fontsize=11)
    
    for i, v in enumerate(filtered_df["location_type"].value_counts().values):
        ax2.text(i, v + 0.5, str(v), ha='center', fontweight='bold')
    
    plt.tight_layout()
    st.pyplot(fig2)
    st.markdown('</div>', unsafe_allow_html=True)

# Second row
col_left2, col_right2 = st.columns(2)

with col_left2:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown("##### ⚠ Severity Distribution")
    fig3, ax3 = plt.subplots(figsize=(10, 6))
    
    colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']
    filtered_df["incident_severity"].value_counts().plot(kind="bar", ax=ax3, color=colors, edgecolor='black', linewidth=0.5)
    plt.xticks(rotation=45, ha='right')
    plt.ylabel("Count", fontsize=11)
    plt.xlabel("Severity Level", fontsize=11)
    
    for i, v in enumerate(filtered_df["incident_severity"].value_counts().values):
        ax3.text(i, v + 0.5, str(v), ha='center', fontweight='bold')
    
    plt.tight_layout()
    st.pyplot(fig3)
    st.markdown('</div>', unsafe_allow_html=True)

with col_right2:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown("##### 📈 Incidents Over Time (Yearly)")
    fig4, ax4 = plt.subplots(figsize=(10, 6))
    
    yearly_data = filtered_df["Year"].value_counts().sort_index()
    ax4.plot(yearly_data.index, yearly_data.values, marker='o', linewidth=2, markersize=8, color='#667eea')
    ax4.fill_between(yearly_data.index, yearly_data.values, alpha=0.3, color='#667eea')
    plt.ylabel("Number of Incidents", fontsize=11)
    plt.xlabel("Year", fontsize=11)
    plt.grid(True, alpha=0.3)
    
    # Add value labels
    for x, y in zip(yearly_data.index, yearly_data.values):
        ax4.text(x, y + 0.5, str(y), ha='center', fontweight='bold')
    
    plt.tight_layout()
    st.pyplot(fig4)
    st.markdown('</div>', unsafe_allow_html=True)

# Correlation Matrix
st.markdown('<div class="section-header"><h3>🔗 Correlation Analysis</h3></div>', unsafe_allow_html=True)
st.markdown('<div class="chart-container">', unsafe_allow_html=True)

fig5, ax5 = plt.subplots(figsize=(10, 8))
numerical_cols = filtered_df.select_dtypes(include=['int64', 'float64'])
corr = numerical_cols.corr()

# Enhanced heatmap
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, 
            annot=True, 
            cmap='RdYlBu_r',
            center=0,
            square=True,
            linewidths=0.5,
            cbar_kws={"shrink": 0.8},
            fmt='.2f',
            ax=ax5,
            mask=mask)

plt.title("Feature Correlation Matrix", fontsize=14, fontweight='bold', pad=20)
plt.tight_layout()
st.pyplot(fig5)
st.markdown('</div>', unsafe_allow_html=True)

# Raw Data Section
st.markdown('<div class="section-header"><h3>📄 Detailed Data View</h3></div>', unsafe_allow_html=True)
st.markdown('<div class="dataframe-container">', unsafe_allow_html=True)
st.dataframe(filtered_df.style.highlight_max(axis=0), use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
    <div class="footer">
        <p>📊 Incident Analysis Dashboard | Last Updated: {} | Total Records: {}</p>
        <p style="font-size: 0.8rem; color: #999;">Data refreshed automatically | Interactive filtering enabled</p>
    </div>
""".format(pd.Timestamp.now().strftime("%Y-%m-%d %H:%M"), len(filtered_df)), unsafe_allow_html=True)