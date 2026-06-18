import matplotlib.pyplot as plt
import pandas as pd
import os

def generate_charts(df):
    print("\n📈 Generating visualizations...")
    os.makedirs("output/charts", exist_ok=True)

    # ── Chart 1: Threat vs Normal pie chart ──
    counts = df['ml_prediction'].value_counts()
    plt.figure(figsize=(6, 6))
    plt.pie(counts, labels=counts.index, autopct='%1.1f%%',
            colors=['#2ecc71', '#e74c3c'], startangle=90)
    plt.title('🛡️ Threat vs Normal Traffic')
    plt.savefig('output/charts/threat_pie.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 1 saved: threat_pie.png")

    # ── Chart 2: Bytes sent by prediction ──
    plt.figure(figsize=(8, 5))
    colors = df['ml_prediction'].map({'normal': '#2ecc71', 'threat': '#e74c3c'})
    plt.bar(range(len(df)), df['bytes_sent'], color=colors)
    plt.title('📊 Bytes Sent per Connection')
    plt.xlabel('Connection #')
    plt.ylabel('Bytes Sent')
    plt.legend(handles=[
        plt.Rectangle((0,0),1,1, color='#e74c3c', label='Threat'),
        plt.Rectangle((0,0),1,1, color='#2ecc71', label='Normal')
    ])
    plt.savefig('output/charts/bytes_sent.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 2 saved: bytes_sent.png")

    # ── Chart 3: Protocol distribution ──
    plt.figure(figsize=(7, 5))
    protocol_counts = df['protocol'].value_counts()
    plt.bar(protocol_counts.index, protocol_counts.values, color='#3498db')
    plt.title('🌐 Protocol Distribution')
    plt.xlabel('Protocol')
    plt.ylabel('Count')
    plt.savefig('output/charts/protocols.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 3 saved: protocols.png")

    # ── Chart 4: Duration vs Bytes (scatter) ──
    plt.figure(figsize=(8, 5))
    colors = df['ml_prediction'].map({'normal': '#2ecc71', 'threat': '#e74c3c'})
    plt.scatter(df['duration'], df['bytes_sent'], c=colors, s=100, alpha=0.7)
    plt.title('⏱️ Duration vs Bytes Sent')
    plt.xlabel('Duration (seconds)')
    plt.ylabel('Bytes Sent')
    plt.savefig('output/charts/duration_scatter.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 4 saved: duration_scatter.png")

    print("\n📁 All charts saved to output/charts/")