import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide", page_title="Pyngyn Dashboard")

st.markdown("""
<style>
    .stApp { background: #f0e6f6; }

    /* KPI Cards */
    .kpi-card {
        background: linear-gradient(135deg, #a18cd1, #fbc2eb);
        border-radius: 15px;
        padding: 25px;
        text-align: center;
        box-shadow: 0 4px 12px 0 rgba(0,0,0,0.1);
        color: white;
        transition: transform 0.2s;
    }
    .kpi-card:hover { transform: scale(1.05); }
    .kpi-card h3 { margin: 0; font-size: 18px; }
    .kpi-card p { margin: 0; font-size: 36px; font-weight: bold; }

    /* AI Insights Cards */
    .insight-card {
        background-color: rgba(255,255,255,0.8);
        border-left: 6px solid #c71585;
        border-radius: 5px;
        padding: 15px;
        margin-bottom: 10px;
        box-shadow: 0 2px 4px 0 rgba(0,0,0,0.1);
    }
    .insight-card.alert { border-left: 6px solid #ff4757; }
    .insight-card.alert .title { color: #ff4757; }
    .insight-card.recommendation { border-left: 6px solid #2ed573; }
    .insight-card.recommendation .title { color: #2ed573; }

    /* Buttons */
    div.stButton > button {
        background-color: #6a0dad;
        color: white;
        border-radius: 10px;
        padding: 10px 20px;
        border: none;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    div.stButton > button:hover { background-color: #c71585; color: white; }

    /* RAID & RACI Headings */
    .raid-heading, .raci-heading {
        font-size: 20px;
        font-weight: bold;
        padding: 5px 10px;
        border-radius: 10px;
        margin-bottom: 10px;
        color: white;
        text-align: center;
    }
    .raid-heading { background: linear-gradient(135deg, #ff6a88, #ff99ac); }
    .raci-heading { background: linear-gradient(135deg, #6a0dad, #fbc2eb); }

    /* Table Styling */
    .stDataFrame th {
        background: linear-gradient(135deg, #6a0dad, #fbc2eb);
        color: white;
        text-align: center;
        font-weight: bold;
        font-size: 14px;
    }
    .stDataFrame td {
        text-align: left;
        padding: 5px 10px;
    }
    .stDataFrame tr:hover {
        background-color: rgba(255, 182, 193, 0.2);
    }
</style>
""", unsafe_allow_html=True)

if 'raci_df' not in st.session_state:
    raci_data = {
        'Task': ['Requirement Gathering', 'Design UI', 'Development', 'Testing', 'Deployment'],
        'Responsible': ['BA Team', 'Design Lead', 'Dev Team', 'QA Team', 'DevOps'],
        'Accountable': ['Project Manager', 'Project Manager', 'Tech Lead', 'QA Lead', 'Tech Lead'],
        'Consulted': ['Stakeholders', 'Dev Team', 'QA Lead', 'Dev Team', 'Project Manager'],
        'Informed': ['All', 'QA Team', 'PMO', 'PMO', 'Client']
    }
    st.session_state.raci_df = pd.DataFrame(raci_data)
    st.session_state.raci_df['Start'] = pd.date_range(start='2025-09-25', periods=len(st.session_state.raci_df), freq='D')
    st.session_state.raci_df['End'] = st.session_state.raci_df['Start'] + pd.Timedelta(days=2)

if 'raid_df' not in st.session_state:
    raid_data = {
        'ID': ['R-01', 'I-01', 'D-01', 'A-01', 'I-02'],
        'Type': ['Risk', 'Issue', 'Dependency', 'Assumption', 'Issue'],
        'Description': ['API integration delay', 'UI bug in dashboard', 'Backend service availability', 'Client will approve design', 'Task Alpha is blocked'],
        'Owner': ['Project Manager', 'Jane Smith', 'DevOps', 'Manager', 'Jane Smith'],
        'Status': ['Open', 'In Progress', 'Pending', 'Valid', 'Open']
    }
    st.session_state.raid_df = pd.DataFrame(raid_data)

if 'burndown_df' not in st.session_state:
    burndown_data = {
        'Day': list(range(1, 11)),
        'Ideal Burn': [100, 90, 80, 70, 60, 50, 40, 30, 20, 10],
        'Actual Burn': [100, 100, 95, 85, 70, 65, 60, 55, 40, 30]
    }
    st.session_state.burndown_df = pd.DataFrame(burndown_data)

def generate_insights(raci_df, raid_df, burndown_df):
    insights = []
    if burndown_df['Actual Burn'].iloc[-1] > burndown_df['Ideal Burn'].iloc[-1]:
        insights.append({"type": "alert", "title": "Project Delay Risk ⚠️", "text": "Project is tracking behind schedule. Review blockers."})
    if not raid_df[(raid_df['Type'] == 'Risk') & (raid_df['Status'] == 'Open') & (raid_df['Owner'] == 'Project Manager')].empty:
        insights.append({"type": "alert", "title": "High-Impact Risk 🚨", "text": "An open risk is owned by the Project Manager."})
    if not raid_df[raid_df['Status'] == 'Open'].empty:
        insights.append({"type": "recommendation", "title": "Resource Suggestion 💡", "text": "An issue is open. Check team capacity for assignment."})
    st.session_state.insights = insights

total_tasks = len(st.session_state.raci_df)
open_issues = len(st.session_state.raid_df[st.session_state.raid_df['Status'] == 'Open'])
total_risks = len(st.session_state.raid_df[st.session_state.raid_df['Type'] == 'Risk'])
completed_tasks = total_tasks - 2  # Placeholder

filtered_raid = st.session_state.raid_df.copy()

st.header("Project Dashboard")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f'<div class="kpi-card"><h3>Total Tasks</h3><p>{total_tasks}</p></div>', unsafe_allow_html=True)
    st.progress(completed_tasks/total_tasks)
with col2:
    st.markdown(f'<div class="kpi-card"><h3>Open Issues</h3><p>{open_issues}</p></div>', unsafe_allow_html=True)
    st.progress(open_issues/total_tasks)
with col3:
    st.markdown(f'<div class="kpi-card"><h3>Identified Risks</h3><p>{total_risks}</p></div>', unsafe_allow_html=True)

st.markdown("---")

with st.container():
    st.subheader("🤖 AI Insights & Alerts")
    if st.button("Analyze Project Data"):
        generate_insights(st.session_state.raci_df, st.session_state.raid_df, st.session_state.burndown_df)
    if 'insights' in st.session_state:
        if not st.session_state.insights:
            st.success("✅ All systems normal.")
        for insight in st.session_state.insights:
            st.markdown(f'<div class="insight-card {insight["type"]}"><p class="title">{insight["title"]}</p><p>{insight["text"]}</p></div>', unsafe_allow_html=True)

with st.container():
    st.subheader("📊 RAID Overview")
    st.markdown('<p class="raid-heading">Editable RAID Log</p>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    # RAID Bar Chart
    status_counts = filtered_raid['Status'].value_counts().reset_index()
    status_counts.columns = ['Status', 'Count']
    fig_raid = px.bar(status_counts, x='Status', y='Count', color='Status', title="RAID Items by Status",
                      color_discrete_sequence=px.colors.qualitative.Pastel)
    with col1:
        st.plotly_chart(fig_raid, use_container_width=True)

    # RAID Pie Chart
    type_counts = filtered_raid['Type'].value_counts().reset_index()
    type_counts.columns = ['Type', 'Count']
    fig_pie = px.pie(type_counts, names='Type', values='Count', title="RAID Distribution by Type",
                     color_discrete_sequence=px.colors.qualitative.Pastel)
    with col2:
        st.plotly_chart(fig_pie, use_container_width=True)

    # Editable Table
    st.session_state.raid_df = st.data_editor(filtered_raid, num_rows="dynamic", use_container_width=True)

with st.container():
    st.subheader("📈 Burndown & Health")
    col1, col2 = st.columns(2)

    # Burndown Chart
    fig_burndown = px.line(st.session_state.burndown_df, x='Day', y=['Ideal Burn', 'Actual Burn'],
                           title="Project Progress", markers=True, template="plotly_white",
                           color_discrete_map={"Ideal Burn": "#6a0dad", "Actual Burn": "#c71585"})
    milestones = [3, 7]
    for m in milestones:
        fig_burndown.add_vline(x=m, line_width=2, line_dash="dash", line_color="green")
    fig_burndown.update_layout(yaxis_title="Remaining Work (Points)", xaxis_title="Project Day")
    with col1:
        st.plotly_chart(fig_burndown, use_container_width=True)

    # Project Health Gauge
    progress = completed_tasks / total_tasks * 100
    fig_gauge = px.pie(values=[progress, 100-progress], names=['Completed', 'Remaining'],
                       hole=0.6, color_discrete_sequence=['#6a0dad','#e0e0e0'], title="Project Health")
    with col2:
        st.plotly_chart(fig_gauge, use_container_width=True)

with st.container():
    st.subheader("👥 RACI Matrix")
    st.markdown('<p class="raci-heading">Editable RACI Matrix</p>', unsafe_allow_html=True)
    st.session_state.raci_df = st.data_editor(st.session_state.raci_df, num_rows="dynamic", use_container_width=True)
    st.download_button("Download RACI CSV", st.session_state.raci_df.to_csv(index=False), "raci_matrix.csv")

with st.container():
    st.subheader("📊 RACI Role Distribution")
    role_counts = st.session_state.raci_df['Responsible'].value_counts()
    fig_role = px.bar(role_counts, x=role_counts.index, y=role_counts.values,
                      labels={'y':'Number of Tasks', 'x':'Responsible'}, title="Tasks per Responsible Role",
                      color=role_counts.index, color_discrete_sequence=px.colors.qualitative.Pastel)
    st.plotly_chart(fig_role, use_container_width=True)
with st.container():
    st.subheader("📊 RACI Heatmap")
    # Count how many tasks each person is Responsible, Accountable, Consulted, Informed
    role_columns = ['Responsible', 'Accountable', 'Consulted', 'Informed']
    heatmap_df = pd.DataFrame()
    for col in role_columns:
        counts = st.session_state.raci_df[col].value_counts()
        heatmap_df[col] = counts
    heatmap_df = heatmap_df.fillna(0)

    fig_heatmap = px.imshow(heatmap_df.T,
                            labels=dict(x="Person / Team", y="Role", color="Number of Tasks"),
                            x=heatmap_df.index,
                            y=heatmap_df.columns,
                            color_continuous_scale='RdPu',
                            text_auto=True)
    st.plotly_chart(fig_heatmap, use_container_width=True)


with st.container():
    st.subheader("⚠️ Open RAID Issues by Owner")
    open_issues_owner = st.session_state.raid_df[st.session_state.raid_df['Status']=='Open']['Owner'].value_counts()
    if not open_issues_owner.empty:
        fig_open = px.pie(open_issues_owner, names=open_issues_owner.index, values=open_issues_owner.values,
                          title="Open Issues per Owner", color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig_open, use_container_width=True)
    else:
        st.success("No open issues!")

with st.container():
    st.subheader("📅 Project Timeline")
    fig_gantt = px.timeline(st.session_state.raci_df, x_start="Start", x_end="End", y="Task",
                            color="Responsible", title="Task Timeline")
    fig_gantt.update_yaxes(autorange="reversed")
    st.plotly_chart(fig_gantt, use_container_width=True)
