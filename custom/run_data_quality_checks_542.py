import pandas as pd

if 'custom' not in globals():
    from mage_ai.data_preparation.decorators import custom
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

@custom
def run_data_quality_checks(hospital_df, *args, **kwargs):
    """
    Run comprehensive data quality checks on hospital dataset
    """
    print("=" * 50)
    print("🏥 HOSPITAL DATA QUALITY REPORT")
    print("=" * 50)

    issues = []

    # Check 1: Record count
    total_records = len(hospital_df)
    print(f"\n✅ CHECK 1 — Record Count: {total_records} hospitals loaded")
    if total_records < 5:
        issues.append("❌ Too few records — expected 5+")

    # Check 2: No missing values
    missing = hospital_df.isnull().sum().sum()
    if missing == 0:
        print(f"✅ CHECK 2 — Missing Values: NONE found")
    else:
        issues.append(f"❌ Missing values detected: {missing}")

    # Check 3: Satisfaction score range (0-100)
    invalid_satisfaction = hospital_df[
        (hospital_df['Patient_Satisfaction_Score'] < 0) |
        (hospital_df['Patient_Satisfaction_Score'] > 100)
    ]
    if len(invalid_satisfaction) == 0:
        print(f"✅ CHECK 3 — Satisfaction Scores: All within valid range (0-100)")
    else:
        issues.append(f"❌ {len(invalid_satisfaction)} invalid satisfaction scores")

    # Check 4: Readmission rate (0-100%)
    invalid_readmission = hospital_df[
        (hospital_df['Readmission_Rate'] < 0) |
        (hospital_df['Readmission_Rate'] > 100)
    ]
    if len(invalid_readmission) == 0:
        print(f"✅ CHECK 4 — Readmission Rates: All within valid range")
    else:
        issues.append(f"❌ {len(invalid_readmission)} invalid readmission rates")

    # Check 5: Hospital beds must be positive
    invalid_beds = hospital_df[hospital_df['Beds'] <= 0]
    if len(invalid_beds) == 0:
        print(f"✅ CHECK 5 — Bed Counts: All positive values")
    else:
        issues.append(f"❌ {len(invalid_beds)} hospitals with invalid bed count")

    # Check 6: Duplicate hospital IDs
    duplicates = hospital_df['Hospital_ID'].duplicated().sum()
    if duplicates == 0:
        print(f"✅ CHECK 6 — Duplicate IDs: None found")
    else:
        issues.append(f"❌ {duplicates} duplicate Hospital IDs found")

    # Check 7: Quality rating must be 1-5
    invalid_rating = hospital_df[
        (hospital_df['Quality_Rating'] < 1) |
        (hospital_df['Quality_Rating'] > 5)
    ]
    if len(invalid_rating) == 0:
        print(f"✅ CHECK 7 — Quality Ratings: All within range (1-5)")
    else:
        issues.append(f"❌ {len(invalid_rating)} invalid quality ratings")

    # Final Summary
    print("\n" + "=" * 50)
    if len(issues) == 0:
        print("🏆 ALL QUALITY CHECKS PASSED!")
        print(f"✅ {total_records} hospital records are clean and valid")
    else:
        print(f"⚠️ {len(issues)} ISSUES FOUND:")
        for issue in issues:
            print(f"   {issue}")
    print("=" * 50)

    # Stats summary
    print(f"\n📊 KEY METRICS SUMMARY:")
    print(f"   Average Patient Satisfaction : {hospital_df['Patient_Satisfaction_Score'].mean():.1f}/100")
    print(f"   Average Readmission Rate     : {hospital_df['Readmission_Rate'].mean():.1f}%")
    print(f"   Average Mortality Rate       : {hospital_df['Mortality_Rate'].mean():.1f}%")
    print(f"   Average Length of Stay       : {hospital_df['Average_LOS_Days'].mean():.1f} days")
    print(f"   Top Rated Hospital           : {hospital_df.loc[hospital_df['Quality_Rating'].idxmax(), 'Hospital_Name']}")
    print(f"   Best Satisfaction Score      : {hospital_df.loc[hospital_df['Patient_Satisfaction_Score'].idxmax(), 'Hospital_Name']}")

    return hospital_df

@test
def test_output(df) -> None:
    assert df is not None, 'Output is undefined'
    assert len(df) > 0, 'No records to validate'
    print("✅ Data quality check block test passed!")
