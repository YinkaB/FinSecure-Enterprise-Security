FinSecure — Security Analytics and Reporting Dashboard

Project Overview

This project demonstrates the development of an interactive security monitoring and reporting dashboard for a simulated financial services organization.

The dashboard enables security analysts to visualize security alerts, monitor critical incidents, examine alert classifications and generate security reports.

Project Objectives

* Improve visibility into security alerts.
* Monitor critical security events.
* Analyze true-positive and false-positive classifications.
* Support security incident prioritization.
* Automate security reporting through CSV exports.

Technologies Used

* Python
* Pandas
* Streamlit
* Altair
* Visual Studio Code
* CSV-based synthetic security data

Implementation

1. Created a synthetic security alert dataset.
2. Imported and processed security records using Pandas.
3. Developed an interactive dashboard using Streamlit.
4. Implemented severity-based filtering.
5. Created security metrics and visualization charts.
6. Added a security incident records table.
7. Implemented CSV report export functionality.

Observed Results

Security Metric	Result
Total Alerts	10
Critical Alerts	2
True Positives	6
False Positives	3
Critical Alert Percentage	20%
True Positives as a Share of All Alerts	60%
False Positives as a Share of All Alerts	30%

One alert is not represented by the displayed true-positive and false-positive counts and requires classification review.

Security Relevance

The dashboard simulates reporting activities performed within a Security Operations Centre (SOC), including alert triage, incident prioritization, security monitoring and management reporting.

Technical Challenges

During implementation, a compatibility issue between Streamlit and Altair prevented the dashboard from launching. The dependency issue was resolved, and the application was successfully launched in a local Python virtual environment.

Running the Application

From the project directory, install the required dependencies:

python -m pip install -r requirements.txt

Launch the dashboard:

python -m streamlit run app.py

Limitations

This project uses fictional security alert data and does not connect to a production SIEM, endpoint detection platform or financial services infrastructure.

The dashboard provides reporting and visualization capabilities but does not independently detect or respond to security threats.

Future Improvements

* Integrate Microsoft Sentinel security alerts.
* Implement automated alert ingestion.
* Add incident response time metrics.
* Introduce role-based access control.
* Implement automated management reporting.

Author

Adeyinka Babatolu

Cybersecurity Portfolio — FinSecure Enterprise Security Lab



## Dashboard Screenshots

### Dashboard Overview
![Dashboard Overview](Screenshots/01-dashboard-overview.png)

### Critical Alert Filtering
![Critical Alerts](Screenshots/02-critical-alert-filter.png)

### Alert Classification
![Alert Classification](Screenshots/03-alert-classification.png)

### Security Incident Records
![Incident Records](Screenshots/04-security-incident-records.png)

### Security Report Export
![Report Export](Screenshots/05-security-report-export.png)