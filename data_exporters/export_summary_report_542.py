import pandas as pd

if 'data_exporter' not in globals():
    from mage_ai.data_preparation.decorators import data_exporter
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

@data_exporter
def export_summary_report(hospital_df, *args, **kwargs):
    """
    Generate and export final hospital quality summary report
    """
    print("=" * 60)
    print("📋 FINAL HOSPITAL QUALITY SUMMARY REPORT")
    print("=" * 60)

    # Summary by State
    print("\n📍 PERFORMANCE BY STATE:")
    state_summary = hospital_df.groupby('State').agg(
        Total_Hospitals=('Hospital_ID', 'count'),
        Avg_Satisfaction=('Patient_Satisfaction_Score', 'mean'),
        Avg_Readmission=('Readmission_Rate', 'mean'),
        Avg_Mortality=('Mortality_Rate', 'mean'),
        Total_Revenue_M=('Total_Revenue_M', 'sum')
    ).round(2)
    print(state_summary.to_string())

    # Top 3 hospitals by satisfaction
    print("\n🏆 TOP 3 HOSPITALS BY PATIENT SATISFACTION:")
    top3 = hospital_df.nlargest(3, 'Patient_Satisfaction_Score')[
        ['Hospital_Name', 'State', 
         'Patient_Satisfaction_Score', 'Quality_Rating']
    ]
    for i, row in top3.iterrows():
        print(f"   {row['Hospital_Name']} ({row['State']}) "
              f"— Score: {row['Patient_Satisfaction_Score']} "
              f"| Rating: ⭐{row['Quality_Rating']}/5")

    # Bottom 3 hospitals needing improvement
    print("\n⚠️  HOSPITALS NEEDING IMPROVEMENT (High Readmission):")
    bottom3 = hospital_df.nlargest(3, 'Readmission_Rate')[
        ['Hospital_Name', 'State', 'Readmission_Rate', 'Quality_Rating']
    ]
    for i, row in bottom3.iterrows():
        print(f"   {row['Hospital_Name']} ({row['State']}) "
              f"— Readmission: {row['Readmission_Rate']}% "
              f"| Rating: ⭐{row['Quality_Rating']}/5")

    # Revenue insights
    print("\n💰 REVENUE INSIGHTS:")
    top_revenue = hospital_df.loc[
        hospital_df['Total_Revenue_M'].idxmax(), 'Hospital_Name'
    ]
    total_rev = hospital_df['Total_Revenue_M'].sum()
    avg_rev = hospital_df['Total_Revenue_M'].mean()
    print(f"   Highest Revenue Hospital : {top_revenue}")
    print(f"   Total Combined Revenue   : ${total_rev}M")
    print(f"   Average Revenue          : ${avg_rev}M")

    # Overall scorecard
    print("\n📊 OVERALL PIPELINE SCORECARD:")
    print(f"   Total Hospitals Processed : {len(hospital_df)}")
    print(f"   States Covered            : {hospital_df['State'].nunique()}")
    print(f"   Avg Quality Rating        : "
          f"{hospital_df['Quality_Rating'].mean():.1f}/5 ⭐")
    print(f"   Avg Patient Satisfaction  : "
          f"{hospital_df['Patient_Satisfaction_Score'].mean():.1f}/100")
    print(f"   Avg Readmission Rate      : "
          f"{hospital_df['Readmission_Rate'].mean():.1f}%")
    print(f"   Avg Mortality Rate        : "
          f"{hospital_df['Mortality_Rate'].mean():.1f}%")

    print("\n" + "=" * 60)
    print("✅ PIPELINE COMPLETE — Report successfully generated!")
    print("=" * 60)

    return hospital_df

@test
def test_output(df) -> None:
    assert df is not None, 'Output is undefined'
    assert len(df) > 0, 'No data to export'
    print("✅ Export block test passed!")
