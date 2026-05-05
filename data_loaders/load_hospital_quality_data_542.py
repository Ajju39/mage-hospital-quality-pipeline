import pandas as pd

if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test

@data_loader
def load_hospital_quality_data(*args, **kwargs):
    """
    Load US Hospital Quality Dataset
    Simulates real CMS hospital quality metrics
    """
    data = {
        'Hospital_ID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        'Hospital_Name': [
            'St. Mary Medical Center',
            'General Hospital Dallas',
            'City Health Boston',
            'Memorial Hospital NYC',
            'Sunrise Medical Phoenix',
            'Pacific Care LA',
            'Midwest Health Chicago',
            'Southern Cross Atlanta',
            'Bay Area Hospital SF',
            'Mountain View Denver'
        ],
        'State': ['CA','TX','MA','NY','AZ','CA','IL','GA','CA','CO'],
        'Beds': [320, 450, 280, 600, 190, 410, 530, 370, 295, 410],
        'Patient_Satisfaction_Score': [87, 92, None, 78, 95, 88, None, 91, 76, 89],
        'Readmission_Rate': [12.3, 10.1, 14.5, None, 9.8, 11.2, 13.7, 10.5, None, 11.8],
        'Mortality_Rate': [2.1, 1.8, 2.5, 2.9, None, 2.0, 2.3, 1.7, 2.8, None],
        'Average_LOS_Days': [4.2, 3.8, 5.1, 4.7, 3.5, 4.0, 4.8, 3.9, 5.3, 4.1],
        'Total_Revenue_M': [125, 210, 98, 380, 76, 195, 245, 167, 134, 189],
        'Quality_Rating': [4, 5, 3, 4, 5, 4, 3, 5, 3, 4]
    }

    hospital_df = pd.DataFrame(data)
    
    print(f"✅ Loaded {len(hospital_df)} hospital records")
    print(f"📋 Columns: {list(hospital_df.columns)}")
    print(f"\n📊 Preview:")
    print(hospital_df.head())
    return hospital_df

@test
def test_output(df) -> None:
    assert df is not None, 'Output is undefined'
    assert len(df) > 0, 'Dataset is empty'
    assert 'Hospital_Name' in df.columns, 'Missing Hospital_Name column'
    print("✅ Data loader test passed!")