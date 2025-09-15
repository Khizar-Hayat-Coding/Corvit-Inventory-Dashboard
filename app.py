import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Corvit Inventory Dashboard", layout="wide", page_icon="📊")

st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
        padding: 20px;
    }
    .stApp {
        background-color: #f0f2f6;
    }
    .header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 20px;
    }
    .title {
        color: #000000;
        font-size: 36px;
        font-weight: bold;
        margin-left: auto;
        margin-right: 140px;
        text-align: center; 
    }
    .card {
        background-color: #ffffff;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        text-align: center;
        margin: 10px;
    }
    .category-card {
        background-color: black;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        text-align: center;
        color: white;
        font-weight: bold;
    }
    .total-card {
        background-color: black;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        text-align: center;
        margin: 0 auto 20px auto;
        width: 300px;
    }
    .subtitle {
        color: #000000;  
        font-size: 18px;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .total-value-dark {
        font-size: 48px;
        font-weight: bold;
        color: white;
    }
    .category-name {
        font-size: 16px;
        margin-bottom: 10px;
    }
    .category-value {
        font-size: 32px;
    }
    .error {
        color: #e74c3c;
        font-size: 16px;
        text-align: center;
    }
    .centered-pie {s
        display: flex;
        justify-content: center;
        align-items: center;
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

col_logo, col_title = st.columns([1, 5])
with col_logo:
    st.image("Corvit.jpg")
with col_title:
    st.markdown('<div class="title">Corvit Inventory Dashboard - Khizar Hayat</div>', unsafe_allow_html=True)

try:
    df = pd.read_pickle("cleaned_data.pkl")
except FileNotFoundError:
    st.markdown('<div class="error">Error: cleaned_data.pkl not found. Please ensure the file is in the same directory.</div>', unsafe_allow_html=True)
    st.stop()
except Exception as e:
    st.markdown(f'<div class="error">Error loading data: {str(e)}</div>', unsafe_allow_html=True)
    st.stop()

if df.empty:
    st.markdown('<div class="error">Error: The loaded data is empty.</div>', unsafe_allow_html=True)
    st.stop()

total_quantity = df['Quantity'].sum()
st.markdown('<div class="subtitle" style="text-align: center;">Total Quantities</div>', unsafe_allow_html=True)
st.markdown(f'''
    <div style="
        text-align: center; 
        font-size: 40px; 
        font-weight: bold; 
        color: #AF7AC5; 
        background-color: black; 
        padding: 30px; 
        border-radius: 10px;
        width: 250px;
        margin: auto;
    ">
        {total_quantity:,}
    </div>
''', unsafe_allow_html=True)

category_qty = df.groupby("Category")["Quantity"].sum().reset_index()
categories = category_qty['Category'].tolist()
quantities = category_qty['Quantity'].tolist()
colors = ["#2ECC71", "#E74C3C", "#3498DB", "#F1C40F"]

st.markdown('<div class="subtitle" style="text-align: center;">Category Wise Quantities</div>', unsafe_allow_html=True)

cat_cols = st.columns(len(categories))
for col, cat, qty, color in zip(cat_cols, categories, quantities, colors):
    with col:
        st.markdown(f'''
            <div class="category-card">
                <div class="category-name">{cat}</div>
                <div class="category-value" style="color: {color};">{qty:,}</div>
            </div>
        ''', unsafe_allow_html=True)

st.markdown('<div class="subtitle" style="text-align: center;">Additional Insights</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
col3, col4 = st.columns(2)
col5 = st.container()

with col1:
    try:
        st.markdown('<div class="card"><div class="subtitle">Items by Room</div>', unsafe_allow_html=True)
        room_qty = df.groupby("Room")["Quantity"].sum().reset_index()
        fig1 = px.bar(
            room_qty,
            y="Room",
            x="Quantity",
            color="Room",
            text="Quantity",
            orientation='h',
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig1.update_layout(
            showlegend=True,
            legend=dict(font=dict(color="#000000")),
            plot_bgcolor="#f0f2f6",
            paper_bgcolor="#ffffff",
            margin=dict(l=20, r=20, t=30, b=20),
            height=300,
            yaxis_title=None,
            xaxis_title="Quantity",
            font=dict(color="#2c3e50"),
            xaxis=dict(title_font=dict(size=14, color="#000000"), tickfont=dict(color="#000000")),
            yaxis=dict(showticklabels=False) 
        )
        fig1.update_traces(textposition="outside", hovertemplate="<b>%{y}</b><br>Quantity: %{x}<extra></extra>", textfont=dict(color="#2c3e50"))
        st.plotly_chart(fig1, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    except Exception as e:
        st.markdown(f'<div class="error">Error: {str(e)}</div>', unsafe_allow_html=True)

with col2:
    try:
        st.markdown('<div class="card"><div class="subtitle">Condition of Items by Category</div>', unsafe_allow_html=True)
        cross_tab = pd.crosstab(df["Category"], df["Condition"])
        fig2 = px.bar(
            cross_tab.reset_index().melt(id_vars="Category", var_name="Condition", value_name="Quantity"),
            x="Category",
            y="Quantity",
            color="Condition",
            barmode="stack",  
            text="Quantity",
            color_discrete_map={"Ok": "#2ECC71", "Standby": "#E74C3C", "Other": "#3498DB"}  # Match Jupyter colors
        )
        fig2.update_layout(
            showlegend=True,
            legend=dict(
                font=dict(color="#000000"),
                bgcolor="#FFFFFF",
                bordercolor="black",
                borderwidth=1
            ),
            plot_bgcolor="#f0f2f6",
            paper_bgcolor="#ffffff",
            margin=dict(l=20, r=20, t=30, b=20),
            height=300,
            xaxis_title="Category",
            yaxis_title="Count",
            font=dict(color="#000000"), 
            xaxis=dict(
                title_font=dict(size=14, color="#000000"),
                tickfont=dict(color="#000000"),
                tickangle=45
            ),
            yaxis=dict(
                title_font=dict(size=14, color="#000000"),
                tickfont=dict(color="#000000")
            )
        )
        fig2.update_traces(
            textposition="inside",
            hovertemplate="<b>%{x}</b><br>Condition: %{fullData.name}<br>Count: %{y}<extra></extra>",
            textfont=dict(color="#000000")
        )
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    except Exception as e:
        st.markdown(f'<div class="error">Error: {str(e)}</div>', unsafe_allow_html=True)

with col3:
    try:
        st.markdown('<div class="card"><div class="subtitle">Consumable vs Non-Consumable Items</div>', unsafe_allow_html=True)
        consumable_count = df['IsConsumable'].value_counts().reset_index()
        consumable_count.columns = ['IsConsumable', 'Count']
        fig3 = px.bar(
            consumable_count,
            x="IsConsumable",
            y="Count",
            color="IsConsumable",
            text="Count",
            color_discrete_map={True: "#2ECC71", False: "#E74C3C"}  
        )
        fig3.update_layout(
            showlegend=True,
            legend=dict(font=dict(color="#000000")),
            plot_bgcolor="#f0f2f6",
            paper_bgcolor="#ffffff",
            margin=dict(l=20, r=20, t=30, b=20),
            height=240,
            width=360,   
            xaxis_title="Is Consumable",
            yaxis_title="Number of Items",
            font=dict(color="#000000"),
            xaxis=dict(
                title_font=dict(size=14, color="#000000"),
                tickfont=dict(color="#000000")
            ),
            yaxis=dict(
                title_font=dict(size=14, color="#000000"),
                tickfont=dict(color="#000000")
            )
        )
        fig3.update_traces(
            textposition="auto",
            hovertemplate="<b>%{x}</b><br>Count: %{y}<extra></extra>",
            textfont=dict(color="#000000")
        )
        st.plotly_chart(fig3, use_container_width=False)  
        st.markdown('</div>', unsafe_allow_html=True)
    except Exception as e:
        st.markdown(f'<div class="error">Error: {str(e)}</div>', unsafe_allow_html=True)

with col4:
    try:
        st.markdown('<div class="card"><div class="subtitle">Items Added By</div>', unsafe_allow_html=True)
        addedby_count = df['AddedBy'].value_counts().reset_index()
        addedby_count.columns = ['AddedBy', 'Count']
        fig4 = px.bar(
            addedby_count,
            x="AddedBy",
            y="Count",
            color="AddedBy",
            text="Count",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig4.update_layout(
            showlegend=True,
            legend=dict(font=dict(color="#000000")),
            plot_bgcolor="#f0f2f6",
            paper_bgcolor="#ffffff",
            margin=dict(l=20, r=20, t=30, b=20),
            height=300,
            xaxis_title="Added By",
            yaxis_title="Number of Items",
            font=dict(color="#2c3e50"),
            xaxis=dict(title_font=dict(size=14, color="#000000"), tickfont=dict(color="#000000")),
            yaxis=dict(title_font=dict(size=14, color="#000000"), tickfont=dict(color="#000000"))
        )
        fig4.update_traces(textposition="outside", hovertemplate="<b>%{x}</b><br>Count: %{y}<extra></extra>", textfont=dict(color="#2c3e50"))
        st.plotly_chart(fig4, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    except Exception as e:
        st.markdown(f'<div class="error">Error: {str(e)}</div>', unsafe_allow_html=True)

with col5:
    try:
        st.markdown('<div class="card centered-pie"><div class="subtitle">Category Distribution (Percentage)</div>', unsafe_allow_html=True)
        fig5 = px.pie(
            category_qty,
            values="Quantity",
            names="Category",
            color_discrete_sequence=colors
        )
        fig5.update_layout(
            showlegend=True,
            legend=dict(font=dict(color="#000000")),
            plot_bgcolor="#f0f2f6",
            paper_bgcolor="#ffffff",
            margin=dict(l=20, r=20, t=30, b=20),
            height=400,  
            width=600,  
            font=dict(color="#2c3e50")
        )
        fig5.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hovertemplate="<b>%{label}</b><br>Quantity: %{value}<br>Percentage: %{percent}<extra></extra>",
            textfont=dict(color="#2c3e50")
        )
        st.plotly_chart(fig5, use_container_width=False)  
        st.markdown('</div>', unsafe_allow_html=True)
    except Exception as e:
        st.markdown(f'<div class="error">Error: {str(e)}</div>', unsafe_allow_html=True)