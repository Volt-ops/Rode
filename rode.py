import pandas as pd
import json
import argparse
from datetime import datetime
from src.model import train_model, predict
from src.visualizer import generate_charts
def generate_report(df, threats):
    report = {
        "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_records": len(df),
        "normal_count": len(df) - len(threats),
        "threat_count": len(threats),
        "threats": threats.to_dict(orient='records')
    }
    with open("output/threat_report.json", "w") as f:
        json.dump(report, f, indent=4)
    print(f"\n📊 Report saved to output/threat_report.json")

def main():
    parser = argparse.ArgumentParser(
        description='🛡️  Rode — AI Network Threat Detector'
    )
    parser.add_argument('--input', required=True, 
                        help='Path to network log CSV file')
    args = parser.parse_args()

    print("🛡️  Rode — AI Network Threat Detector")
    print("=" * 40)

    # Train ML model
    model, le = train_model(args.input)

    # Run predictions
    df, threats = predict(model, le, args.input)

    # Generate report
    generate_report(df, threats)

    generate_charts(df)

    print("\n✅ Analysis complete!")

if __name__ == "__main__":
    main()