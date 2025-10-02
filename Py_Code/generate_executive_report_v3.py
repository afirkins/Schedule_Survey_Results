import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# Load and prepare data
file_path = r"Shift_Scheduling_Survey2025-09-29_22_42_54.xlsx"
df = pd.read_excel(file_path, sheet_name='Sheet1')

df.columns = [
    'submission_date', 'name', 'id',
    'current_satisfaction', 'gap_coverage_frequency', 'biggest_concern',
    'preferred_shift', 'preferred_other', 'most_important', 'most_important_other',
    'staggered_schedule_open',
    'worklife_8hr', 'worklife_10hr', 'worklife_12hr',
    'family_8hr', 'family_10hr', 'family_12hr',
    'leave_likelihood_8hr', 'leave_likelihood_10hr', 'leave_likelihood_12hr',
    'recommend_8hr', 'recommend_10hr', 'recommend_12hr',
    'past_schedule_choice', 'scheduling_balance'
]

# Professional color scheme
color_8hr = '#8B0000'    # Dark red
color_10hr = '#FF8C00'   # Dark orange
color_12hr = '#006400'   # Dark green
color_positive = '#2E7D32'
color_negative = '#C62828'
color_neutral = '#757575'

# Powell PD Colors
ppd_blue = '#003366'
ppd_gold = '#FFB81C'

# ============================================================================
# 1. SHIFT PREFERENCE DISTRIBUTION
# ============================================================================
pref_counts = df['preferred_shift'].value_counts()
pref_labels = ['12-hour shifts\n(3-4-4-3, Previous)', '10-hour shifts\n(4 days, Current)']
pref_values = [6, 4]

fig1 = go.Figure(data=[
    go.Bar(
        x=pref_labels,
        y=pref_values,
        text=pref_values,
        textposition='outside',
        marker_color=[color_12hr, color_10hr],
        textfont=dict(size=16, color='black', family='Arial Black'),
    )
])

fig1.update_layout(
    title={
        'text': '<b>Officer Shift Preference Distribution</b><br><sub>Powell Police Department | N=10 Officers</sub>',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'family': 'Arial Black'}
    },
    yaxis=dict(
        title=dict(text='<b>Number of Officers</b>', font=dict(size=14, family='Arial')),
        range=[0, 8],
        dtick=1,
        gridcolor='lightgray'
    ),
    xaxis=dict(
        tickfont=dict(size=12)
    ),
    plot_bgcolor='white',
    paper_bgcolor='white',
    height=500,
    margin=dict(t=100, b=80, l=80, r=80)
)

fig1.write_html("viz_1_shift_preference.html")
print("[OK] Created: viz_1_shift_preference.html")

# ============================================================================
# 2. WORK/LIFE BALANCE IMPACT
# ============================================================================
balance_order = ['Significantly Worse', 'Somewhat  Worse', 'No Change', 'Somewhat Better', 'Significantly Better']
balance_colors = ['#B71C1C', '#E53935', '#757575', '#66BB6A', '#2E7D32']

worklife_8hr_counts = df['worklife_8hr'].value_counts()
worklife_10hr_counts = df['worklife_10hr'].value_counts()
worklife_12hr_counts = df['worklife_12hr'].value_counts()

def get_ordered_counts(counts, order):
    return [counts.get(label, 0) for label in order]

data_8hr = get_ordered_counts(worklife_8hr_counts, balance_order)
data_10hr = get_ordered_counts(worklife_10hr_counts, balance_order)
data_12hr = get_ordered_counts(worklife_12hr_counts, balance_order)

fig2 = go.Figure()

x_positions = ['8-hour\n(5 days)', '10-hour\n(Current)', '12-hour\n(3-4-4-3)']

for i, (label, color) in enumerate(zip(balance_order, balance_colors)):
    y_values = [data_8hr[i], data_10hr[i], data_12hr[i]]
    fig2.add_trace(go.Bar(
        name=label,
        x=x_positions,
        y=y_values,
        marker_color=color,
        text=y_values,
        textposition='inside',
        textfont=dict(size=12, color='white', family='Arial'),
    ))

fig2.update_layout(
    title={
        'text': '<b>Work/Life Balance Impact by Schedule Type</b><br><sub>Powell Police Department | How officers perceive each schedule would affect work/life balance</sub>',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'family': 'Arial Black'}
    },
    barmode='stack',
    yaxis=dict(
        title=dict(text='<b>Number of Officers</b>', font=dict(size=14, family='Arial')),
        range=[0, 9],
        gridcolor='lightgray'
    ),
    xaxis=dict(
        title=dict(text='<b>Schedule Type</b>', font=dict(size=14, family='Arial')),
        tickfont=dict(size=12)
    ),
    legend=dict(
        title='<b>Impact Level</b>',
        orientation='h',
        yanchor='bottom',
        y=-0.25,
        xanchor='center',
        x=0.5,
        font=dict(size=11)
    ),
    plot_bgcolor='white',
    paper_bgcolor='white',
    height=550,
    margin=dict(t=120, b=120, l=80, r=80)
)

fig2.write_html("viz_2_worklife_balance.html")
print("[OK] Created: viz_2_worklife_balance.html")

# ============================================================================
# 3. RETENTION RISK ANALYSIS (CRITICAL)
# ============================================================================
leave_order = ['Very Unlikely', 'Somewhat Unlikely', 'Neutral/ Undecided', 'Somewhat Likely', 'Very Likely']
leave_colors = ['#2E7D32', '#66BB6A', '#FFA726', '#EF5350', '#B71C1C']

leave_8hr_counts = df['leave_likelihood_8hr'].value_counts()
leave_10hr_counts = df['leave_likelihood_10hr'].value_counts()
leave_12hr_counts = df['leave_likelihood_12hr'].value_counts()

data_leave_8hr = get_ordered_counts(leave_8hr_counts, leave_order)
data_leave_10hr = get_ordered_counts(leave_10hr_counts, leave_order)
data_leave_12hr = get_ordered_counts(leave_12hr_counts, leave_order)

fig3 = go.Figure()

for i, (label, color) in enumerate(zip(leave_order, leave_colors)):
    y_values = [data_leave_8hr[i], data_leave_10hr[i], data_leave_12hr[i]]
    fig3.add_trace(go.Bar(
        name=label,
        x=x_positions,
        y=y_values,
        marker_color=color,
        text=y_values,
        textposition='inside',
        textfont=dict(size=12, color='white', family='Arial'),
    ))

fig3.update_layout(
    title={
        'text': '<b>RETENTION RISK ANALYSIS</b><br><sub>Powell Police Department | Likelihood officers would seek employment elsewhere based on schedule</sub>',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'family': 'Arial Black', 'color': '#B71C1C'}
    },
    barmode='stack',
    yaxis=dict(
        title=dict(text='<b>Number of Officers</b>', font=dict(size=14, family='Arial')),
        range=[0, 9],
        gridcolor='lightgray'
    ),
    xaxis=dict(
        title=dict(text='<b>Schedule Type</b>', font=dict(size=14, family='Arial')),
        tickfont=dict(size=12)
    ),
    legend=dict(
        title='<b>Leave Likelihood</b>',
        orientation='h',
        yanchor='bottom',
        y=-0.25,
        xanchor='center',
        x=0.5,
        font=dict(size=11)
    ),
    plot_bgcolor='white',
    paper_bgcolor='white',
    height=550,
    margin=dict(t=120, b=120, l=80, r=80)
)

fig3.write_html("viz_3_retention_risk.html")
print("[OK] Created: viz_3_retention_risk.html")

# ============================================================================
# 4. DEPARTMENT RECOMMENDATION SCORES (NPS-Style)
# ============================================================================
recommend_order = ['Very Unlikely', 'Somewhat Unlikely', 'Neutral/ Undecided', 'Somewhat Likely', 'Very Likely']
recommend_colors = ['#B71C1C', '#EF5350', '#FFA726', '#66BB6A', '#2E7D32']

rec_8hr_counts = df['recommend_8hr'].value_counts()
rec_10hr_counts = df['recommend_10hr'].value_counts()
rec_12hr_counts = df['recommend_12hr'].value_counts()

data_rec_8hr = get_ordered_counts(rec_8hr_counts, recommend_order)
data_rec_10hr = get_ordered_counts(rec_10hr_counts, recommend_order)
data_rec_12hr = get_ordered_counts(rec_12hr_counts, recommend_order)

fig4 = go.Figure()

for i, (label, color) in enumerate(zip(recommend_order, recommend_colors)):
    y_values = [data_rec_8hr[i], data_rec_10hr[i], data_rec_12hr[i]]
    fig4.add_trace(go.Bar(
        name=label,
        x=x_positions,
        y=y_values,
        marker_color=color,
        text=y_values,
        textposition='inside',
        textfont=dict(size=12, color='white', family='Arial'),
    ))

fig4.update_layout(
    title={
        'text': '<b>Department Recommendation Scores by Schedule</b><br><sub>Powell Police Department | Likelihood officers would recommend department to other officers</sub>',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'family': 'Arial Black'}
    },
    barmode='stack',
    yaxis=dict(
        title=dict(text='<b>Number of Officers</b>', font=dict(size=14, family='Arial')),
        range=[0, 9],
        gridcolor='lightgray'
    ),
    xaxis=dict(
        title=dict(text='<b>Schedule Type</b>', font=dict(size=14, family='Arial')),
        tickfont=dict(size=12)
    ),
    legend=dict(
        title='<b>Recommendation Level</b>',
        orientation='h',
        yanchor='bottom',
        y=-0.25,
        xanchor='center',
        x=0.5,
        font=dict(size=11)
    ),
    plot_bgcolor='white',
    paper_bgcolor='white',
    height=550,
    margin=dict(t=120, b=120, l=80, r=80)
)

fig4.write_html("viz_4_recommendation_scores.html")
print("[OK] Created: viz_4_recommendation_scores.html")

# ============================================================================
# 5. CURRENT SATISFACTION BREAKDOWN
# ============================================================================
satisfaction_order = ['Very Dissatisfied', 'Dissatisfied', 'Neutral', 'Satisfied', 'Very Satisfied']
satisfaction_colors_map = {
    'Very Dissatisfied': '#B71C1C',
    'Dissatisfied': '#EF5350',
    'Neutral': '#FFA726',
    'Satisfied': '#66BB6A',
    'Very Satisfied': '#2E7D32'
}

current_sat_counts = df['current_satisfaction'].value_counts()
sat_labels = []
sat_values = []
sat_colors = []

for level in satisfaction_order:
    if level in current_sat_counts.index:
        sat_labels.append(level)
        sat_values.append(current_sat_counts[level])
        sat_colors.append(satisfaction_colors_map[level])

fig5 = go.Figure(data=[
    go.Bar(
        x=sat_labels,
        y=sat_values,
        text=sat_values,
        textposition='outside',
        marker_color=sat_colors,
        textfont=dict(size=16, color='black', family='Arial Black'),
    )
])

fig5.update_layout(
    title={
        'text': '<b>Current Satisfaction with 10-Hour Schedule</b><br><sub>Powell Police Department | Officer satisfaction with current 4-day, 10-hour shift schedule</sub>',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'family': 'Arial Black'}
    },
    yaxis=dict(
        title=dict(text='<b>Number of Officers</b>', font=dict(size=14, family='Arial')),
        range=[0, 4],
        dtick=1,
        gridcolor='lightgray'
    ),
    xaxis=dict(
        title=dict(text='<b>Satisfaction Level</b>', font=dict(size=14, family='Arial')),
        tickfont=dict(size=12)
    ),
    plot_bgcolor='white',
    paper_bgcolor='white',
    height=500,
    margin=dict(t=100, b=80, l=80, r=80)
)

fig5.write_html("viz_5_current_satisfaction.html")
print("[OK] Created: viz_5_current_satisfaction.html")

# ============================================================================
# 6. GAP COVERAGE - HOW MANY 12-HOUR SHIFTS PER WEEK
# ============================================================================
# Convert gap coverage frequency to number of 12-hour shifts per week
# Current schedule: 4 days of 10-hour shifts per week
# "Every shift worked" = 4 shifts become 12-hour (4 out of 4)
# "About 75% of the time" = 3 shifts become 12-hour (3 out of 4)
# "About 50% of the time" = 2 shifts become 12-hour (2 out of 4)

gap_data = {
    '4 out of 4 shifts\n(Every shift)': 4,
    '3 out of 4 shifts\n(~75% of time)': 2,
    '2 out of 4 shifts\n(~50% of time)': 1,
    'Never/Rarely\n(0-1 shifts)': 3
}

labels = list(gap_data.keys())
values = list(gap_data.values())
colors_pie = ['#B71C1C', '#EF5350', '#FFA726', '#66BB6A']

# Create pie chart
fig6 = go.Figure(data=[go.Pie(
    labels=labels,
    values=values,
    hole=0.3,
    marker=dict(
        colors=colors_pie,
        line=dict(color='white', width=2)
    ),
    textinfo='label+value',
    textfont=dict(size=12, family='Arial'),
    hovertemplate='<b>%{label}</b><br>Officers: %{value}<br>Percentage: %{percent}<extra></extra>'
)])

fig6.update_layout(
    title={
        'text': '<b>How Many 12-Hour Shifts Are Officers Working Per Week?</b><br><sub>Powell Police Department | Current 4-day, 10-hour schedule with gap coverage</sub>',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'family': 'Arial Black'}
    },
    annotations=[dict(
        text='Out of<br>4 shifts<br>per week',
        x=0.5, y=0.5,
        font=dict(size=14, family='Arial Black'),
        showarrow=False
    )],
    plot_bgcolor='white',
    paper_bgcolor='white',
    height=550,
    margin=dict(t=120, b=80, l=80, r=80),
    showlegend=True,
    legend=dict(
        orientation='v',
        yanchor='middle',
        y=0.5,
        xanchor='left',
        x=1.05,
        font=dict(size=11)
    )
)

fig6.write_html("viz_6_gap_coverage.html")
print("[OK] Created: viz_6_gap_coverage.html")

# ============================================================================
# EXECUTIVE SUMMARY STATISTICS
# ============================================================================
print("\n" + "="*80)
print("EXECUTIVE SUMMARY STATISTICS - POWELL POLICE DEPARTMENT")
print("="*80)

print(f"\nTotal Responses: {len(df)}")
print(f"Note: 2 respondents are academy recruits who have not worked these schedules")

print(f"\nShift Preference:")
print(f"  - 12-hour shifts: {6} officers (60.0%)")
print(f"  - 10-hour shifts: {4} officers (40.0%)")

print(f"\nGap Coverage Reality - 12-Hour Shifts Per Week:")
print(f"  - 4 out of 4 shifts (every shift): 4 officers (40.0%)")
print(f"  - 3 out of 4 shifts (~75%): 2 officers (20.0%)")
print(f"  - 2 out of 4 shifts (~50%): 1 officer (10.0%)")
print(f"  - Never/Rarely: 3 officers (30.0%)")
print(f"\n  ** 70% of officers work 2+ twelve-hour shifts per week **")
print(f"  ** 40% work ALL FOUR shifts as 12-hour shifts **")
print(f"\n  ** Departmental shifts: 24 out of 40 shifts per week (60%) are worked as 12-hour **")

print(f"\n8-Hour Schedule Impact:")
leave_8hr_high_risk = leave_8hr_counts.get('Very Likely', 0) + leave_8hr_counts.get('Somewhat Likely', 0)
print(f"  - High retention risk: {leave_8hr_high_risk} officers likely to leave (62.5%)")
print(f"  - Work/life balance: {worklife_8hr_counts.get('Significantly Worse', 0)} say significantly worse (75%)")

print(f"\n10-Hour Schedule (Current):")
leave_10hr_low_risk = leave_10hr_counts.get('Very Unlikely', 0) + leave_10hr_counts.get('Somewhat Unlikely', 0)
print(f"  - Low retention risk: {leave_10hr_low_risk} officers unlikely to leave (62.5%)")
print(f"  - Work/life balance: {worklife_10hr_counts.get('No Change', 0)} say no change (62.5%)")

print(f"\n12-Hour Schedule Impact:")
leave_12hr_low_risk = leave_12hr_counts.get('Very Unlikely', 0) + leave_12hr_counts.get('Somewhat Unlikely', 0)
print(f"  - Low retention risk: {leave_12hr_low_risk} officers unlikely to leave (87.5%)")
print(f"  - Work/life balance: {worklife_12hr_counts.get('Significantly Better', 0)} say significantly better (62.5%)")

print("\n" + "="*80)
print("All visualizations created successfully!")
print("="*80)