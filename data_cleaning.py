import os
import pandas as pd
import numpy as np
import requests
import urllib3

# Disable insecure request warning for requests with verify=False
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# URLs and Paths
RAW_DATA_URL = "https://raw.githubusercontent.com/sumit0072/Superstore-Data-Analysis/main/Sample%20-%20Superstore.csv"
LOCAL_RAW_PATH = "raw_superstore.csv"
CLEANED_DATA_PATH = "cleaned_superstore.csv"
CLEANED_TABLEAU_PATH = "cleaned_superstore_tableau.csv"

# State Map: US States to Indian States/UTs (49 unique states)
STATE_MAP = {
    'Alabama': 'Madhya Pradesh', 'Arizona': 'Kerala', 'Arkansas': 'Chhattisgarh', 'California': 'Maharashtra',
    'Colorado': 'Haryana', 'Connecticut': 'Puducherry', 'Delaware': 'Goa', 'District of Columbia': 'Delhi',
    'Florida': 'Gujarat', 'Georgia': 'Odisha', 'Idaho': 'Uttarakhand', 'Illinois': 'West Bengal',
    'Indiana': 'Assam', 'Iowa': 'Sikkim', 'Kansas': 'Jharkhand', 'Kentucky': 'Bihar',
    'Louisiana': 'Andhra Pradesh', 'Maine': 'Himachal Pradesh', 'Maryland': 'Tripura', 'Massachusetts': 'Punjab',
    'Michigan': 'Rajasthan', 'Minnesota': 'Jammu and Kashmir', 'Mississippi': 'Meghalaya', 'Missouri': 'Uttar Pradesh',
    'Montana': 'Arunachal Pradesh', 'Nebraska': 'Manipur', 'Nevada': 'Nagaland', 'New Hampshire': 'Sikkim',
    'New Jersey': 'Uttarakhand', 'New Mexico': 'Himachal Pradesh', 'New York': 'Karnataka', 'North Carolina': 'Tamil Nadu',
    'North Dakota': 'Mizoram', 'Ohio': 'Telangana', 'Oklahoma': 'Jharkhand', 'Oregon': 'Goa',
    'Pennsylvania': 'Tamil Nadu', 'Rhode Island': 'Goa', 'South Carolina': 'Andhra Pradesh', 'South Dakota': 'Tripura',
    'Tennessee': 'Punjab', 'Texas': 'Uttar Pradesh', 'Utah': 'Haryana', 'Vermont': 'Himachal Pradesh',
    'Virginia': 'Andhra Pradesh', 'Washington': 'Delhi', 'West Virginia': 'Uttarakhand', 'Wisconsin': 'Punjab',
    'Wyoming': 'Mizoram'
}

# Indian State Cities (10 major cities per state for geographic consistency)
CITIES_BY_STATE = {
    'Maharashtra': ['Mumbai', 'Pune', 'Nagpur', 'Thane', 'Nashik', 'Aurangabad', 'Solapur', 'Kolhapur', 'Amravati', 'Navi Mumbai'],
    'Karnataka': ['Bengaluru', 'Mysuru', 'Mangaluru', 'Hubballi', 'Belagavi', 'Davangere', 'Ballari', 'Kalaburagi', 'Shivamogga', 'Tumakuru'],
    'Uttar Pradesh': ['Lucknow', 'Kanpur', 'Noida', 'Ghaziabad', 'Agra', 'Varanasi', 'Meerut', 'Prayagraj', 'Bareilly', 'Aligarh'],
    'Delhi': ['New Delhi', 'Dwarka', 'Rohini', 'Saket', 'Vasant Kunj', 'Karol Bagh', 'Connaught Place', 'South Delhi', 'East Delhi', 'North Delhi'],
    'Tamil Nadu': ['Chennai', 'Coimbatore', 'Madurai', 'Tiruchirappalli', 'Salem', 'Tiruppur', 'Erode', 'Vellore', 'Thoothukudi', 'Tirunelveli'],
    'Gujarat': ['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot', 'Bhavnagar', 'Jamnagar', 'Gandhinagar', 'Junagadh', 'Gandhidham', 'Anand'],
    'West Bengal': ['Kolkata', 'Howrah', 'Darjeeling', 'Siliguri', 'Asansol', 'Durgapur', 'Kharagpur', 'Haldia', 'Bardhaman', 'Malda'],
    'Telangana': ['Hyderabad', 'Warangal', 'Nizamabad', 'Khammam', 'Karimnagar', 'Ramagundam', 'Mahbubnagar', 'Nalgonda', 'Adilabad', 'Suryapet'],
    'Rajasthan': ['Jaipur', 'Jodhpur', 'Udaipur', 'Kota', 'Ajmer', 'Bikaner', 'Alwar', 'Bhilwara', 'Sikar', 'Bharatpur'],
    'Andhra Pradesh': ['Visakhapatnam', 'Vijayawada', 'Guntur', 'Nellore', 'Kurnool', 'Rajahmundry', 'Tirupati', 'Kakinada', 'Kadapa', 'Anantapur'],
    'Madhya Pradesh': ['Indore', 'Bhopal', 'Jabalpur', 'Gwalior', 'Ujjain', 'Sagar', 'Dewas', 'Satna', 'Ratlam', 'Rewa'],
    'Kerala': ['Kochi', 'Thiruvananthapuram', 'Kozhikode', 'Thrissur', 'Kollam', 'Alappuzha', 'Palakkad', 'Kannur', 'Kottayam', 'Manjeri'],
    'Bihar': ['Patna', 'Gaya', 'Bhagalpur', 'Muzaffarpur', 'Purnia', 'Darbhanga', 'Bihar Sharif', 'Arrah', 'Begusarai', 'Katihar'],
    'Punjab': ['Ludhiana', 'Amritsar', 'Jalandhar', 'Patiala', 'Bathinda', 'Mohali', 'Pathankot', 'Hoshiarpur', 'Batala', 'Moga'],
    'Haryana': ['Gurugram', 'Faridabad', 'Panipat', 'Ambala', 'Yamunanagar', 'Rohtak', 'Hisar', 'Karnal', 'Sonipat', 'Panchkula'],
    'Odisha': ['Bhubaneswar', 'Cuttack', 'Rourkela', 'Sambalpur', 'Puri', 'Balasore', 'Bhadrak', 'Baripada', 'Jharsuguda', 'Berhampur'],
    'Chhattisgarh': ['Raipur', 'Bilaspur', 'Durg', 'Bhilai', 'Korba', 'Rajnandgaon', 'Jagdalpur', 'Ambikapur', 'Raigarh', 'Dhamtari'],
    'Jharkhand': ['Ranchi', 'Jamshedpur', 'Dhanbad', 'Bokaro Steel City', 'Deoghar', 'Hazaribagh', 'Giridih', 'Ramgarh', 'Medininagar', 'Phusro'],
    'Uttarakhand': ['Dehradun', 'Haridwar', 'Haldwani', 'Rudrapur', 'Kashipur', 'Roorkee', 'Rishikesh', 'Pithoragarh', 'Ramnagar', 'Manglaur'],
    'Himachal Pradesh': ['Shimla', 'Dharamshala', 'Solan', 'Mandi', 'Nahan', 'Una', 'Chamba', 'Hamirpur', 'Kullu', 'Bilaspur'],
    'Assam': ['Guwahati', 'Silchar', 'Dibrugarh', 'Jorhat', 'Nagaon', 'Tinsukia', 'Tezpur', 'Bongaigaon', 'Karimganj', 'Sivasagar'],
    'Goa': ['Panaji', 'Margao', 'Vasco da Gama', 'Mapusa', 'Ponda', 'Bicholim', 'Curchorem', 'Valpoi', 'Sanguem', 'Quepem'],
    'Jammu and Kashmir': ['Srinagar', 'Jammu', 'Anantnag', 'Baramulla', 'Kathua', 'Sopore', 'Samba', 'Udhampur', 'Poonch', 'Reasi'],
    'Tripura': ['Agartala', 'Dharmanagar', 'Udaipur', 'Kailasahar', 'Belonia', 'Khowai', 'Ambassa', 'Sabroom', 'Teliamura', 'Ranirbazar'],
    'Meghalaya': ['Shillong', 'Tura', 'Nongstoin', 'Jowai', 'Baghmara', 'Williamnagar', 'Resubelpara', 'Mairang', 'Nongpoh', 'Khliehriat'],
    'Arunachal Pradesh': ['Itanagar', 'Naharlagun', 'Pasighat', 'Namsai', 'Ziro', 'Tezu', 'Aalo', 'Bomdila', 'Tawang', 'Roing'],
    'Nagaland': ['Kohima', 'Dimapur', 'Mokokchung', 'Tuensang', 'Wokha', 'Zunheboto', 'Phek', 'Mon', 'Chümoukedima', 'Kiphire'],
    'Manipur': ['Imphal', 'Thoubal', 'Kakching', 'Lilong', 'Mayang Imphal', 'Nambol', 'Moirang', 'Ukhrul', 'Churachandpur', 'Senapati'],
    'Mizoram': ['Aizawl', 'Lunglei', 'Saiha', 'Champhai', 'Kolasib', 'Serchhip', 'Lawngtlai', 'Mamit', 'Hnahthial', 'Khawzawl'],
    'Sikkim': ['Gangtok', 'Namchi', 'Geyzing', 'Mangan', 'Singtam', 'Rangpo', 'Jorethang', 'Nayabazar', 'Ravangla', 'Pakyong'],
    'Puducherry': ['Puducherry', 'Karaikal', 'Mahe', 'Yanam', 'Ozhukarai', 'Villianur', 'Ariaduray', 'Bahour', 'Manadipet', 'Netapakkam']
}

# Indian PIN Code Starting digits based on Postal Zone
PIN_PREFIX = {
    'Delhi': '110', 'Haryana': '124', 'Punjab': '141', 'Himachal Pradesh': '171', 'Jammu and Kashmir': '190',
    'Uttar Pradesh': '201', 'Uttarakhand': '248', 'Rajasthan': '302', 'Gujarat': '380', 'Maharashtra': '400',
    'Madhya Pradesh': '482', 'Chhattisgarh': '492', 'Andhra Pradesh': '500', 'Telangana': '500', 'Karnataka': '560',
    'Tamil Nadu': '600', 'Kerala': '682', 'Puducherry': '605', 'West Bengal': '700', 'Odisha': '751', 'Assam': '781',
    'Tripura': '799', 'Meghalaya': '793', 'Arunachal Pradesh': '791', 'Nagaland': '797', 'Manipur': '795',
    'Mizoram': '796', 'Sikkim': '737', 'Goa': '403', 'Bihar': '800', 'Jharkhand': '834'
}

# Region Map: US Regions to Indian Quadrants
REGION_MAP = {
    'West': 'West India',
    'East': 'East India',
    'Central': 'North India',
    'South': 'South India'
}

def download_data():
    """Downloads the raw Superstore dataset if it doesn't already exist locally."""
    if os.path.exists(LOCAL_RAW_PATH):
        print(f"[*] Found local raw data cache: '{LOCAL_RAW_PATH}'. Skipping download.")
        return LOCAL_RAW_PATH

    print(f"[*] Downloading raw dataset from: {RAW_DATA_URL}")
    try:
        response = requests.get(RAW_DATA_URL, verify=False)
        response.raise_for_status()
        with open(LOCAL_RAW_PATH, "wb") as f:
            f.write(response.content)
        print("[+] Raw data downloaded and cached successfully in binary mode.")
        return LOCAL_RAW_PATH
    except Exception as e:
        print(f"[-] Error downloading the dataset: {e}")
        raise

def clean_data():
    """Performs data cleaning, formatting, Indian market localization, and feature engineering."""
    raw_path = download_data()
    print("[*] Loading raw dataset into Pandas...")
    df = pd.read_csv(raw_path, encoding="windows-1252")
    initial_rows = len(df)
    print(f"[*] Initial shape: {df.shape}")

    # Standardize column names
    print("[*] Standardizing column names...")
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
        .str.replace("/", "_")
    )

    # Convert to Indian retail context
    print("[*] Localizing geography to India (states, cities, and regions)...")
    df['country'] = 'India'
    df['state'] = df['state'].map(STATE_MAP)
    df['region'] = df['region'].map(REGION_MAP)

    def get_indian_city(row):
        state = row['state']
        us_city = row['city']
        cities = CITIES_BY_STATE.get(state, ['Delhi'])
        idx = hash(us_city) % len(cities)
        return cities[idx]
    
    df['city'] = df.apply(get_indian_city, axis=1)

    def get_pin_code(row):
        state = row['state']
        us_zip = str(row['postal_code'])
        prefix = PIN_PREFIX.get(state, '110')
        idx_suffix = str(hash(us_zip) % 1000).zfill(3)
        return int(prefix + idx_suffix)

    df['postal_code'] = df.apply(get_pin_code, axis=1)

    print("[*] Converting Currency to Indian Rupees (INR) - Multiplying by 80...")
    df['sales'] = df['sales'] * 80.0
    df['profit'] = df['profit'] * 80.0

    # Remove duplicates
    print("[*] Checking for duplicate rows...")
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        print(f"[-] Found {duplicates} duplicate rows. Removing them...")
        df = df.drop_duplicates()

    # Convert date columns to proper datetime format
    print("[*] Converting date columns to datetime...")
    date_cols = ['order_date', 'ship_date']
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], format='mixed')

    # Calculated fields
    print("[*] Generating calculated fields...")
    df['profit_margin_pct'] = np.where(
        df['sales'] != 0,
        (df['profit'] / df['sales']) * 100,
        0.0
    )
    df['year'] = df['order_date'].dt.year
    df['month'] = df['order_date'].dt.strftime('%B')
    df['month_num'] = df['order_date'].dt.month
    df['quarter'] = 'Q' + df['order_date'].dt.quarter.astype(str)

    # MoM Revenue Growth
    print("[*] Computing Month-over-Month Revenue Growth (%) at monthly level...")
    monthly_sales = (
        df.groupby(['year', 'month_num'])['sales']
        .sum()
        .reset_index()
        .sort_values(by=['year', 'month_num'])
        .reset_index(drop=True)
    )
    monthly_sales['revenue_growth_pct'] = monthly_sales['sales'].pct_change() * 100
    monthly_sales['revenue_growth_pct'] = monthly_sales['revenue_growth_pct'].fillna(0.0)

    df = df.merge(
        monthly_sales[['year', 'month_num', 'revenue_growth_pct']],
        on=['year', 'month_num'],
        how='left'
    )

    # Round float fields
    df['sales'] = df['sales'].round(2)
    df['profit'] = df['profit'].round(2)
    df['profit_margin_pct'] = df['profit_margin_pct'].round(2)
    df['revenue_growth_pct'] = df['revenue_growth_pct'].round(2)

    # Save cleaned_superstore.csv
    print(f"[*] Exporting Indian dataset to: '{CLEANED_DATA_PATH}'")
    df.to_csv(CLEANED_DATA_PATH, index=False, encoding="utf-8")

    # Save cleaned_superstore_tableau.csv (capitalized columns)
    print(f"[*] Exporting Tableau compatible Indian dataset to: '{CLEANED_TABLEAU_PATH}'")
    rename_map = {
        'row_id': 'Row ID', 'order_id': 'Order ID', 'order_date': 'Order Date', 'ship_date': 'Ship Date',
        'ship_mode': 'Ship Mode', 'customer_id': 'Customer ID', 'customer_name': 'Customer Name',
        'segment': 'Segment', 'country': 'Country', 'city': 'City', 'state': 'State',
        'postal_code': 'Postal Code', 'region': 'Region', 'product_id': 'Product ID',
        'category': 'Category', 'sub_category': 'Sub-Category', 'product_name': 'Product Name',
        'sales': 'Sales', 'quantity': 'Quantity', 'discount': 'Discount', 'profit': 'Profit',
        'profit_margin_pct': 'Profit Margin (%)', 'year': 'Year', 'month': 'Month',
        'month_num': 'Month Num', 'quarter': 'Quarter', 'revenue_growth_pct': 'Revenue Growth (%)'
    }
    df_tableau = df.rename(columns=rename_map)
    df_tableau.to_csv(CLEANED_TABLEAU_PATH, index=False, encoding="utf-8")

    print(f"[+] Final cleaned shape: {df.shape}")
    print("[+] ETL processing complete!")

if __name__ == "__main__":
    clean_data()
