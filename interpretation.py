def summarize_risk(df):
    total = df['risk_score'].sum()
    by_region = df.groupby('region')['risk_score'].sum() / total * 100
    summary = {
        'total_risk': total,
        'percent_by_region': by_region.to_dict()
    }
    return summary

def print_summary(summary: dict):
    print(f"Total Risk Score: {summary['total_risk']:.2e}")
    for region, pct in summary['percent_by_region'].items():
        print(f"  {region}: {pct:.1f}% of total risk")