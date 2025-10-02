import base64
from pathlib import Path

# Read the PNG files and convert to base64
def image_to_base64(image_path):
    with open(image_path, 'rb') as img_file:
        return base64.b64encode(img_file.read()).decode()

viz_1_base64 = image_to_base64('viz_1_shift_preference.png')
viz_2_base64 = image_to_base64('viz_2_worklife_balance.png')
viz_3_base64 = image_to_base64('viz_3_retention_risk.png')
viz_4_base64 = image_to_base64('viz_4_recommendation_scores.png')
viz_5_base64 = image_to_base64('viz_5_current_satisfaction.png')
viz_6_base64 = image_to_base64('viz_6_gap_coverage.png')

# Try to read logo if it exists
try:
    logo_base64 = image_to_base64('liberty_forge_logo.png')
    logo_html = f'<img src="data:image/png;base64,{logo_base64}" alt="Liberty Forge Analytics, LLC" style="max-width: 500px; height: auto;">'
except:
    logo_html = '<p style="color: #003366; font-size: 20px; font-weight: bold;">[Liberty Forge Analytics, LLC Logo]</p>'

# Create the portfolio HTML (Powell PD references removed/generalized)
html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Law Enforcement Shift Scheduling Survey - Executive Report</title>
    <style>
        @media print {{
            @page {{
                margin: 0.75in;
                size: letter;
            }}

            body {{
                margin: 0;
                padding: 0;
                background: white !important;
            }}

            header, footer {{ display: none; }}
            .no-print {{ display: none; }}
            .page-break {{
                page-break-before: always;
                break-before: always;
            }}

            * {{
                -webkit-print-color-adjust: exact !important;
                print-color-adjust: exact !important;
                color-adjust: exact !important;
            }}

            .header {{
                background: #003366 !important;
                -webkit-print-color-adjust: exact;
                page-break-inside: avoid;
            }}

            .chart-image {{
                page-break-inside: avoid;
                max-width: 100%;
            }}

            .visualization-section {{
                page-break-inside: avoid;
                margin-bottom: 20px;
            }}

            h1, h2, h3, h4 {{
                page-break-after: avoid;
                break-after: avoid;
            }}

            .finding-card {{
                page-break-inside: avoid;
                break-inside: avoid;
            }}

            .key-findings {{
                page-break-inside: auto;
            }}

            .insights {{
                page-break-inside: avoid;
                break-inside: avoid;
            }}

            .comment-card {{
                page-break-inside: avoid;
                break-inside: avoid;
            }}

            table {{
                page-break-inside: avoid;
                break-inside: avoid;
            }}

            .executive-summary {{
                margin-bottom: 15px;
            }}

            .visualization-section {{
                padding: 15px;
            }}

            .cover-page {{
                page-break-after: always;
                min-height: 100vh;
            }}
        }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 1400px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
            line-height: 1.6;
        }}

        .cover-page {{
            background: white;
            padding: 60px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            text-align: center;
            min-height: 800px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }}

        .logo-section {{
            margin-bottom: 60px;
        }}

        .logo-section img {{
            max-width: 500px;
            height: auto;
        }}

        .cover-title {{
            color: #003366;
            font-size: 42px;
            font-weight: 700;
            margin: 40px 0 20px 0;
        }}

        .cover-subtitle {{
            color: #666;
            font-size: 28px;
            margin: 20px 0;
        }}

        .cover-client {{
            color: #003366;
            font-size: 32px;
            font-weight: 600;
            margin: 40px 0 20px 0;
        }}

        .cover-date {{
            color: #666;
            font-size: 20px;
            margin: 20px 0;
        }}

        .header {{
            background: linear-gradient(135deg, #003366 0%, #004080 100%);
            color: white;
            padding: 40px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}

        .header h1 {{
            margin: 0 0 10px 0;
            font-size: 36px;
            font-weight: 700;
        }}

        .header h2 {{
            margin: 0 0 15px 0;
            font-size: 24px;
            font-weight: 400;
            opacity: 0.95;
        }}

        .header p {{
            margin: 5px 0;
            font-size: 16px;
            opacity: 0.9;
        }}

        .branding {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 20px;
            padding-top: 20px;
            border-top: 2px solid rgba(255,255,255,0.3);
        }}

        .branding-left {{
            font-size: 14px;
        }}

        .branding-right {{
            text-align: right;
        }}

        .branding-right .company-name {{
            font-size: 18px;
            font-weight: 700;
            color: #FFB81C;
        }}

        .branding-right .tagline {{
            font-size: 12px;
            font-style: italic;
            opacity: 0.9;
        }}

        .executive-summary {{
            background: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .executive-summary h2 {{
            color: #003366;
            border-bottom: 3px solid #FFB81C;
            padding-bottom: 10px;
            margin-top: 0;
        }}

        .key-findings {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}

        .finding-card {{
            background: #f8f9fa;
            border-left: 5px solid #004080;
            padding: 20px;
            border-radius: 5px;
        }}

        .finding-card.critical {{
            border-left-color: #c62828;
            background: #ffebee;
        }}

        .finding-card.positive {{
            border-left-color: #2e7d32;
            background: #e8f5e9;
        }}

        .finding-card.warning {{
            border-left-color: #f57f17;
            background: #fff9c4;
        }}

        .finding-card h3 {{
            margin-top: 0;
            color: #333;
            font-size: 18px;
        }}

        .finding-card .stat {{
            font-size: 32px;
            font-weight: bold;
            color: #003366;
            margin: 10px 0;
        }}

        .finding-card.critical .stat {{
            color: #c62828;
        }}

        .finding-card.positive .stat {{
            color: #2e7d32;
        }}

        .finding-card.warning .stat {{
            color: #f57f17;
        }}

        .visualization-section {{
            background: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .visualization-section h2 {{
            color: #003366;
            margin-top: 0;
        }}

        .viz-container {{
            margin: 20px 0;
        }}

        .chart-image {{
            width: 100%;
            max-width: 100%;
            height: auto;
            border-radius: 5px;
        }}

        .insights {{
            background: #e3f2fd;
            border-left: 4px solid #1976d2;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
        }}

        .insights h4 {{
            margin-top: 0;
            color: #1565c0;
        }}

        .insights ul {{
            margin: 10px 0;
            padding-left: 20px;
        }}

        .footer {{
            text-align: center;
            padding: 20px;
            color: #666;
            font-size: 14px;
            border-top: 2px solid #ddd;
            margin-top: 30px;
        }}

        .methodology {{
            background: #fff9c4;
            border: 2px solid #fbc02d;
            padding: 20px;
            border-radius: 8px;
            margin: 20px 0;
        }}

        .methodology h3 {{
            margin-top: 0;
            color: #f57f17;
        }}

        .note-box {{
            background: #e3f2fd;
            border: 2px solid #1976d2;
            padding: 15px;
            border-radius: 8px;
            margin: 15px 0;
        }}

        .note-box strong {{
            color: #1565c0;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}

        thead tr {{
            background: #003366;
            color: white;
        }}

        th {{
            padding: 12px;
            text-align: left;
        }}

        td {{
            padding: 12px;
            border: 1px solid #ddd;
        }}

        tbody tr:nth-child(odd) {{
            background: #f9f9f9;
        }}

        .comments-section {{
            background: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .comment-card {{
            background: #f8f9fa;
            border-left: 4px solid #004080;
            padding: 20px;
            margin: 20px 0;
            border-radius: 5px;
        }}

        .comment-card h4 {{
            color: #003366;
            margin-top: 0;
            font-size: 16px;
        }}

        .comment-text {{
            color: #333;
            line-height: 1.8;
            margin: 10px 0;
        }}

        .comment-label {{
            font-weight: 600;
            color: #555;
            margin-top: 15px;
            margin-bottom: 5px;
        }}
    </style>
</head>
<body>
    <!-- COVER PAGE -->
    <div class="cover-page">
        <div class="logo-section">
            <p style="color: #999; font-size: 14px; margin-bottom: 20px;">Portfolio Sample - Prepared by:</p>
            {logo_html}
        </div>

        <div class="cover-title">
            Shift Scheduling Survey
        </div>

        <div class="cover-subtitle">
            Executive Analysis Report
        </div>

        <div class="cover-client">
            Law Enforcement Agency
        </div>

        <div class="cover-date">
            2025 Case Study
        </div>

        <div style="margin-top: 60px; color: #999; font-size: 14px;">
            <p>Survey Responses: 10 Officers</p>
            <p>Blind Survey Study</p>
        </div>
    </div>

    <div class="page-break"></div>

    <!-- EXECUTIVE SUMMARY - METHODOLOGY -->
    <div class="executive-summary">
        <h2>Executive Summary: Survey Methodology</h2>

        <h3 style="color: #003366;">Blind Survey Study</h3>
        <p>This report presents findings from a <strong>blind survey study</strong> conducted for a law enforcement agency to assess officer preferences regarding shift scheduling options. The blind survey methodology was employed to ensure unbiased, candid responses from participating officers.</p>

        <h4 style="color: #003366; margin-top: 30px;">What is a Blind Survey Study?</h4>
        <p>A blind survey study is a research methodology where respondents provide anonymous feedback without fear of identification or attribution. This approach yields more honest and accurate data, particularly when surveying sensitive workplace topics such as job satisfaction, retention concerns, and management decisions.</p>

        <h4 style="color: #003366; margin-top: 30px;">Key Methodology Features:</h4>
        <ul>
            <li><strong>Anonymous Participation:</strong> Officers initially provided names for data verification purposes only. Upon completion of quality checks, all identifying information was permanently removed and replaced with randomly assigned numbers (using random number generator) to ensure complete anonymity in the final dataset</li>
            <li><strong>Data Verification Process:</strong> Survey administrator reviewed responses for data quality and consistency prior to anonymization</li>
            <li><strong>Independent Analysis:</strong> Survey administered and analyzed by Liberty Forge Analytics, LLC, with names scrubbed before final analysis to protect officer confidentiality</li>
            <li><strong>Comprehensive Assessment:</strong> Survey covered multiple dimensions including work/life balance, retention risk, job satisfaction, and operational concerns</li>
            <li><strong>Quantitative and Qualitative Data:</strong> Combined structured rating questions with open-ended comment fields for comprehensive insights</li>
            <li><strong>Comparative Analysis:</strong> Officers evaluated three different schedule types (8-hour, 10-hour, 12-hour) to enable direct comparison</li>
        </ul>

        <h4 style="color: #003366; margin-top: 30px;">Why Blind Surveys Matter:</h4>
        <div class="note-box">
            <p><strong>Traditional surveys</strong> where respondents can be identified often suffer from:</p>
            <ul>
                <li>Response bias (answering what they think leadership wants to hear)</li>
                <li>Fear of retaliation or judgment</li>
                <li>Incomplete honesty on sensitive topics like retention and job satisfaction</li>
            </ul>

            <p style="margin-top: 15px;"><strong>Blind surveys</strong> provide:</p>
            <ul>
                <li>Honest feedback on sensitive topics (e.g., "likelihood to leave" if schedule changes)</li>
                <li>Genuine assessment of morale and job satisfaction</li>
                <li>Candid comments about operational concerns</li>
                <li>Data leadership can trust for critical decision-making</li>
            </ul>
        </div>

        <h4 style="color: #003366; margin-top: 30px;">Survey Scope:</h4>
        <table style="margin-top: 20px;">
            <thead>
                <tr>
                    <th>Parameter</th>
                    <th>Details</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Total Respondents</strong></td>
                    <td>10 officers (final count)</td>
                </tr>
                <tr>
                    <td><strong>Survey Period</strong></td>
                    <td>2025</td>
                </tr>
                <tr>
                    <td><strong>Schedule Types Evaluated</strong></td>
                    <td>8-hour (5 days), 10-hour (4 days, current), 12-hour (3-4-4-3, previous)</td>
                </tr>
                <tr>
                    <td><strong>Anonymity Method</strong></td>
                    <td>Random number assignment (names removed after data verification)</td>
                </tr>
                <tr>
                    <td><strong>Response Rate Context</strong></td>
                    <td>2 respondents are academy recruits (limited experience with schedules)</td>
                </tr>
            </tbody>
        </table>

        <h4 style="color: #003366; margin-top: 30px;">Important Note on Current Schedule Responses:</h4>
        <p><strong>Context for interpreting 10-hour schedule data:</strong> Officers are currently working 4-day, 10-hour shifts. Responses indicating "No Change" for work/life balance or "Neutral/Undecided" for likelihood to leave represent <em>baseline status quo</em> rather than preference or satisfaction. These responses simply reflect the current state.</p>
        <p>The <strong>meaningful comparative data</strong> comes from responses about <em>changing</em> to different schedules:</p>
        <ul>
            <li><strong>8-hour schedule:</strong> Strong negative reactions (70% worse work/life balance, 60% likely to leave)</li>
            <li><strong>12-hour schedule:</strong> Strong positive reactions (60% significantly better work/life balance, 90% unlikely to leave)</li>
            <li><strong>Officer preference:</strong> When asked directly which schedule they prefer, 60% chose 12-hour shifts vs. 0% for 8-hour shifts</li>
        </ul>
        <p>This baseline effect is standard in survey research - the current state serves as the neutral reference point for evaluating proposed changes.</p>

        <div class="methodology" style="margin-top: 30px;">
            <h3>About Liberty Forge Analytics, LLC</h3>
            <p><strong>Liberty Forge Analytics, LLC</strong> specializes in data-driven solutions for public safety organizations. Our mission is to provide <em>"Custom Analytics for the Backbone of America"</em> – delivering actionable insights that support law enforcement agencies, first responders, and public servants.</p>
            <p>As a boutique analytics firm with law enforcement expertise, Liberty Forge Analytics employs rigorous research methodologies, including blind survey studies, to ensure clients receive honest, unbiased feedback that drives informed decision-making.</p>
        </div>
    </div>

    <div class="page-break"></div>

    <div class="header">
        <h1>Law Enforcement Agency</h1>
        <h2>Shift Scheduling Survey - Data Analysis</h2>
        <p><strong>Report Type:</strong> Portfolio Case Study</p>
        <p><strong>Survey Responses:</strong> 10 Officers</p>

        <div class="branding">
            <div class="branding-left">
                <strong>Study Period:</strong> 2025
            </div>
            <div class="branding-right">
                <div class="company-name">Liberty Forge Analytics, LLC</div>
                <div class="tagline">Custom Analytics for the Backbone of America</div>
            </div>
        </div>
    </div>

    <div class="executive-summary">
        <h2>Key Findings Summary</h2>

        <div class="note-box">
            <strong>Important Note:</strong> Of the 10 respondents, 2 are academy recruits who have not yet worked any of the discussed shift schedules. Their responses reflect anticipated preferences rather than lived experience. This report includes all responses but acknowledges this limitation.
        </div>

        <h3 style="color: #003366; margin-top: 30px;">Critical Findings</h3>

        <div class="key-findings">
            <div class="finding-card positive">
                <h3>Officer Preference</h3>
                <div class="stat">60%</div>
                <p><strong>6 out of 10 officers</strong> prefer returning to the 12-hour shift schedule (3-4-4-3 rotation)</p>
            </div>

            <div class="finding-card critical">
                <h3>⚠️ Critical Retention Risk</h3>
                <div class="stat">60%</div>
                <p><strong>6 officers</strong> indicated they are likely to seek employment elsewhere if moved to 8-hour shifts</p>
            </div>

            <div class="finding-card positive">
                <h3>12-Hour Schedule Retention</h3>
                <div class="stat">90%</div>
                <p><strong>9 out of 10 officers</strong> are unlikely to leave if department implements 12-hour schedule</p>
            </div>

            <div class="finding-card warning">
                <h3>Hidden 12-Hour Shifts</h3>
                <div class="stat">60%</div>
                <p><strong>24 out of 40 departmental shifts per week</strong> are worked as 12-hour shifts instead of scheduled 10-hour shifts - without the 3-4-4-3 rotation's days off benefit</p>
            </div>

            <div class="finding-card positive">
                <h3>Work/Life Balance - 12hr</h3>
                <div class="stat">60%</div>
                <p><strong>6 officers</strong> believe 12-hour shifts would significantly improve work/life balance</p>
            </div>

            <div class="finding-card critical">
                <h3>Work/Life Balance - 8hr</h3>
                <div class="stat">70%</div>
                <p><strong>7 officers</strong> believe 8-hour shifts would significantly worsen work/life balance</p>
            </div>

            <div class="finding-card warning">
                <h3>Consistent Partnerships Matter</h3>
                <div class="stat">60%</div>
                <p><strong>6 officers oppose staggered schedules</strong> - officers want consistent shift partners for safety and teamwork</p>
            </div>
        </div>
    </div>

    <div class="page-break"></div>

    <div class="visualization-section">
        <h2>1. Officer Shift Preference Distribution</h2>
        <div class="viz-container">
            <img src="data:image/png;base64,{viz_1_base64}" class="chart-image" alt="Officer Shift Preference Distribution">
        </div>
        <div class="insights">
            <h4>Key Insights:</h4>
            <ul>
                <li>Clear majority (60%) prefer 12-hour shifts over current 10-hour schedule</li>
                <li>No officers selected 8-hour shifts as preferred option</li>
                <li>Officers favor schedules with more consecutive days off</li>
                <li>Previous 12-hour schedule has demonstrated operational viability</li>
            </ul>
        </div>
    </div>

    <div class="page-break"></div>

    <div class="visualization-section">
        <h2>2. Work/Life Balance Impact by Schedule Type</h2>
        <div class="viz-container">
            <img src="data:image/png;base64,{viz_2_base64}" class="chart-image" alt="Work/Life Balance Impact">
        </div>
        <div class="insights">
            <h4>Key Insights:</h4>
            <ul>
                <li><strong>8-hour schedule:</strong> 70% expect significantly worse work/life balance</li>
                <li><strong>10-hour schedule (current):</strong> Baseline/status quo, not an endorsement</li>
                <li><strong>12-hour schedule:</strong> 90% expect better or significantly better work/life balance</li>
                <li>Longer shifts with more consecutive days off correlate with perceived better work/life balance</li>
            </ul>
        </div>
    </div>

    <div class="page-break"></div>

    <div class="visualization-section" style="border: 3px solid #c62828;">
        <h2 style="color: #c62828;">3. ⚠️ RETENTION RISK ANALYSIS (CRITICAL)</h2>
        <div class="viz-container">
            <img src="data:image/png;base64,{viz_3_base64}" class="chart-image" alt="Retention Risk Analysis">
        </div>
        <div class="insights" style="background: #ffebee; border-left-color: #c62828;">
            <h4 style="color: #c62828;">Critical Insights:</h4>
            <ul>
                <li><strong>8-hour schedule poses severe retention risk:</strong> 60% likely to leave</li>
                <li><strong>12-hour schedule enhances retention:</strong> 90% unlikely to leave - strongest retention</li>
                <li><strong>Financial Impact:</strong> Replacing officers costs $50,000-$100,000+ per position</li>
            </ul>
        </div>
    </div>

    <div class="page-break"></div>

    <div class="visualization-section">
        <h2>4. Department Recommendation Scores by Schedule</h2>
        <div class="viz-container">
            <img src="data:image/png;base64,{viz_4_base64}" class="chart-image" alt="Department Recommendation Scores">
        </div>
        <div class="insights">
            <h4>Key Insights:</h4>
            <ul>
                <li><strong>8-hour schedule:</strong> Majority unlikely to recommend department</li>
                <li><strong>12-hour schedule:</strong> Majority would recommend - recruitment advantage</li>
                <li>Schedule type directly impacts recruitment ability</li>
            </ul>
        </div>
    </div>

    <div class="page-break"></div>

    <div class="visualization-section">
        <h2>5. Current Satisfaction with 10-Hour Schedule</h2>
        <div class="viz-container">
            <img src="data:image/png;base64,{viz_5_base64}" class="chart-image" alt="Current Satisfaction">
        </div>
        <div class="insights">
            <h4>Key Insights:</h4>
            <ul>
                <li>60% of departmental shifts are already worked as 12-hour shifts</li>
                <li>Officers can be satisfied with current schedule while preferring a better option</li>
                <li>Current schedule maintains baseline morale but doesn't maximize officer preference</li>
            </ul>
        </div>
    </div>

    <div class="page-break"></div>

    <div class="visualization-section">
        <h2>6. How Many 12-Hour Shifts Are Officers Working Per Week?</h2>
        <p style="background: #fff3cd; border-left: 4px solid #ff8c00; padding: 15px; margin: 15px 0; border-radius: 4px;">
            <strong>Understanding Gap Coverage:</strong> Officers work 4 shifts per week on a 10-hour schedule. Gap coverage extends shifts to 12 hours. This chart shows frequency of 12-hour shifts.
        </p>
        <div class="viz-container">
            <img src="data:image/png;base64,{viz_6_base64}" class="chart-image" alt="Gap Coverage Analysis">
        </div>
        <div class="insights">
            <h4>Key Insights:</h4>
            <ul>
                <li><strong>40% of officers</strong> work all 4 shifts as 12-hour shifts every week</li>
                <li><strong>70% of officers</strong> work 2+ twelve-hour shifts per week</li>
                <li><strong>Current system:</strong> Officers work 12-hour shifts on 4-day rotation without proper days off</li>
                <li><strong>Implication:</strong> Formalizing 12-hour shifts would provide proper rotation benefits</li>
            </ul>
        </div>
    </div>

    <div class="page-break"></div>

    <div class="executive-summary">
        <h2>Recommendations</h2>

        <div class="finding-card critical">
            <h3>🚫 DO NOT Implement 8-Hour Shifts</h3>
            <p>The data clearly shows catastrophic impacts:</p>
            <ul>
                <li>60% retention risk - potential loss of 6 officers</li>
                <li>70% report significantly worse work/life balance</li>
                <li>Zero officers prefer this schedule</li>
                <li><strong>Estimated Cost Impact:</strong> $300,000-$600,000 in turnover costs</li>
            </ul>
        </div>

        <div class="finding-card positive">
            <h3>✅ RECOMMENDED: Implement 12-Hour Shifts (3-4-4-3)</h3>
            <p>Strong data support for this schedule:</p>
            <ul>
                <li>60% officer preference (clear majority - 6 officers)</li>
                <li>90% retention security - 9 out of 10 officers will stay</li>
                <li>60% report significantly better work/life balance</li>
                <li>Demonstrated operational success (previously used)</li>
                <li><strong>Officers already working 12-hour shifts</strong> - formalizing provides proper rotation</li>
            </ul>
        </div>

        <div class="finding-card" style="border-left-color: #f57f17; background: #fff9c4;">
            <h3>⚠️ Not Recommended: Maintain 10-Hour Shifts</h3>
            <p>Maintaining status quo perpetuates current problems:</p>
            <ul>
                <li><strong>Perpetuates Inequity:</strong> 60% of shifts worked as 12-hour without rotation benefits</li>
                <li><strong>Ignores Officer Preference:</strong> Only 40% prefer current schedule</li>
                <li><strong>Misses Retention Opportunity:</strong> 70% vs. 90% retention</li>
            </ul>
        </div>
    </div>

    <div class="page-break"></div>

    <div class="footer">
        <p><strong>Law Enforcement Shift Scheduling Survey</strong></p>
        <p><strong>Executive Analysis Report - Portfolio Case Study</strong></p>
        <p><strong>Prepared by:</strong> Liberty Forge Analytics, LLC</p>
        <p><strong>Survey Conducted Using:</strong> Jotform</p>
        <p><strong>Sample Size:</strong> 10 officers</p>
        <p><em>All visualizations created using Plotly for interactive data exploration</em></p>
        <p><em>Blind survey methodology ensures anonymous, candid feedback</em></p>
        <p style="margin-top: 15px; font-size: 12px; color: #999;">
            © 2025 Liberty Forge Analytics, LLC. Portfolio demonstration of blind survey methodology and data analysis for law enforcement scheduling decisions.
        </p>
        <p style="font-size: 12px; color: #999;">
            Liberty Forge Analytics, LLC - Custom Analytics for the Backbone of America
        </p>
    </div>
</body>
</html>"""

# Write the portfolio HTML file
with open('Law_Enforcement_Shift_Survey_Portfolio.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("[OK] Created portfolio HTML: Law_Enforcement_Shift_Survey_Portfolio.html")
print("All references to Powell PD removed - ready for GitHub/website!")
print("This version shows your methodology and analytical capabilities without client-specific details.")