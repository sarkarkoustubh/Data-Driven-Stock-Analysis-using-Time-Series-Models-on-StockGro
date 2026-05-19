"""
Plotly Dash Interactive Dashboard — Capstone 2026
Run: python dashboard.py → open http://localhost:8050
"""
# pyrefly: ignore [missing-import]
import dash
# pyrefly: ignore [missing-import]
from dash import dcc, html, Input, Output, dash_table
# pyrefly: ignore [missing-import]
import plotly.graph_objects as go
# pyrefly: ignore [missing-import]
import plotly.express as px
# pyrefly: ignore [missing-import]
from plotly.subplots import make_subplots
import pandas as pd
# pyrefly: ignore [missing-import]
import numpy as np
import os

# ===== LOAD DATA =====
def load_data():
    """Load CSV outputs from the notebook."""
    data = {}
    base_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        data['metrics'] = pd.read_csv(os.path.join(base_dir, 'outputs', 'all_model_metrics.csv'))
    except: data['metrics'] = pd.DataFrame()
    try:
        data['portfolio'] = pd.read_csv(os.path.join(base_dir, 'outputs', 'portfolio_allocation.csv'))
    except: data['portfolio'] = pd.DataFrame()
    try:
        data['volatility'] = pd.read_csv(os.path.join(base_dir, 'outputs', 'volatility_summary.csv'))
    except: data['volatility'] = pd.DataFrame()
    try:
        data['comparison'] = pd.read_csv(os.path.join(base_dir, 'outputs', 'task8_comparison.csv'))
    except: data['comparison'] = pd.DataFrame()
    return data

data = load_data()

# ===== APP =====
# Point the assets folder to our 'plots' directory so we can serve the images natively
app = dash.Dash(__name__, suppress_callback_exceptions=True, assets_folder='plots')
app.title = "Capstone 2026 — Stock Forecasting Dashboard"

COLORS = {
    'bg': '#0f0f23', 'card': '#1a1a2e', 'text': '#e0e0e0',
    'accent': '#00d4ff', 'accent2': '#ff6b6b', 'accent3': '#51cf66'
}

card_style = {
    'backgroundColor': COLORS['card'], 'borderRadius': '12px',
    'padding': '20px', 'margin': '10px', 'boxShadow': '0 4px 15px rgba(0,0,0,0.3)'
}

app.layout = html.Div(style={'backgroundColor': COLORS['bg'], 'minHeight': '100vh', 'fontFamily': 'Inter, sans-serif', 'color': COLORS['text']}, children=[
    html.H1("Capstone 2026 — Stock Forecasting Dashboard",
            style={'textAlign': 'center', 'padding': '20px', 'color': COLORS['accent'],
                   'background': 'linear-gradient(135deg, #1a1a2e, #16213e)', 'margin': '0'}),
    dcc.Tabs(id='tabs', value='tab1', style={'backgroundColor': COLORS['bg']},
             colors={'border': '#333', 'primary': COLORS['accent'], 'background': COLORS['card']},
             children=[
        dcc.Tab(label='Forecast Explorer', value='tab1'),
        dcc.Tab(label='Portfolio Allocation', value='tab2'),
        dcc.Tab(label='Correlation & Volatility', value='tab3'),
        dcc.Tab(label='Predictions vs Actual', value='tab4'),
    ]),
    html.Div(id='tab-content', style={'padding': '20px'})
])

@app.callback(Output('tab-content', 'children'), Input('tabs', 'value'))
def render_tab(tab):
    if tab == 'tab1':
        return render_forecast_tab()
    elif tab == 'tab2':
        return render_portfolio_tab()
    elif tab == 'tab3':
        return render_volatility_tab()
    elif tab == 'tab4':
        return render_comparison_tab()

def render_forecast_tab():
    data = load_data()
    if data['metrics'].empty:
        return html.Div("No metrics data found. Run the notebook first.", style=card_style)
    
    fig = make_subplots(rows=1, cols=2, subplot_titles=['MAPE by Model', 'Directional Accuracy by Model'])
    for model in data['metrics']['Model'].unique():
        subset = data['metrics'][data['metrics']['Model'] == model]
        fig.add_trace(go.Bar(x=subset['Stock'], y=subset['MAPE (%)'], name=model), row=1, col=1)
        fig.add_trace(go.Bar(x=subset['Stock'], y=subset['Dir Acc (%)'], name=model, showlegend=False), row=1, col=2)
    fig.update_layout(barmode='group', template='plotly_dark', height=500,
                      paper_bgcolor=COLORS['card'], plot_bgcolor=COLORS['card'])
    
    # Metrics table
    return html.Div([
        html.Div([dcc.Graph(figure=fig)], style=card_style),
        html.Div([
            html.H3("Model Metrics Table", style={'color': COLORS['accent']}),
            dash_table.DataTable(
                data=data['metrics'].to_dict('records'),
                columns=[{'name': c, 'id': c} for c in data['metrics'].columns],
                style_header={'backgroundColor': '#16213e', 'color': COLORS['accent'], 'fontWeight': 'bold'},
                style_cell={'backgroundColor': COLORS['card'], 'color': COLORS['text'], 'border': '1px solid #333'},
                style_data_conditional=[{'if': {'row_index': 'odd'}, 'backgroundColor': '#1e1e3a'}]
            )
        ], style=card_style)
    ])

def render_portfolio_tab():
    data = load_data()
    if data['portfolio'].empty:
        return html.Div("No portfolio data found. Run the notebook first.", style=card_style)
    
    df = data['portfolio']
    fig_pie = px.pie(df, values='Deployed (Rs)', names='Stock', title='Portfolio Allocation',
                     hole=0.4, color_discrete_sequence=px.colors.qualitative.Set2)
    fig_pie.update_layout(template='plotly_dark', paper_bgcolor=COLORS['card'], plot_bgcolor=COLORS['card'])
    
    fig_bar = px.bar(df, x='Sector', y='Deployed (Rs)', color='Stock', title='Allocation by Sector',
                     color_discrete_sequence=px.colors.qualitative.Set2)
    fig_bar.update_layout(template='plotly_dark', paper_bgcolor=COLORS['card'], plot_bgcolor=COLORS['card'])
    
    return html.Div([
        html.Div([dcc.Graph(figure=fig_pie)], style={**card_style, 'display': 'inline-block', 'width': '48%'}),
        html.Div([dcc.Graph(figure=fig_bar)], style={**card_style, 'display': 'inline-block', 'width': '48%'}),
        html.Div([
            html.H3("Allocation Table", style={'color': COLORS['accent']}),
            dash_table.DataTable(
                data=df.to_dict('records'),
                columns=[{'name': c, 'id': c} for c in df.columns],
                style_header={'backgroundColor': '#16213e', 'color': COLORS['accent'], 'fontWeight': 'bold'},
                style_cell={'backgroundColor': COLORS['card'], 'color': COLORS['text'], 'border': '1px solid #333'},
            )
        ], style=card_style)
    ])

def render_volatility_tab():
    data = load_data()
    if data['volatility'].empty:
        return html.Div("No volatility data found. Run the notebook first.", style=card_style)
    
    df = data['volatility']
    fig = px.bar(df, x='Stock', y='Ann Vol (%)', color='Risk Level', title='Annualized Volatility by Stock',
                 color_discrete_map={'Low': '#51cf66', 'Medium': '#ffd43b', 'High': '#ff6b6b'})
    fig.update_layout(template='plotly_dark', paper_bgcolor=COLORS['card'], plot_bgcolor=COLORS['card'])
    
    return html.Div([
        html.Div([dcc.Graph(figure=fig)], style=card_style),
        
        # BONUS REQUIREMENT: Correlation Heatmap and Trend/Volatility Graphs
        html.Div([
            html.H3("Correlation Heatmap & Rolling Volatility", style={'color': COLORS['accent'], 'textAlign': 'center'}),
            html.Img(src='/assets/task5_correlation_heatmap.png', style={'width': '48%', 'display': 'inline-block', 'borderRadius': '8px'}),
            html.Img(src='/assets/task4_rolling_volatility.png', style={'width': '48%', 'display': 'inline-block', 'borderRadius': '8px'})
        ], style=card_style),
        
        html.Div([
            html.H3("Volatility Summary", style={'color': COLORS['accent']}),
            dash_table.DataTable(
                data=df.to_dict('records'),
                columns=[{'name': c, 'id': c} for c in df.columns],
                style_header={'backgroundColor': '#16213e', 'color': COLORS['accent'], 'fontWeight': 'bold'},
                style_cell={'backgroundColor': COLORS['card'], 'color': COLORS['text'], 'border': '1px solid #333'},
            )
        ], style=card_style)
    ])

def render_comparison_tab():
    data = load_data()
    if data['comparison'].empty:
        return html.Div("No comparison data found. Run the notebook and fill in actual prices first.", style=card_style)
    
    df = data['comparison']
    fig = go.Figure()
    fig.add_trace(go.Bar(x=df['Stock'], y=df['Forecast D2'], name='Predicted', marker_color=COLORS['accent']))
    fig.add_trace(go.Bar(x=df['Stock'], y=df['Actual D2'], name='Actual', marker_color=COLORS['accent2']))
    fig.update_layout(barmode='group', title='Predicted vs Actual (Day 2)', template='plotly_dark',
                      paper_bgcolor=COLORS['card'], plot_bgcolor=COLORS['card'])
    
    return html.Div([
        html.Div([dcc.Graph(figure=fig)], style=card_style),
        
        # BONUS REQUIREMENT: Forecast plots (actual vs predicted prices over time)
        html.Div([
            html.H3("LSTM Forecast Plots (Actual vs Predicted)", style={'color': COLORS['accent'], 'textAlign': 'center'}),
            html.Img(src='/assets/task3_lstm_HDFCBANK.png', style={'width': '48%', 'display': 'inline-block', 'margin': '1%', 'borderRadius': '8px'}),
            html.Img(src='/assets/task3_lstm_TCS.png', style={'width': '48%', 'display': 'inline-block', 'margin': '1%', 'borderRadius': '8px'}),
            html.Img(src='/assets/task3_lstm_SUNPHARMA.png', style={'width': '48%', 'display': 'inline-block', 'margin': '1%', 'borderRadius': '8px'}),
            html.Img(src='/assets/task3_lstm_MARUTI.png', style={'width': '48%', 'display': 'inline-block', 'margin': '1%', 'borderRadius': '8px'})
        ], style=card_style),
        
        html.Div([
            html.H3("Comparison Table", style={'color': COLORS['accent']}),
            dash_table.DataTable(
                data=df.to_dict('records'),
                columns=[{'name': c, 'id': c} for c in df.columns],
                style_header={'backgroundColor': '#16213e', 'color': COLORS['accent'], 'fontWeight': 'bold'},
                style_cell={'backgroundColor': COLORS['card'], 'color': COLORS['text'], 'border': '1px solid #333'},
            )
        ], style=card_style)
    ])

if __name__ == '__main__':
    print("Starting Dashboard at http://localhost:8050")
    app.run(debug=True, port=8050)
