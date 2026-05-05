import pandas as pd

if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

@transformer
def clean_missing_values(hospital_df, *args, **kwargs):
    """
    Clean missing values in hospital quality dataset
    """
    print(f"📋 Records BEFORE cleaning: {len(hospital_df)}")
    print(f"🔍 Missing values found:\n{hospital_df.isnull().sum()}")

    # Fill missing satisfaction scores with average
    avg_satisfaction = hospital_df['Patient_Satisfaction_Score'].mean()
    hospital_df['Patient_Satisfaction_Score'] = hospital_df[
        'Patient_Satisfaction_Score'].fillna(round(avg_satisfaction, 1))

    # Fill missing readmission rate with average
    avg_readmission = hospital_df['Readmission_Rate'].mean()
    hospital_df['Readmission_Rate'] = hospital_df[
        'Readmission_Rate'].fillna(round(avg_readmission, 2))

    # Fill missing mortality rate with average
    avg_mortality = hospital_df['Mortality_Rate'].mean()
    hospital_df['Mortality_Rate'] = hospital_df[
        'Mortality_Rate'].fillna(round(avg_mortality, 2))

    print(f"\n✅ Missing values AFTER cleaning:")
    print(hospital_df.isnull().sum())
    print(f"\n📊 Cleaned Data Preview:")
    print(hospital_df.head())

    return hospital_df

@test
def test_output(df) -> None:
    assert df is not None, 'Output is undefined'
    assert df.isnull().sum().sum() == 0, '❌ Still has missing values!'
    print("✅ Clean missing values test passed — zero nulls!")