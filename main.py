import data_input, classification, risk_assessment, visualization, interpretation
def run_pipeline(filepath):
    # Step 1: Load and filter data
    df = data_input.load_csv(filepath)
    df = data_input.filter_debris(df)

    # Step 2: Classify data
    df = classification.classify_orbit(df)
    df = classification.size_category(df)
    print(df['region'].value_counts())
    # Step 3: Risk assessment
    df = risk_assessment.collision_risk(df)
    high_risk = risk_assessment.high_risk_zones(df)

    # Step 4: Visualization
    visualization.plot_risk_by_region(df)
    visualization.heatmap_altitude(df)
    visualization.plot_3d_orbits(df.sample(3))

    # Step 5: Summary interpretation
    summary = interpretation.summarize_risk(df)
    interpretation.print_summary(summary)
    print("Pipeline completed successfully.")
    print(summary)
if __name__ == "__main__":
    run_pipeline("debris_catalog.csv")
  
  