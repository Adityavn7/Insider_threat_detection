import pandas as pd
from fpdf import FPDF

def generate_report():
    df = pd.read_csv("alerts.csv")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Insider Threat Incident Report", ln=True, align='C')
    pdf.ln(10)

    for idx, row in df.iterrows():
        pdf.cell(0, 10, txt=f"User: {row['user']}, Time: {row['timestamp']}, IP: {row['ip']}, Status: {row['status']}", ln=True)

    pdf.output("incident_report.pdf")
    print("✅ Incident report PDF generated!")

if __name__ == "__main__":
    generate_report()
