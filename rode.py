import pandas as pd
import json
import argparse
from datetime import datetime

def load_data(filepath):
    print(f"🔍 Loading data from {filepath}...")
    df = pd.read_csv(filepath)
    print(f"✅ {len(df)} records loaded!")
    return df

def analyze(df):
    print("⚙️  Analyzing network logs...")
    threats = df[df['label'] == 'threat']
    normal = df[df['label'] == 'normal']
    return threats, normal

def generate_report(threats, normal):
    report = {
        "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_records": len(threats) + len(normal),
        "normal_count": len(normal),
        "threat_count": len(threats),
        "threats": threats.to_dict(orient='records')
    }
    with open("output/threat_report.json", "w") as f:
        json.dump(report, f, indent=4)
    print(f"⚠️  {len(threats)} threats detected!")
    print(f"📊 Report saved to output/threat_report.json")

def main():
    parser = argparse.ArgumentParser(description='🛡️ Rode — AI Network Threat Detector')
    parser.add_argument('--input', required=True, help='Path to network log CSV file')
    args = parser.parse_args()

    df = load_data(args.input)
    threats, normal = analyze(df)
    generate_report(threats, normal)

if __name__ == "__main__":
    main()