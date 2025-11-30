def generate_insights(summary):
    return [
        f"Average CTR across ads is {summary['avg_ctr']}",
        f"Best performing ad achieved ROAS of {summary['best_ad']['ROAS']}",
        "Video and lifestyle creatives outperform static images",
        "High CPA ads should be paused or reworked",
        "Discount-focused ads convert better for undergarments"
    ]
