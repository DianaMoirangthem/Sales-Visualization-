from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Sales Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. LOAD DATA
# =====================================================

DATA_FILE = Path(__file__).parent / "sales_data.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE)
    df.columns = df.columns.str.strip()

    def find_column(candidates):
        lookup = {c.lower(): c for c in df.columns}
        for candidate in candidates:
            if candidate.lower() in lookup:
                return lookup[candidate.lower()]
        return None

    columns = {
        "revenue": find_column([
            "Revenue_INR", "Revenue", "Sales", "Total Sales"
        ]),
        "profit": find_column([
            "Profit_INR", "Profit", "Total Profit"
        ]),
        "date": find_column([
            "Order_Date", "Order Date", "Date", "Invoice Date"
        ]),
        "region": find_column(["Region"]),
        "category": find_column(["Category"]),
        "product": find_column([
            "Product", "Product_Name", "Product Name"
        ]),
        "order": find_column([
            "Order_ID", "Order ID", "OrderID"
        ]),
        "customer": find_column([
            "Customer", "Customer_ID", "Customer Name"
        ]),
    }

    if columns["revenue"] is None:
        raise ValueError(
            "Revenue column not found. Check your sales_data.csv columns."
        )

    df["_revenue"] = pd.to_numeric(
        df[columns["revenue"]], errors="coerce"
    ).fillna(0)

    if columns["profit"]:
        df["_profit"] = pd.to_numeric(
            df[columns["profit"]], errors="coerce"
        ).fillna(0)
    else:
        df["_profit"] = 0

    if columns["date"]:
        df["_date"] = pd.to_datetime(
            df[columns["date"]], errors="coerce"
        )

    return df, columns


try:
    df, C = load_data()
except Exception as e:
    st.error(f"Unable to load sales data: {e}")
    st.stop()


# =====================================================
# 3. PROFESSIONAL DESIGN / CSS
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #0b1120;
    color: #f1f5f9;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

section[data-testid="stSidebar"] {
    background: #111c30;
    border-right: 1px solid #26354d;
}

section[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.dashboard-header {
    background: linear-gradient(115deg, #142c45, #123d50, #116466);
    padding: 28px 32px;
    border-radius: 18px;
    border: 1px solid #28566b;
    margin-bottom: 25px;
}

.dashboard-header h1 {
    color: white;
    font-size: 30px;
    font-weight: 800;
    margin: 0;
}

.dashboard-header p {
    color: #b9d4df;
    margin: 8px 0 0 0;
    font-size: 14px;
}

.kpi-card {
    background: linear-gradient(145deg, #18263b, #111c30);
    border: 1px solid #2a3c55;
    padding: 20px;
    border-radius: 15px;
    min-height: 125px;
    box-shadow: 0 5px 18px rgba(0,0,0,0.15);
}

.kpi-label {
    color: #9aadc4;
    font-size: 13px;
    font-weight: 600;
}

.kpi-value {
    color: #ffffff;
    font-size: 27px;
    font-weight: 800;
    margin-top: 13px;
}

.kpi-note {
    color: #38d9a9;
    font-size: 12px;
    margin-top: 7px;
}

.section-heading {
    font-size: 19px;
    color: #f1f5f9;
    font-weight: 700;
    margin: 15px 0 12px 0;
}

div[data-testid="stPlotlyChart"] {
    background: #111c30;
    border: 1px solid #263a55;
    border-radius: 14px;
    padding: 8px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #263a55;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    border-bottom: 1px solid #263a55;
}

.stTabs [data-baseweb="tab"] {
    background: #17263a;
    border-radius: 8px 8px 0 0;
    color: #cbd5e1;
    padding: 12px 20px;
}

.stTabs [aria-selected="true"] {
    background: #087f8c !important;
    color: white !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 4. SIDEBAR FILTERS
# =====================================================

filtered = df.copy()
st.sidebar.markdown("## 📊 SALES INTELLIGENCE")
st.sidebar.caption("EXECUTIVE CONTROL PANEL")
st.sidebar.divider()

# CSV UPLOAD SECTION
st.sidebar.markdown("### 📂 Upload your dataset")

uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    accept_multiple_files=False
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        df.columns = df.columns.str.strip()

        st.sidebar.success("New CSV uploaded successfully!")
        st.sidebar.caption(f"Rows loaded: {len(df):,}")

        st.rerun()

    except Exception as e:
        st.sidebar.error(f"CSV upload failed: {e}")

st.sidebar.divider()

filtered = df.copy()
if C["date"] and "_date" in filtered.columns:
    valid_dates = filtered["_date"].dropna()

    if not valid_dates.empty:
        min_date = valid_dates.min().date()
        max_date = valid_dates.max().date()

        date_range = st.sidebar.date_input(
            "📅 Select date range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )

        if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
            start_date, end_date = date_range

            filtered = filtered[
                filtered["_date"].notna()
                & (filtered["_date"].dt.date >= start_date)
                & (filtered["_date"].dt.date <= end_date)
            ]

if C["region"]:
    regions = sorted(df[C["region"]].dropna().astype(str).unique())

    selected_regions = st.sidebar.multiselect(
        "🌍 Select Region",
        regions,
        default=regions
    )

    filtered = filtered[
        filtered[C["region"]].astype(str).isin(selected_regions)
    ]

if C["category"]:
    categories = sorted(
        df[C["category"]].dropna().astype(str).unique()
    )

    selected_categories = st.sidebar.multiselect(
        "📦 Select Category",
        categories,
        default=categories
    )

    filtered = filtered[
        filtered[C["category"]].astype(str).isin(selected_categories)
    ]

st.sidebar.divider()
st.sidebar.caption("Sales Intelligence | Analytics Platform")


# =====================================================
# 5. HELPER FUNCTIONS
# =====================================================

def money(value):
    return f"₹{value:,.0f}"

def make_chart(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="#111c30",
        plot_bgcolor="#111c30",
        font=dict(
            family="DM Sans",
            color="#dbeafe",
            size=12
        ),
        margin=dict(l=20, r=20, t=45, b=20),
        legend=dict(
            orientation="h",
            y=1.12,
            x=0
        ),
        hoverlabel=dict(
            bgcolor="#1e293b",
            font_color="white"
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#334155"
    )

    fig.update_yaxes(
        gridcolor="#26364b",
        zerolinecolor="#334155"
    )

    return fig


# =====================================================
# 6. DASHBOARD HEADER
# =====================================================

st.markdown("""
<div class="dashboard-header">
    <h1>📊 SALES INTELLIGENCE</h1>
    <p>Executive Overview | Revenue Performance | Business Analytics</p>
</div>
""", unsafe_allow_html=True)

# Navigation
page = st.radio(
    "Dashboard Navigation",
    [
        "Overview",
        "Products",
        "Regional Analysis",
        "Sales Records"
    ],
    horizontal=True,
    label_visibility="collapsed"
)

st.write("")


# =====================================================
# 7. KPI CARDS
# =====================================================

total_revenue = filtered["_revenue"].sum()
total_profit = filtered["_profit"].sum()

if C["order"]:
    total_orders = filtered[C["order"]].nunique()
else:
    total_orders = len(filtered)

if C["customer"]:
    total_customers = filtered[C["customer"]].nunique()
else:
    total_customers = 0

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue else 0
)

k1, k2, k3, k4 = st.columns(4)

kpis = [
    (k1, "TOTAL REVENUE", money(total_revenue), "💰"),
    (k2, "TOTAL PROFIT", money(total_profit), "📈"),
    (k3, "TOTAL ORDERS", f"{total_orders:,}", "🛒"),
    (k4, "PROFIT MARGIN", f"{profit_margin:.2f}%", "🎯")
]

for col, label, value, emoji in kpis:
    with col:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">{emoji} {label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">Based on selected filters</div>
        </div>
        """, unsafe_allow_html=True)

st.write("")


# =====================================================
# 8. OVERVIEW PAGE
# =====================================================

if page == "Overview":

    left, right = st.columns([1.8, 1])

    with left:
        st.markdown(
            '<div class="section-heading">Revenue & Profit Trends</div>',
            unsafe_allow_html=True
        )

        if "_date" in filtered.columns:
            trend_data = filtered.dropna(subset=["_date"]).copy()

            if not trend_data.empty:
                trend_data["Month"] = (
                    trend_data["_date"].dt.to_period("M").astype(str)
                )

                monthly = (
                    trend_data.groupby("Month", as_index=False)
                    .agg(
                        Revenue=("_revenue", "sum"),
                        Profit=("_profit", "sum")
                    )
                )

                fig = go.Figure()

                fig.add_trace(go.Scatter(
                    x=monthly["Month"],
                    y=monthly["Revenue"],
                    name="Revenue",
                    mode="lines+markers",
                    line=dict(color="#22d3ee", width=3),
                    fill="tozeroy",
                    fillcolor="rgba(34,211,238,0.08)"
                ))

                fig.add_trace(go.Scatter(
                    x=monthly["Month"],
                    y=monthly["Profit"],
                    name="Profit",
                    mode="lines+markers",
                    line=dict(color="#34d399", width=3)
                ))

                fig.update_layout(
                    yaxis_title="Amount (INR)",
                    xaxis_title="Month",
                    hovermode="x unified"
                )

                st.plotly_chart(
                    make_chart(fig, 380),
                    width="stretch"
                )
            else:
                st.info("No valid dates available for trend analysis.")
        else:
            st.info("A date column is required for monthly trend analysis.")

    with right:
        st.markdown(
            '<div class="section-heading">Sales by Category</div>',
            unsafe_allow_html=True
        )

        if C["category"] and not filtered.empty:
            category_data = (
                filtered.groupby(C["category"])["_revenue"]
                .sum()
                .reset_index()
            )

            fig = px.pie(
                category_data,
                names=C["category"],
                values="_revenue",
                hole=0.65,
                color_discrete_sequence=[
                    "#22d3ee", "#34d399",
                    "#818cf8", "#fbbf24", "#fb7185"
                ]
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent"
            )

            st.plotly_chart(
                make_chart(fig, 380),
                width="stretch"
            )
        else:
            st.info("Category information is unavailable.")

    st.markdown(
        '<div class="section-heading">Business Performance</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)

    with c1:
        if C["region"] and not filtered.empty:
            region_data = (
                filtered.groupby(C["region"])["_revenue"]
                .sum()
                .reset_index()
                .sort_values("_revenue", ascending=True)
            )

            fig = px.bar(
                region_data,
                x="_revenue",
                y=C["region"],
                orientation="h",
                color="_revenue",
                color_continuous_scale=["#164e63", "#22d3ee"],
                labels={
                    "_revenue": "Revenue (INR)",
                    C["region"]: "Region"
                }
            )

            st.plotly_chart(
                make_chart(fig, 350),
                width="stretch"
            )
        else:
            st.info("Region information is unavailable.")

    with c2:
        if C["product"] and not filtered.empty:
            product_data = (
                filtered.groupby(C["product"])["_revenue"]
                .sum()
                .nlargest(10)
                .reset_index()
                .sort_values("_revenue")
            )

            fig = px.bar(
                product_data,
                x="_revenue",
                y=C["product"],
                orientation="h",
                color_discrete_sequence=["#818cf8"],
                labels={
                    "_revenue": "Revenue (INR)",
                    C["product"]: "Product"
                }
            )

            st.plotly_chart(
                make_chart(fig, 350),
                width="stretch"
            )
        else:
            st.info("Product information is unavailable.")


# =====================================================
# 9. PRODUCT ANALYSIS
# =====================================================

elif page == "Products":

    st.markdown(
        '<div class="section-heading">Product Performance Analysis</div>',
        unsafe_allow_html=True
    )

    if C["product"] and not filtered.empty:

        products = (
            filtered.groupby(C["product"], as_index=False)
            .agg(
                Revenue=("_revenue", "sum"),
                Profit=("_profit", "sum")
            )
            .sort_values("Revenue", ascending=False)
        )

        fig = px.bar(
            products.head(15),
            x=C["product"],
            y="Revenue",
            color="Profit",
            color_continuous_scale="Teal",
            title="Top 15 Products by Revenue"
        )

        st.plotly_chart(
            make_chart(fig, 450),
            width="stretch"
        )

        st.dataframe(
            products,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("Product column not found in your dataset.")


# =====================================================
# 10. REGIONAL ANALYSIS
# =====================================================

elif page == "Regional Analysis":

    st.markdown(
        '<div class="section-heading">Regional Sales Performance</div>',
        unsafe_allow_html=True
    )

    if C["region"] and not filtered.empty:

        regions = (
            filtered.groupby(C["region"], as_index=False)
            .agg(
                Revenue=("_revenue", "sum"),
                Profit=("_profit", "sum")
            )
            .sort_values("Revenue", ascending=False)
        )

        fig = px.bar(
            regions,
            x=C["region"],
            y=["Revenue", "Profit"],
            barmode="group",
            color_discrete_sequence=["#22d3ee", "#34d399"]
        )

        st.plotly_chart(
            make_chart(fig, 420),
            width="stretch"
        )

        st.dataframe(
            regions,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("Region column not found in your dataset.")


# =====================================================
# 11. SALES RECORDS
# =====================================================

elif page == "Sales Records":

    st.markdown(
        '<div class="section-heading">Detailed Sales Transactions</div>',
        unsafe_allow_html=True
    )

    search = st.text_input(
        "🔍 Search sales records",
        placeholder="Search any text in the records..."
    )

    display_data = filtered.copy()

    if search:
        mask = display_data.astype(str).apply(
            lambda col: col.str.contains(
                search, case=False, na=False
            )
        ).any(axis=1)

        display_data = display_data[mask]

    st.write(f"Showing {len(display_data):,} records")

    st.dataframe(
        display_data.drop(
            columns=["_revenue", "_profit", "_date"],
            errors="ignore"
        ),
        width="stretch",
        hide_index=True
    )

    csv = display_data.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Filtered Sales Data",
        data=csv,
        file_name="filtered_sales_data.csv",
        mime="text/csv"
    )


# =====================================================
# 12. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#71849b; padding:12px;">
        SALES INTELLIGENCE DASHBOARD
        <br>
        Executive Analytics | Powered by Python, Streamlit & Plotly
    </div>
    """,
    unsafe_allow_html=True
)