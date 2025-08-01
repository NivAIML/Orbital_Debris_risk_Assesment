import pandas as pd
import plotly.express as px
import plotly.io as pio
# Ensure plots open in your browser
pio.renderers.default = 'browser'

def plot_risk_by_region(df: pd.DataFrame):
    fig = px.bar(df, x='region', y='risk_score', title='Risk Score by Region', labels={'region':'Orbital Region', 'risk score':'Risk Score'})
    fig.show()
threshold = 0.05
def heatmap_altitude(df: pd.DataFrame):
    # Create altitude bins and labels (ensure label count = bin count -1)
    bins = [0, 500, 1000, 1500, 2000, 2500, 3000,3500,4000, 4500, 5000]
    labels = ['0-0.5k km', '0.5k-1k km', '1k-1.5k km', '1.5k-2k km', '2-2.5k km','2.5-3k km', '3-3.5k km', '3.5-4k km','4-4.5k km']
    
    df['altitude_bin'] = pd.cut(df['altitude_km'], bins=bins, labels=labels, include_lowest=True, right=False)

    grouped = df.groupby('altitude_bin',observed=True)['risk_score'].mean().reset_index()
    threshold = 0.05
    grouped['status'] = grouped['risk_score'].apply(lambda x: 'Safe' if x <= threshold else 'Risk')
    grouped['color']=grouped['status'].map({'safe':'green','Risk':'red'})
    fig = px.bar(
        grouped,
        x='altitude_bin',
        y='risk_score',
        color='status',
        color_discrete_map={'Safe': 'green', 'Risk': 'red'},
        title='Average Risk Score by Altitude Bin',
        labels={'altitude_bin': 'Altitude Range', 'risk_score': 'Average Risk Score'}
    )
    fig.show()

def plot_3d_orbits(df: pd.DataFrame):
    fig = px.scatter_3d(
        df, 
        x='x_km', y='y_km', z='z_km', 
        color='risk_score',
        size='size_m',
        title="3D Orbital Debris Risk",
        labels={'risk_score':'Risk Score', 'size_m':'Size(m)'}
    )
    fig.show()