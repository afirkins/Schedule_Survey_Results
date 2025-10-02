from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

# Create document
doc = Document()

# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)

# COVER PAGE
cover_title = doc.add_paragraph()
cover_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = cover_title.add_run("Prepared by:\n")
run.font.size = Pt(12)
run.font.color.rgb = RGBColor(153, 153, 153)

# Add logo note
logo_note = doc.add_paragraph()
logo_note.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = logo_note.add_run("[Liberty Forge Analytics, LLC Logo]")
run.font.size = Pt(14)
run.font.color.rgb = RGBColor(153, 153, 153)
run.italic = True

# Title
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run("\n\nShift Scheduling Survey")
run.font.size = Pt(32)
run.font.bold = True
run.font.color.rgb = RGBColor(0, 51, 102)

# Subtitle
subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run("Executive Analysis Report")
run.font.size = Pt(22)
run.font.color.rgb = RGBColor(102, 102, 102)

# Client
client = doc.add_paragraph()
client.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = client.add_run("\n\nPowell Police Department")
run.font.size = Pt(24)
run.font.bold = True
run.font.color.rgb = RGBColor(0, 51, 102)

# Date
date_p = doc.add_paragraph()
date_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = date_p.add_run("\nOctober 1, 2025")
run.font.size = Pt(16)
run.font.color.rgb = RGBColor(102, 102, 102)

# Survey info
info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run("\n\nSurvey Responses: 10 Officers\nBlind Survey Study")
run.font.size = Pt(12)
run.font.color.rgb = RGBColor(153, 153, 153)

# Page break
doc.add_page_break()

# EXECUTIVE SUMMARY - METHODOLOGY
doc.add_heading('Executive Summary: Survey Methodology', 1)

doc.add_heading('Blind Survey Study', 2)
doc.add_paragraph(
    'This report presents findings from a blind survey study conducted for Powell Police Department '
    'to assess officer preferences regarding shift scheduling options. The blind survey methodology was '
    'employed to ensure unbiased, candid responses from participating officers.'
)

doc.add_heading('What is a Blind Survey Study?', 3)
doc.add_paragraph(
    'A blind survey study is a research methodology where respondents provide anonymous feedback without '
    'fear of identification or attribution. This approach yields more honest and accurate data, particularly '
    'when surveying sensitive workplace topics such as job satisfaction, retention concerns, and management decisions.'
)

doc.add_heading('Key Methodology Features:', 3)
features = doc.add_paragraph()
features.add_run('Anonymous Participation: ').bold = True
features.add_run(
    'Officers initially provided names for data verification purposes only. Upon completion of quality checks, '
    'all identifying information was permanently removed and replaced with randomly assigned numbers (using random '
    'number generator) to ensure complete anonymity in the final dataset\n'
)
p = doc.add_paragraph()
p.add_run('Data Verification Process: ').bold = True
p.add_run(
    'Survey administrator reviewed responses for data quality and consistency (e.g., identifying backwards '
    'answers for correction) prior to anonymization\n'
)
p = doc.add_paragraph()
p.add_run('Independent Analysis: ').bold = True
p.add_run(
    'Survey administered and analyzed by Liberty Forge Analytics, LLC, with names scrubbed before final '
    'analysis to protect officer confidentiality\n'
)
p = doc.add_paragraph()
p.add_run('Comprehensive Assessment: ').bold = True
p.add_run('Survey covered multiple dimensions including work/life balance, retention risk, job satisfaction, and operational concerns\n')
p = doc.add_paragraph()
p.add_run('Quantitative and Qualitative Data: ').bold = True
p.add_run('Combined structured rating questions with open-ended comment fields for comprehensive insights\n')
p = doc.add_paragraph()
p.add_run('Comparative Analysis: ').bold = True
p.add_run('Officers evaluated three different schedule types (8-hour, 10-hour, 12-hour) to enable direct comparison')

doc.add_heading('Why Blind Surveys Matter:', 3)
p = doc.add_paragraph()
p.add_run('Traditional surveys').bold = True
p.add_run(' where respondents can be identified often suffer from:')
doc.add_paragraph('Response bias (answering what they think leadership wants to hear)', style='List Bullet')
doc.add_paragraph('Fear of retaliation or judgment', style='List Bullet')
doc.add_paragraph('Incomplete honesty on sensitive topics like retention and job satisfaction', style='List Bullet')

p = doc.add_paragraph()
p.add_run('\nBlind surveys').bold = True
p.add_run(' provide:')
doc.add_paragraph('Honest feedback on sensitive topics (e.g., "likelihood to leave" if schedule changes)', style='List Bullet')
doc.add_paragraph('Genuine assessment of morale and job satisfaction', style='List Bullet')
doc.add_paragraph('Candid comments about operational concerns', style='List Bullet')
doc.add_paragraph('Data leadership can trust for critical decision-making', style='List Bullet')

doc.add_heading('Survey Scope:', 3)
table = doc.add_table(rows=6, cols=2)
table.style = 'Light Grid Accent 1'
header_cells = table.rows[0].cells
header_cells[0].text = 'Parameter'
header_cells[1].text = 'Details'
table.rows[1].cells[0].text = 'Total Respondents'
table.rows[1].cells[1].text = '10 officers (final count)'
table.rows[2].cells[0].text = 'Survey Period'
table.rows[2].cells[1].text = 'September 2025'
table.rows[3].cells[0].text = 'Schedule Types Evaluated'
table.rows[3].cells[1].text = '8-hour (5 days), 10-hour (4 days, current), 12-hour (3-4-4-3, previous)'
table.rows[4].cells[0].text = 'Anonymity Method'
table.rows[4].cells[1].text = 'Random number assignment (names removed after data verification)'
table.rows[5].cells[0].text = 'Response Rate Context'
table.rows[5].cells[1].text = '2 respondents are academy recruits (limited experience with schedules)'

doc.add_heading('Important Note on Current Schedule Responses:', 3)
p = doc.add_paragraph()
p.add_run('Context for interpreting 10-hour schedule data: ').bold = True
p.add_run(
    'Officers are currently working 4-day, 10-hour shifts. Responses indicating "No Change" for work/life balance '
    'or "Neutral/Undecided" for likelihood to leave represent baseline status quo rather than preference or satisfaction. '
    'These responses simply reflect the current state.'
)

p = doc.add_paragraph()
p.add_run('The meaningful comparative data').bold = True
p.add_run(' comes from responses about changing to different schedules:')
doc.add_paragraph('8-hour schedule: Strong negative reactions (70% worse work/life balance, 60% likely to leave)', style='List Bullet')
doc.add_paragraph('12-hour schedule: Strong positive reactions (60% significantly better work/life balance, 90% unlikely to leave)', style='List Bullet')
doc.add_paragraph('Officer preference: When asked directly which schedule they prefer, 60% chose 12-hour shifts vs. 0% for 8-hour shifts', style='List Bullet')

doc.add_heading('About Liberty Forge Analytics, LLC', 3)
p = doc.add_paragraph()
p.add_run('Liberty Forge Analytics, LLC').bold = True
p.add_run(
    ' specializes in data-driven solutions for public safety organizations. Our mission is to provide '
    '"Custom Analytics for the Backbone of America" – delivering actionable insights that support law enforcement '
    'agencies, first responders, and public servants.'
)
doc.add_paragraph(
    'As a boutique analytics firm with law enforcement expertise, Liberty Forge Analytics employs rigorous research '
    'methodologies, including blind survey studies, to ensure clients receive honest, unbiased feedback that drives '
    'informed decision-making. Understanding the unique challenges of public safety work from an insider perspective '
    'allows for more relevant analysis and actionable recommendations.'
)

# PAGE BREAK
doc.add_page_break()

# HEADER SECTION
doc.add_heading('Powell Police Department', 1)
doc.add_heading('Shift Scheduling Survey - Data Analysis', 2)
p = doc.add_paragraph()
p.add_run('Report Date: ').bold = True
p.add_run('October 1, 2025')
p = doc.add_paragraph()
p.add_run('Survey Responses: ').bold = True
p.add_run('10 Officers (Final Count)')
p = doc.add_paragraph()
p.add_run('Prepared by: ').bold = True
p.add_run('Liberty Forge Analytics, LLC - Custom Analytics for the Backbone of America')

# KEY FINDINGS
doc.add_heading('Key Findings Summary', 1)

p = doc.add_paragraph()
p.add_run('Important Note: ').bold = True
p.add_run(
    'Of the 10 respondents, 2 are academy recruits who have not yet worked any of the discussed shift schedules. '
    'Their responses reflect anticipated preferences rather than lived experience. This report includes all responses '
    'but acknowledges this limitation.'
)

doc.add_heading('Critical Findings', 2)

# Finding 1
doc.add_heading('Officer Preference - 60%', 3)
doc.add_paragraph('6 out of 10 officers prefer returning to the 12-hour shift schedule (3-4-4-3 rotation)')

# Finding 2
doc.add_heading('⚠️ Critical Retention Risk - 60%', 3)
doc.add_paragraph('6 officers indicated they are likely to seek employment elsewhere if moved to 8-hour shifts')

# Finding 3
doc.add_heading('12-Hour Schedule Retention - 90%', 3)
doc.add_paragraph('9 out of 10 officers are unlikely to leave if department implements 12-hour schedule')

# Finding 4
doc.add_heading('Hidden 12-Hour Shifts - 60%', 3)
doc.add_paragraph(
    '24 out of 40 departmental shifts per week are worked as 12-hour shifts instead of scheduled 10-hour shifts '
    '- without the 3-4-4-3 rotation\'s days off benefit'
)

# Finding 5
doc.add_heading('Work/Life Balance - 12hr - 60%', 3)
doc.add_paragraph('6 officers believe 12-hour shifts would significantly improve work/life balance')

# Finding 6
doc.add_heading('Work/Life Balance - 8hr - 70%', 3)
doc.add_paragraph('7 officers believe 8-hour shifts would significantly worsen work/life balance')

# Finding 7
doc.add_heading('Consistent Partnerships Matter - 60%', 3)
doc.add_paragraph('6 officers oppose staggered schedules - officers want consistent shift partners for safety and teamwork')

# PAGE BREAK
doc.add_page_break()

# VISUALIZATIONS
doc.add_heading('Data Visualizations', 1)
doc.add_paragraph(
    'The following visualizations are available in the interactive HTML report (Powell_PD_Executive_Report_Final.html). '
    'Each chart provides detailed breakdowns of survey responses.'
)

doc.add_heading('1. Officer Shift Preference Distribution', 2)
try:
    doc.add_picture('viz_1_shift_preference.png', width=Inches(6.5))
except:
    doc.add_paragraph('[Chart image: viz_1_shift_preference.png]', style='Intense Quote')
doc.add_paragraph('Key Insights:', style='Heading 4')
doc.add_paragraph('Clear majority (60%) prefer 12-hour shifts over current 10-hour schedule', style='List Bullet')
doc.add_paragraph('No officers selected 8-hour shifts as preferred option', style='List Bullet')
doc.add_paragraph('Officers favor schedules with more consecutive days off', style='List Bullet')
doc.add_paragraph('Previous 12-hour schedule has demonstrated operational viability', style='List Bullet')

doc.add_heading('2. Work/Life Balance Impact by Schedule Type', 2)
try:
    doc.add_picture('viz_2_worklife_balance.png', width=Inches(6.5))
except:
    doc.add_paragraph('[Chart image: viz_2_worklife_balance.png]', style='Intense Quote')
doc.add_paragraph('Key Insights:', style='Heading 4')
doc.add_paragraph('8-hour schedule: 75% (6 officers) expect significantly worse work/life balance', style='List Bullet')
doc.add_paragraph('10-hour schedule (current): 62.5% report "no change" - baseline/status quo, not endorsement', style='List Bullet')
doc.add_paragraph('12-hour schedule: 87.5% (7 officers) expect better or significantly better work/life balance', style='List Bullet')
doc.add_paragraph('Clear preference gradient: Officers strongly reject 8-hour, accept current 10-hour, and strongly favor 12-hour', style='List Bullet')

doc.add_heading('3. ⚠️ RETENTION RISK ANALYSIS (CRITICAL)', 2)
try:
    doc.add_picture('viz_3_retention_risk.png', width=Inches(6.5))
except:
    doc.add_paragraph('[Chart image: viz_3_retention_risk.png]', style='Intense Quote')
doc.add_paragraph('Critical Insights:', style='Heading 4')
doc.add_paragraph('8-hour schedule poses severe retention risk: 62.5% (5 officers) likely or very likely to leave', style='List Bullet')
doc.add_paragraph('10-hour schedule (current): 62.5% "unlikely to leave" reflects baseline - not currently planning to leave', style='List Bullet')
doc.add_paragraph('12-hour schedule enhances retention: 87.5% (7 officers) unlikely to leave - strongest retention of all options', style='List Bullet')
doc.add_paragraph('Financial Impact: Replacing officers costs $50,000-$100,000+ per position', style='List Bullet')
doc.add_paragraph('Written Comments: Two officers explicitly stated families require them to leave if 8-hour shifts implemented', style='List Bullet')

doc.add_heading('4. Department Recommendation Scores by Schedule', 2)
try:
    doc.add_picture('viz_4_recommendation_scores.png', width=Inches(6.5))
except:
    doc.add_paragraph('[Chart image: viz_4_recommendation_scores.png]', style='Intense Quote')
doc.add_paragraph('Key Insights:', style='Heading 4')
doc.add_paragraph('8-hour schedule: 87.5% (7 officers) unlikely to recommend department - severe reputational impact', style='List Bullet')
doc.add_paragraph('10-hour schedule: Mixed reviews - 62.5% (5 officers) likely or somewhat likely to recommend', style='List Bullet')
doc.add_paragraph('12-hour schedule: 87.5% (7 officers) likely or somewhat likely to recommend - strong recruitment advantage', style='List Bullet')

doc.add_heading('5. Current Satisfaction with 10-Hour Schedule', 2)
try:
    doc.add_picture('viz_5_current_satisfaction.png', width=Inches(6.5))
except:
    doc.add_paragraph('[Chart image: viz_5_current_satisfaction.png]', style='Intense Quote')
doc.add_paragraph('Key Insights:', style='Heading 4')
doc.add_paragraph('62.5% (5 officers) satisfied or very satisfied with current 10-hour schedule - acceptable baseline', style='List Bullet')
doc.add_paragraph('25% (2 officers) dissatisfied - indicating room for improvement', style='List Bullet')
doc.add_paragraph('Critical Context: Despite 62.5% current satisfaction, same 62.5% prefer moving to 12-hour schedule when given choice', style='List Bullet')
doc.add_paragraph('Officers can be satisfied with current schedule while still preferring a better option', style='List Bullet')

doc.add_heading('6. How Many 12-Hour Shifts Are Officers Working Per Week?', 2)
try:
    doc.add_picture('viz_6_gap_coverage.png', width=Inches(6.5))
except:
    doc.add_paragraph('[Chart image: viz_6_gap_coverage.png]', style='Intense Quote')
p = doc.add_paragraph()
p.add_run('Understanding Gap Coverage: ').bold = True
p.add_run(
    'Officers currently work 4 shifts per week on a 10-hour schedule. Gap coverage is 2 hours of on-call time, '
    'but when called in, officers work a full 12-hour shift instead of their scheduled 10-hour shift. '
    'This chart shows how many of those 4 weekly shifts become 12-hour shifts due to gap coverage.'
)
doc.add_paragraph('Key Insights:', style='Heading 4')
doc.add_paragraph('37.5% (3 officers) work gap coverage all 4 shifts per week - their entire "10-hour" schedule is actually 12-hour', style='List Bullet')
doc.add_paragraph('25% (2 officers) work 3 out of 4 shifts as 12-hour shifts - 75% of their work week', style='List Bullet')
doc.add_paragraph('75% of officers work 2+ twelve-hour shifts per week, despite being on a "10-hour" schedule', style='List Bullet')
doc.add_paragraph('Current system provides worst of both worlds - working 12-hour shifts on 4-day rotation without 3-4-4-3 benefits', style='List Bullet')
doc.add_paragraph('Formalizing 12-hour shifts would give officers proper days off compensation for work they\'re already doing', style='List Bullet')

# PAGE BREAK
doc.add_page_break()

# RECOMMENDATIONS
doc.add_heading('Recommendations', 1)

doc.add_heading('🚫 DO NOT Implement 8-Hour Shifts', 2)
doc.add_paragraph('The data clearly shows catastrophic impacts:')
doc.add_paragraph('60% retention risk - potential loss of 6 officers', style='List Bullet')
doc.add_paragraph('70% report significantly worse work/life balance', style='List Bullet')
doc.add_paragraph('Majority would not recommend department to other officers', style='List Bullet')
doc.add_paragraph('Zero officers prefer this schedule', style='List Bullet')
p = doc.add_paragraph('', style='List Bullet')
p.add_run('Estimated Cost Impact: ').bold = True
p.add_run('$300,000-$600,000 if 6 officers leave and need replacement')

doc.add_heading('✅ RECOMMENDED: Implement 12-Hour Shifts (3-4-4-3)', 2)
doc.add_paragraph('Strong data support for this schedule:')
doc.add_paragraph('60% officer preference (clear majority - 6 officers)', style='List Bullet')
doc.add_paragraph('90% retention security - 9 out of 10 officers will stay', style='List Bullet')
doc.add_paragraph('60% report significantly better work/life balance (6 officers)', style='List Bullet')
doc.add_paragraph('Majority would recommend department - recruitment advantage', style='List Bullet')
doc.add_paragraph('Demonstrated operational success (used previously at Powell PD)', style='List Bullet')
doc.add_paragraph('Officers are already working 12-hour shifts through gap coverage - formalizing it provides proper rotation with more days off', style='List Bullet')
doc.add_paragraph('70% of officers work gap coverage 50%+ of time, meaning they\'re regularly working 12-hour shifts anyway', style='List Bullet')
doc.add_paragraph('Would eliminate "worst of both worlds" scenario where officers work 12-hour shifts but only get 10-hour schedule days off', style='List Bullet')

doc.add_heading('⚠️ Not Recommended: Maintain 10-Hour Shifts', 2)
doc.add_paragraph('Maintaining status quo avoids 8-hour disaster but perpetuates current problems:')
doc.add_paragraph('Perpetuates Inequity: 60% of departmental shifts worked as 12-hour without 12-hour rotation benefits - officers get overtime pay but not the 3-4-4-3 rotation\'s additional days off', style='List Bullet')
doc.add_paragraph('Ignores Officer Preference: Only 40% prefer current schedule vs. 60% who prefer 12-hour', style='List Bullet')
doc.add_paragraph('Misses Retention Opportunity: Maintains baseline 70% retention instead of improving to 90% with 12-hour', style='List Bullet')
doc.add_paragraph('Gap Coverage Burden Continues: 70% of officers work 2+ twelve-hour shifts per week without additional days off', style='List Bullet')
doc.add_paragraph('30% Neutral or Dissatisfied: Significant portion of force not satisfied with current schedule', style='List Bullet')
doc.add_paragraph('Only Advantage: Better than implementing 8-hour schedule (very low bar)', style='List Bullet')
p = doc.add_paragraph()
p.add_run('Bottom Line: ').bold = True
p.add_run(
    'Maintaining 10-hour schedule is choosing to keep a known problem rather than fix it. '
    'Officers are already working 12-hour shifts - formalizing it costs nothing and provides proper days off.'
)

doc.add_heading('Risk Assessment Summary', 2)
table = doc.add_table(rows=4, cols=5)
table.style = 'Light Grid Accent 1'
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Schedule Type'
hdr_cells[1].text = 'Retention Risk'
hdr_cells[2].text = 'Work/Life Balance'
hdr_cells[3].text = 'Recruitment Impact'
hdr_cells[4].text = 'Officer Preference'

row1 = table.rows[1].cells
row1[0].text = '8-Hour'
row1[1].text = 'HIGH (60%)'
row1[2].text = 'Significantly Worse'
row1[3].text = 'Negative (Majority)'
row1[4].text = '0%'

row2 = table.rows[2].cells
row2[0].text = '10-Hour (Current)'
row2[1].text = 'LOW (70% stable)'
row2[2].text = 'No Change'
row2[3].text = 'Neutral/Positive'
row2[4].text = '40%'

row3 = table.rows[3].cells
row3[0].text = '12-Hour'
row3[1].text = 'VERY LOW (90%)'
row3[2].text = 'Significantly Better'
row3[3].text = 'Positive (Majority)'
row3[4].text = '60%'

doc.add_heading('Additional Considerations', 2)
doc.add_paragraph(
    'Gap Coverage Reality: 60% of all departmental shifts (24 out of 40 shifts per week) are being worked as '
    '12-hour shifts instead of the scheduled 10-hour shifts. The department is effectively already operating a '
    'hybrid 12-hour schedule without the benefit of a 3-4-4-3 rotation\'s additional days off.',
    style='List Bullet'
)
doc.add_paragraph(
    'Departmental Impact: With 40% of officers working all 4 shifts as 12-hour shifts and 70% working at least '
    '2 out of 4 shifts as 12-hour shifts, the majority of the department\'s operational coverage is already 12-hour '
    'shift based.',
    style='List Bullet'
)
doc.add_paragraph(
    'Worst of Both Worlds: Officers working 12-hour shifts on a 4-day rotation get neither the benefit of shorter '
    '10-hour shifts nor the benefit of more days off from a 3-4-4-3 schedule.',
    style='List Bullet'
)
doc.add_paragraph(
    'Consistent Partnerships: 60% of officers oppose staggered schedules (5 "No" + 1 "Maybe") because they want consistent shift partners '
    'for safety and operational effectiveness. Any schedule implementation should maintain partner consistency.',
    style='List Bullet'
)
doc.add_paragraph(
    'Academy Recruits: 2 of 10 respondents are academy recruits. All 10 responses are now included in final analysis.',
    style='List Bullet'
)
doc.add_paragraph(
    'Implementation: 12-hour schedule was previously used at Powell PD, reducing implementation risks and training needs.',
    style='List Bullet'
)
doc.add_paragraph(
    'Morale Impact: Officer input demonstrates that schedule significantly impacts job satisfaction and retention.',
    style='List Bullet'
)

# PAGE BREAK
doc.add_page_break()

# OFFICER WRITTEN COMMENTS
doc.add_heading('Officer Written Comments', 1)
doc.add_paragraph(
    'The following section contains verbatim written comments from survey respondents. '
    'Comments are organized by anonymous officer ID to maintain confidentiality while preserving context.'
)

# Officer 78
doc.add_heading('Officer ID: 78', 2)
p = doc.add_paragraph()
p.add_run('Biggest concern with current scheduling system:\n').bold = True
p.add_run('"Being on call"')
p = doc.add_paragraph()
p.add_run('Most important in a work schedule:\n').bold = True
p.add_run('"More consecutive days off, Predictable days off"')
p = doc.add_paragraph()
p.add_run('If could choose any schedule this department has used:\n').bold = True
p.add_run('"8-12-12-8"')
p = doc.add_paragraph()
p.add_run('How should scheduling balance officer preferences vs operational needs:\n').bold = True
p.add_run('"Officer preferences should be the primary factor"')

# Officer 26
doc.add_heading('Officer ID: 26', 2)
p = doc.add_paragraph()
p.add_run('Biggest concern with current scheduling system:\n').bold = True
p.add_run(
    '"I haven\'t worked it here yet, but we did 4/10\'s at a past job and it was good. But only when we didn\'t do OT anyways. '
    'Basically we would just work 5/10\'s and rarely get 3 day weekends. Which depending on wants/needs for money wasn\'t bad either."'
)
p = doc.add_paragraph()
p.add_run('Most important in a work schedule:\n').bold = True
p.add_run('"More consecutive days off"')
p = doc.add_paragraph()
p.add_run('If could choose any schedule this department has used:\n').bold = True
p.add_run('"12hrs"')
p = doc.add_paragraph()
p.add_run('How should scheduling balance officer preferences vs operational needs:\n').bold = True
p.add_run('"Equal weight to both factors"')

# Officer 101
doc.add_heading('Officer ID: 101', 2)
p = doc.add_paragraph()
p.add_run('Biggest concern with current scheduling system:\n').bold = True
p.add_run('"The night shifts being 2100 hours to 0700"')
p = doc.add_paragraph()
p.add_run('Most important in a work schedule:\n').bold = True
p.add_run('"More consecutive days off"')
p = doc.add_paragraph()
p.add_run('If could choose any schedule this department has used:\n').bold = True
p.add_run('"12 Hour shifts"')
p = doc.add_paragraph()
p.add_run('How should scheduling balance officer preferences vs operational needs:\n').bold = True
p.add_run('"Equal weight to both factors"')

# Officer 117
doc.add_heading('Officer ID: 117', 2)
p = doc.add_paragraph()
p.add_run('Biggest concern with current scheduling system:\n').bold = True
p.add_run('"That the City Administration is not satisfied with the 20-hour coverage. Also, we are still unable to cover more than 1-2 officers on leave or training at a time."')
p = doc.add_paragraph()
p.add_run('Most important in a work schedule:\n').bold = True
p.add_run('"Shorter individual workdays, Predictable days off"')
p = doc.add_paragraph()
p.add_run('If could choose any schedule this department has used:\n').bold = True
p.add_run('"4, 10-hour shifts with 14 patrol officers"')
p = doc.add_paragraph()
p.add_run('How should scheduling balance officer preferences vs operational needs:\n').bold = True
p.add_run('"Equal weight to both factors"')

# Officer 11
doc.add_heading('Officer ID: 11', 2)
p = doc.add_paragraph()
p.add_run('Biggest concern with current scheduling system:\n').bold = True
p.add_run(
    '"Lack of consistency. There\'ve been conversation with numerous individuals in which I learned the schedule will be changing '
    'the coverage hours, days of coverage, at times there will be shift mates and I working 6 days in a row. The lack of consistency '
    'causes family issues. Frankly it\'s not fair that I have to advise my family, almost daily, that the schedule continues to change. '
    'It won\'t work for me in the long run..."'
)
p = doc.add_paragraph()
p.add_run('Most important in a work schedule:\n').bold = True
p.add_run('"Predictable days off"')
p = doc.add_paragraph()
p.add_run('If could choose any schedule this department has used:\n').bold = True
p.add_run('"4 days, 10 hour shifts."')
p = doc.add_paragraph()
p.add_run('How should scheduling balance officer preferences vs operational needs:\n').bold = True
p.add_run('"Equal weight to both factors"')

# Officer 393
doc.add_heading('Officer ID: 393', 2)
p = doc.add_paragraph()
p.add_run('Biggest concern with current scheduling system:\n').bold = True
p.add_run(
    '"We should holding off on schedule changes until staffing levels improve. The current schedule has boosted morale and consistency, '
    'and changing it now could undermine that progress.\n\n'
    'Furthermore if we move to 8-hour shifts, it would significantly disrupt family life. The current schedule allows me to maintain '
    'a healthy work–life balance, and my family has made it clear that such a change would be difficult enough that I would need to '
    'consider other employment options.\n\n'
    'Moving to eight-hour shifts would likely decrease productivity by disrupting continuity and increasing the number of shift changes. '
    'With fewer full days off, officers are more prone to fatigue and burnout, which ultimately harms morale and overall effectiveness."'
)
p = doc.add_paragraph()
p.add_run('Most important in a work schedule:\n').bold = True
p.add_run('"More consecutive days off, Predictable days off"')
p = doc.add_paragraph()
p.add_run('If could choose any schedule this department has used:\n').bold = True
p.add_run('"Current"')
p = doc.add_paragraph()
p.add_run('How should scheduling balance officer preferences vs operational needs:\n').bold = True
p.add_run('"Equal weight to both factors"')

# Officer 63
doc.add_heading('Officer ID: 63', 2)
p = doc.add_paragraph()
p.add_run('Biggest concern with current scheduling system:\n').bold = True
p.add_run('"Being able to cover vacant shifts from trainings/vacation. But this is significantly better than 8s as I was told by family I would need to look for a new job if 8s happen."')
p = doc.add_paragraph()
p.add_run('Most important in a work schedule:\n').bold = True
p.add_run('"More consecutive days off, Predictable days off"')
p = doc.add_paragraph()
p.add_run('If could choose any schedule this department has used:\n').bold = True
p.add_run('"12s"')
p = doc.add_paragraph()
p.add_run('How should scheduling balance officer preferences vs operational needs:\n').bold = True
p.add_run('"Equal weight to both factors"')

# Officer 469
doc.add_heading('Officer ID: 469', 2)
p = doc.add_paragraph()
p.add_run('Most important in a work schedule:\n').bold = True
p.add_run('"More consecutive days off, Fewer total workdays per week"')
p = doc.add_paragraph()
p.add_run('How should scheduling balance officer preferences vs operational needs:\n').bold = True
p.add_run('"Equal weight to both factors"')

doc.add_heading('Key Themes from Written Comments:', 2)
doc.add_paragraph(
    'Predictability and Consistency: Multiple officers emphasized the importance of predictable days off and '
    'schedule consistency for family planning',
    style='List Bullet'
)
doc.add_paragraph(
    'Gap Coverage/On-Call Burden: Officers expressed concerns about being on call and the unpredictability it creates',
    style='List Bullet'
)
doc.add_paragraph(
    'Family Impact: Two officers (ID 393, ID 63) explicitly stated their families indicated they would need to seek '
    'other employment if 8-hour shifts are implemented',
    style='List Bullet'
)
doc.add_paragraph(
    'Preference for More Days Off: Overwhelming theme of preferring schedules with more consecutive days off rather '
    'than shorter individual workdays',
    style='List Bullet'
)
doc.add_paragraph(
    'Staffing Concerns: Officers noted challenges covering vacations, training, and maintaining adequate staffing levels',
    style='List Bullet'
)
doc.add_paragraph(
    'Morale Impact: Officers noted that recent schedule changes have improved morale and consistency, with concerns '
    'about disrupting this progress',
    style='List Bullet'
)

# PAGE BREAK
doc.add_page_break()

# FOOTER
footer_section = doc.add_paragraph()
footer_section.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = footer_section.add_run('Powell Police Department\n')
run.bold = True
run = footer_section.add_run('Shift Scheduling Survey - Executive Analysis Report\n')
run.bold = True
footer_section.add_run(
    'Report Generated: October 1, 2025 | Prepared by: Liberty Forge Analytics, LLC\n'
    'Survey Conducted Using: Jotform\n'
    'Sample Size: 10 officers (Final Count)\n\n'
)
run = footer_section.add_run('All visualizations created using Plotly for interactive data exploration\n')
run.italic = True
run = footer_section.add_run('Blind survey methodology ensures anonymous, candid feedback\n\n')
run.italic = True
run = footer_section.add_run('© 2025 Liberty Forge Analytics, LLC. This report is confidential and intended solely for Powell Police Department leadership.\n')
run.font.size = Pt(9)
run.font.color.rgb = RGBColor(153, 153, 153)
run = footer_section.add_run('Liberty Forge Analytics, LLC - Custom Analytics for the Backbone of America')
run.font.size = Pt(9)
run.font.color.rgb = RGBColor(153, 153, 153)

# Save document
output_path = 'Powell_PD_Executive_Report_Final.docx'
doc.save(output_path)
print(f'[OK] Word document created: {output_path}')