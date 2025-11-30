import json
from data.agents.data_analyst_agent import analyze_data
from data.agents.insight_agent import generate_insights
from data.agents.creative_agent import generate_creatives
from data.agents.report_agent import generate_report


DATA_PATH = "data/synthetic_fb_ads_undergarments.csv"


summary = analyze_data(DATA_PATH)
insights = generate_insights(summary)
creatives = generate_creatives()
report = generate_report(insights, creatives)

with open("outputs/insights.json", "w") as f:
    json.dump(insights, f, indent=2)

with open("outputs/creatives.json", "w") as f:
    json.dump(creatives, f, indent=2)

with open("outputs/report.md", "w") as f:
    f.write(report)

print("✅ Analysis Completed. Outputs generated.")
