def generate_report(insights, creatives):
    report = "# Facebook Ads Performance Report\n\n"
    report += "## Key Insights\n"
    for i in insights:
        report += f"- {i}\n"

    report += "\n## Recommended Creatives\n"
    for c in creatives:
        report += f"- **{c['headline']}** ({c['creative_type']}) → {c['cta']}\n"

    report += "\n## Conclusion\nOptimizing creatives based on performance insights can significantly improve ROAS."

    return report
