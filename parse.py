import xml.etree.ElementTree as ET
from datetime import datetime

import pandas as pd


# Function to parse Apple Health XML and extract step count and heart rate
def parse_apple_health_xml(xml_file):
    # Parse the XML file
    tree = ET.parse(xml_file)
    root = tree.getroot()

    # Initialize lists to store data
    records = []

    # Iterate through all Record elements
    for record in root.findall('.//Record'):
        record_type = record.get('type')
        # Filter for step count and heart rate records
        if record_type in ['HKQuantityTypeIdentifierStepCount', 'HKQuantityTypeIdentifierHeartRate']:
            value = record.get('value')
            unit = record.get('unit')
            start_date = record.get('startDate')
            end_date = record.get('endDate')

            # Convert dates to datetime
            try:
                start_date = datetime.strptime(start_date, '%Y-%m-%d %H:%M:%S %z')
                end_date = datetime.strptime(end_date, '%Y-%m-%d %H:%M:%S %z')
            except ValueError as e:
                print(f"Error parsing date for record: {e}")
                continue

            # Append to records list
            records.append({
                'type': record_type,
                'value': float(value),
                'unit': unit,
                'start_date': start_date,
                'end_date': end_date
            })

    # Convert to pandas DataFrame
    df = pd.DataFrame(records)

    # If DataFrame is not empty, sort by start_date
    if not df.empty:
        df = df.sort_values('start_date')

    return df


# Main function to run the parsing
def main():
    # Path to your Apple Health export XML file
    xml_file = 'apple_health_export/export.xml'  # Update this path as needed

    # Parse the XML and get the DataFrame
    df = parse_apple_health_xml(xml_file)

    # Print summary
    if not df.empty:
        print("Parsed Apple Health Data:")
        print(df.head())
        print("\nData Types Summary:")
        print(df['type'].value_counts())

        # Save to CSV for further analysis
        df.to_csv('apple_health_data.csv', index=False)
        print("\nData saved to 'apple_health_data.csv'")
    else:
        print("No relevant data found in the XML file.")

    # Example: Aggregate step count by day
    if 'type' in df.columns:
        step_data = df[df['type'] == 'HKQuantityTypeIdentifierStepCount']
        if not step_data.empty:
            # Convert start_date to date only for daily aggregation
            step_data['date'] = step_data['start_date'].dt.date
            daily_steps = step_data.groupby('date')['value'].sum().reset_index()
            daily_steps.columns = ['date', 'total_steps']
            print("\nDaily Step Count Summary:")
            print(daily_steps.head())

            # Save daily steps to CSV
            daily_steps.to_csv('daily_steps.csv', index=False)
            print("Daily step count saved to 'daily_steps.csv'")


if __name__ == "__main__":
    main()
