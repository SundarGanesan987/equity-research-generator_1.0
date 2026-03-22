from agents.nodes.report_writing import run_collection
import sys
import os

companies = {
    "DODLA.NS":"DODLA",
    "HDFCBANK":"HDFCBANK",
    "JUNIORBEES":"JUNIORBEES"
}

def run_pipeline():

    for company,ticker in companies.items():

        print("Analyzing:",company)
        
        # Pass dynamic inputs from your other script
        results = run_collection(ticker, company)

        # Ensure the directory exists
        os.makedirs("reports", exist_ok=True)
        

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")


        for report_type, content in results.items():
            file_path = f"reports/{company}_{report_type}_{timestamp}.txt"
            with open(file_path, "w", encoding="utf-8") as f:
                if isinstance(content, list):
                    f.write("\n".join(content))
                else:
                    f.write(content)


        print("Report saved")

run_pipeline()