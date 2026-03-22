from collectors.news_collector_2 import collect_news
from collectors.market_collector_nse import get_market_data
from agents.analyst_agent import analyze
from collectors.data_collector import run_collection

companies = {
    "TCS":"TCS.NS",
    #"Apple":"AAPL",
    #"Tesla":"TSLA"
}






def run_pipeline():

    for company,ticker in companies.items():

        print("Analyzing:",company)
        
        # Pass dynamic inputs from your other script
        results = run_collection({ticker}, {company})

        print(results)
        
        sys. exit()
        
        news = collect_news(company)

        market_data = get_market_data(ticker)

        report = analyze(company,news,market_data)

        with open(f"reports/{company}.txt","w") as f:
            f.write(report)

        print("Report saved")

run_pipeline()