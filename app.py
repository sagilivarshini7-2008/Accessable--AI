import html
from io import BytesIO
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
import inspect
import pandas as pd
import plotly.express as px
import streamlit as st
from scanner import scan_website
from ai_agent import explain_issues

def build_pdf(result, issues, score, counts, ai_report):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, title="AccessAble Accessibility Audit", leftMargin=42, rightMargin=42, topMargin=42, bottomMargin=42)
    styles = getSampleStyleSheet()
    styles['Title'].textColor = colors.HexColor('#244B3B')
    styles['Heading2'].textColor = colors.HexColor('#244B3B')
    def safe(value):
        return html.escape(str(value or '')).replace('\n', '<br/>')
    def para(value, style='BodyText'):
        return Paragraph(safe(value), styles[style])
    story = [para('AccessAble | Accessibility Audit', 'Title'), para(datetime.now().strftime('%d %B %Y, %H:%M')), Spacer(1, 12), para('Website: ' + str(result.get('url', 'Not available'))), para('Page title: ' + str(result.get('title', 'Not available'))), para('Estimated accessibility score: ' + str(score) + '/100', 'Heading2'), para('Total detected issues: ' + str(len(issues))), para('Severity breakdown', 'Heading2')]
    table = Table([['Severity', 'Issue count']] + [[k, str(v)] for k, v in counts.items()], colWidths=[300, 100], repeatRows=1)
    table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#244B3B')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#FFF9E9'),colors.white]),('BOTTOMPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),8)]))
    story.extend([table, Spacer(1,12), para('Detected issues', 'Heading2')])
    if not issues:
        story.append(para('No violations detected by this automated scan.'))
    for index, issue in enumerate(issues, 1):
        story.extend([para(f"{index}. {issue.get('help') or issue.get('id') or 'Accessibility issue'}", 'Heading3'), para(f"Severity: {severity(issue)} | Affected elements: {affected_count(issue)}"), para(issue.get('description')), para(issue.get('help_url') or issue.get('helpUrl')), Spacer(1, 6)])
    story.append(para('AI recommendations', 'Heading2'))
    if ai_report:
        for line in str(ai_report).splitlines():
            if line.strip():
                story.append(para(line))
    else:
        story.append(para('AI analysis was not generated before exporting this report.'))
    story.extend([Spacer(1,12), para('Limitations', 'Heading2'), para('Score = 100 minus weighted issue counts (critical 15, serious 10, moderate 5, minor 2, unknown 5), minimum 0. This is not an official WCAG compliance score. Automated testing cannot guarantee full accessibility. Review AI recommendations and perform manual testing.')])
    def footer(canvas, document):
        canvas.setFont('Helvetica', 9)
        canvas.setFillColor(colors.HexColor('#244B3B'))
        canvas.drawString(42, 23, 'AccessAble | Automated accessibility audit')
        canvas.drawRightString(A4[0]-42, 23, f'Page {document.page}')
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return buffer.getvalue()

st.set_page_config(page_title='AccessAble | Website Accessibility Checker', page_icon='♿', layout='wide', initial_sidebar_state='collapsed')
for key, default in [('scan_result', None), ('ai_report', None), ('url_input', '')]:
    if key not in st.session_state:
        st.session_state[key] = default

CREAM = '#FFF9E9'
BUTTER = '#FFE99A'
MINT = '#BDECCB'
FOREST = '#244B3B'
WHITE = '#FFFFFF'
INK = '#26372D'
COLORS = {'Critical':'#D96B6B','Serious':'#E58B62','Moderate':'#D9B94F','Minor':'#65A982','Unknown':'#718075'}

st.markdown('''<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Outfit:wght@400;500;600;700;800;900&display=swap');
.stApp {background:radial-gradient(circle at 8% 5%,rgba(255,233,154,.55),transparent 23rem),radial-gradient(circle at 95% 20%,rgba(189,236,203,.50),transparent 25rem),#FFF9E9;color:#26372D;}
[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:1280px;padding-top:1.6rem;padding-bottom:3.5rem;}
.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp p,.stApp label {font-family:'DM Sans',sans-serif;color:#244B3B;}
.brand-row {display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:22px;}
.brand {font-family:Outfit,sans-serif;font-size:27px;font-weight:900;letter-spacing:-1.2px;color:#244B3B;}
.brand-dot {color:#C75139;}
.top-pill,.eyebrow {background:white;color:#244B3B;border:1px solid #244B3B;border-radius:999px;padding:7px 13px;font-size:12px;font-weight:800;}
.hero {position:relative;overflow:hidden;background:linear-gradient(120deg,#FFE99A,#FFF0B7 58%,#FBE7A0);border:2px solid #244B3B;border-radius:30px;padding:38px 42px 32px;box-shadow:7px 7px 0 #244B3B;margin:8px 0 28px;}
.hero:after {content:'✳';position:absolute;right:42px;top:12px;font-size:112px;color:rgba(36,75,59,.12);pointer-events:none;}
.eyebrow {display:inline-block;margin-bottom:13px;letter-spacing:1px;}
.hero-title {font-family:Outfit,sans-serif!important;font-size:clamp(34px,5vw,56px)!important;line-height:1.02;font-weight:900;letter-spacing:-2px;margin:0 0 12px!important;}
.hero-copy {font-size:15px;line-height:1.7;max-width:620px;margin:0;}
.section-head {display:flex;align-items:center;gap:11px;margin:30px 0 14px;}
.section-icon {display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:13px;background:#BDECCB;border:1.5px solid #244B3B;color:#244B3B;font-size:18px;flex-shrink:0;}
.section-title {font-family:Outfit,sans-serif!important;font-size:24px!important;font-weight:800!important;line-height:1.1;margin:0!important;letter-spacing:-.5px;}
.section-sub {color:#4B6253;font-size:12px;margin-top:3px;}
.stTextInput input {background:#FFFEFA!important;color:#26372D!important;border:1.5px solid #729680!important;border-radius:14px!important;min-height:48px;}
.stButton button,.stDownloadButton button {background:#244B3B!important;color:white!important;border:1.5px solid #244B3B!important;border-radius:14px!important;min-height:47px;font-weight:800!important;box-shadow:3px 3px 0 #8DD6A8;}
.stButton button p,.stDownloadButton button p {color:white!important;}
.stButton button:hover,.stDownloadButton button:hover {background:#426653!important;}
button:focus-visible,input:focus-visible,summary:focus-visible,a:focus-visible {outline:3px solid #244B3B!important;outline-offset:3px;}
[data-testid="stMetric"],.info-card {background:white;border:1.5px solid #DCEBDD;border-radius:20px;padding:17px 18px;box-shadow:0 5px 16px rgba(36,75,59,.045);}
[data-testid="stMetricLabel"] p {color:#4B6253!important;font-size:12px!important;font-weight:700!important;}
[data-testid="stMetricValue"] {color:#244B3B!important;font-family:Outfit,sans-serif!important;font-size:30px!important;font-weight:900!important;}
.info-label {color:#4B6253;font-size:11px;font-weight:900;text-transform:uppercase;letter-spacing:1px;margin-bottom:5px;}
.info-value {color:#244B3B;font-size:14px;font-weight:700;overflow-wrap:anywhere;}
[data-testid="stExpander"] {background:white;border:1.5px solid #DCEBDD;border-radius:16px;overflow:hidden;margin-bottom:9px;}
[data-testid="stExpander"] summary {color:#244B3B!important;font-weight:800;}
.success-card {background:linear-gradient(135deg,#D7F4DF,#BDECCB);border:1.5px solid #244B3B;border-radius:20px;padding:24px;color:#244B3B;text-align:center;}
.success-symbol {font-size:34px;font-weight:900;}.success-title {font-family:Outfit,sans-serif;font-size:20px;font-weight:900;margin:5px 0;}.success-copy {font-size:12px;}
.ai-card {background:linear-gradient(135deg,#E8E3FF,#F3F0FF);border:1.5px solid #B8ACEF;border-radius:22px;padding:22px;margin:8px 0 12px;color:#40376D;}
.ai-title {font-family:Outfit,sans-serif;font-size:20px;font-weight:900;}.ai-copy {font-size:13px;line-height:1.6;}
.footer {background:#244B3B;color:white;border-radius:20px;padding:19px 22px;margin-top:35px;text-align:center;font-size:11px;}.footer strong {color:#FFE99A;font-size:15px;}
[data-testid="stPlotlyChart"] {background:white;border:1.5px solid #DCEBDD;border-radius:18px;padding:10px;}
[data-testid="stSpinner"] {background:white;border-radius:14px;padding:12px 16px;}
[data-testid="stSpinner"] p,[data-testid="stSpinner"] span {color:#244B3B!important;}
@media(max-width:700px){.hero{padding:27px 22px}.hero:after{font-size:70px;right:8px}.block-container{padding-left:1rem;padding-right:1rem}.top-pill{font-size:10px}}
</style>''', unsafe_allow_html=True)

def section(icon, title, subtitle):
    st.markdown(f'<div class="section-head"><span class="section-icon" aria-hidden="true">{icon}</span><div><h2 class="section-title">{title}</h2><div class="section-sub">{subtitle}</div></div></div>', unsafe_allow_html=True)

def info_card(label, value):
    st.markdown(f'<div class="info-card"><div class="info-label">{label}</div><div class="info-value">{html.escape(str(value))}</div></div>', unsafe_allow_html=True)

def success_card(title, copy):
    st.markdown(f'<div class="success-card"><div class="success-symbol" aria-hidden="true">✓</div><div class="success-title">{title}</div><div class="success-copy">{copy}</div></div>', unsafe_allow_html=True)

def affected_count(issue):
    try:
        return max(0, int(issue.get('affected_elements', 0) or 0))
    except (TypeError, ValueError):
        return 0

def severity(issue):
    impact = str(issue.get('impact') or 'Unknown').capitalize()
    return impact if impact in COLORS else 'Unknown'

def generate_report(result):
    # The original ai_agent.py was not supplied. Support common signatures.
    params = list(inspect.signature(explain_issues).parameters.values())
    positional = [p for p in params if p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]
    args = []
    for i, p in enumerate(positional):
        name = p.name.lower()
        if 'url' in name or name in ('website', 'website_address'):
            args.append(result.get('url', ''))
        elif 'title' in name:
            args.append(result.get('title', ''))
        elif 'issue' in name or 'violation' in name:
            args.append(result.get('issues', []))
        elif 'result' in name or 'data' in name or 'scan' in name or 'audit' in name or 'report' in name:
            args.append(result)
        elif p.default is not inspect.Parameter.empty:
            break
        elif i == 0:
            args.append(result)
        else:
            raise TypeError('Check the explain_issues function parameters in ai_agent.py.')
    return explain_issues(*args)

def csv_safe(value):
    value = str(value or '')
    return "'" + value if value.lstrip().startswith(('=', '+', '-', '@')) or value.startswith(('\t','\r','\n')) else value

st.markdown('''<div class="brand-row"><div class="brand">access<span class="brand-dot">.</span>able</div><div class="top-pill">✳ WEB ACCESSIBILITY LAB</div></div><div class="hero"><div class="eyebrow">♿ MAKE THE WEB WORK FOR EVERYONE</div><h1 class="hero-title">Good design is<br>for everybody.</h1><p class="hero-copy">Find accessibility barriers, understand why they matter, and make your website a more welcoming place for everyone.</p></div>''', unsafe_allow_html=True)
section('⌕', 'Start a website check', 'Paste a page URL and let AccessAble inspect it.')
url_col, button_col = st.columns([5, 1.35], vertical_alignment='bottom')
with url_col:
    url = st.text_input('Website URL', key='url_input', placeholder='https://yourwebsite.com')
with button_col:
    scan_clicked = st.button('✳ Scan website', use_container_width=True)
st.caption('Tip: Include https:// at the beginning of the address.')

if scan_clicked:
    if not url.strip():
        st.warning('Please enter a website URL before starting the scan.')
    elif not url.strip().lower().startswith(('https://', 'http://')):
        st.warning('Please enter a valid HTTP or HTTPS URL.')
    else:
        st.session_state.ai_report = None
        with st.spinner('Checking the page for accessibility issues...'):
            try:
                result = scan_website(url.strip())
                if not isinstance(result, dict) or ('issues' not in result and 'error' not in result):
                    raise ValueError('Scanner returned an unexpected result.')
                st.session_state.scan_result = result
            except Exception as exc:
                st.session_state.scan_result = {'error': str(exc)}
        if 'error' not in st.session_state.scan_result:
            st.success('Scan complete! Your accessibility report is ready below.')

result = st.session_state.scan_result
if result is not None:
    if 'error' in result:
        st.error(f"Scan failed: {result['error']}")
    else:
        issues = result.get('issues', []) or []
        severity_counts = dict.fromkeys(COLORS, 0)
        for issue in issues:
            severity_counts[severity(issue)] += 1
        affected_total = sum(affected_count(issue) for issue in issues)
        total_issues = len(issues)
        # Custom heuristic, not a WCAG compliance measurement.
        weights = {'Critical':15,'Serious':10,'Moderate':5,'Minor':2,'Unknown':5}
        penalty = sum(severity_counts[k] * weights[k] for k in weights)
        accessibility_score = max(0, 100 - penalty)
        score_status = ('Few or no detected issues' if accessibility_score >= 90 else 'Some detected issues' if accessibility_score >= 70 else 'Needs improvement' if accessibility_score >= 50 else 'High improvement priority')
        section('▦', 'Your audit snapshot', 'A quick overview of what the scan found.')
        info1, info2 = st.columns(2)
        with info1:
            info_card('Scanned website', result.get('url', 'Not available'))
        with info2:
            info_card('Page title', result.get('title', 'Not available'))
        st.write('')
        metrics = st.columns(5)
        metrics[0].metric('Accessibility score', f'{accessibility_score}/100')
        metrics[1].metric('Total issues', total_issues)
        metrics[2].metric('Critical', severity_counts['Critical'])
        metrics[3].metric('Serious', severity_counts['Serious'])
        metrics[4].metric('Affected elements', affected_total)
        st.progress(accessibility_score / 100)
        st.markdown(f'**Automated scan rating:** {score_status}')
        st.caption('Estimated score: 100 minus weighted detected issue counts (critical 15, serious 10, moderate 5, minor 2, unknown 5), minimum 0. Not a WCAG compliance score; 100 does not guarantee accessibility.')
        section('▥', 'Visual analytics', 'See the scan results at a glance.')
        chart_col1, chart_col2 = st.columns(2, gap='large')
        chart_data = pd.DataFrame({'Severity': [k for k in COLORS if k != 'Unknown' or severity_counts[k]], 'Issues': [v for k,v in severity_counts.items() if k != 'Unknown' or v]})
        with chart_col1:
            st.markdown('#### Severity distribution')
            if total_issues:
                fig = px.bar(chart_data, x='Severity', y='Issues', color='Severity', color_discrete_map=COLORS, text='Issues')
                fig.update_traces(textposition='outside', cliponaxis=False)
                fig.update_layout(height=350, paper_bgcolor=WHITE, plot_bgcolor=WHITE, font=dict(color=FOREST), showlegend=False, margin=dict(l=25,r=20,t=35,b=45), xaxis=dict(title='',color=FOREST), yaxis=dict(title='Number of issues',color=FOREST,rangemode='tozero',dtick=1,gridcolor='#E8EFE7'))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar':False})
            else:
                success_card('Looking good!', 'No violations were detected by this automated scan.')
            st.markdown('#### Severity breakdown')
            st.dataframe(chart_data, hide_index=True, use_container_width=True)
        with chart_col2:
            st.markdown('#### Affected elements by issue')
            affected_rows = [{'Issue':str(i.get('id') or i.get('help') or 'Unknown issue'), 'Affected elements':affected_count(i)} for i in issues if affected_count(i)]
            if affected_rows:
                data = pd.DataFrame(affected_rows).groupby('Issue', as_index=False)['Affected elements'].sum()
                fig = px.bar(data, x='Affected elements', y='Issue', orientation='h', text='Affected elements')
                fig.update_traces(marker_color=FOREST, textposition='outside', cliponaxis=False)
                fig.update_layout(height=max(350, 35*len(data)+80), paper_bgcolor=WHITE, plot_bgcolor=WHITE, font=dict(color=FOREST), margin=dict(l=25,r=30,t=35,b=45))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar':False})
                st.dataframe(data, hide_index=True, use_container_width=True)
            else:
                st.info('No affected elements were reported for this scan.')
        section('⚑', 'Detected issues', 'Open an item to inspect its details and guidance.')
        if not issues:
            success_card('No accessibility violations detected', 'The automated scan did not identify any issues on this page.')
        for issue in issues:
            name = issue.get('help') or issue.get('id') or 'Accessibility issue'
            with st.expander(f'{severity(issue)} — {name} ({affected_count(issue)} affected elements)'):
                st.write(str(issue.get('description') or 'No description supplied.'))
                help_url = issue.get('help_url') or issue.get('helpUrl')
                if help_url:
                    st.write('Reference:', str(help_url))
                nodes = issue.get('element_details') or issue.get('nodes') or issue.get('examples') or issue.get('elements') or issue.get('affected_nodes') or issue.get('sample_nodes') or []
                if isinstance(nodes, list):
                    for node in nodes[:5]:
                        if not isinstance(node, dict):
                            st.write(str(node))
                            continue
                        selector = node.get('target') or node.get('selector')
                        if selector:
                            st.write('Selector:', selector)
                        if node.get('html'):
                            st.code(str(node['html']), language='html')
                        summary = node.get('failure_summary') or node.get('failureSummary')
                        if summary:
                            st.write(str(summary))
        section('✦', 'Your AI accessibility assistant', 'Turn scan findings into clear next steps.')
        st.markdown('''<div class="ai-card"><div class="ai-title">Let's make your website more inclusive.</div><div class="ai-copy">Ask the assistant to explain the detected issues and suggest practical improvements in beginner-friendly language.</div></div>''', unsafe_allow_html=True)
        if st.button('✦ Generate AI analysis', use_container_width=True):
            with st.spinner('Generating AI recommendations...'):
                try:
                    st.session_state.ai_report = generate_report(result)
                except Exception as exc:
                    st.session_state.ai_report = None
                    st.error(f'AI analysis failed: {exc}')
        if st.session_state.ai_report:
            st.markdown('### AI recommendations')
            st.markdown(str(st.session_state.ai_report))
            st.caption('Review AI suggestions before applying changes to your website.')
        section('⇩', 'Take your report with you', 'Download your audit as a CSV or PDF file.')
        columns = ['Website','Accessibility score','Issue ID','Severity','Description','Affected elements','Help URL']
        rows = [
            [
                csv_safe(result.get('url')),
                accessibility_score,
                csv_safe(i.get('id')),
                severity(i),
                csv_safe(i.get('description')),
                affected_count(i),
                csv_safe(i.get('help_url') or i.get('helpUrl'))
            ]
            for i in issues
        ]
        if not rows:
            rows = [[csv_safe(result.get('url')), accessibility_score, '', '', 'No violations detected by automated scan', 0, '']]
        report = pd.DataFrame(rows, columns=columns)
        st.download_button('⇩ Download audit report', data=report.to_csv(index=False).encode('utf-8-sig'), file_name='accessable_audit.csv', mime='text/csv', use_container_width=True)
        try:
            pdf_data = build_pdf(result, issues, accessibility_score, severity_counts, st.session_state.ai_report)
            st.download_button('⇩ Download PDF report', data=pdf_data, file_name='accessable_audit.pdf', mime='application/pdf', use_container_width=True)
        except Exception as exc:
            st.warning('PDF generation failed. The CSV report is still available.')
        st.caption('Note: Automated accessibility testing cannot guarantee complete WCAG compliance. Manual testing is also necessary.')

st.markdown('<div class="footer"><strong>access.able</strong><br>Building a more inclusive digital world, one page at a time.</div>', unsafe_allow_html=True)
