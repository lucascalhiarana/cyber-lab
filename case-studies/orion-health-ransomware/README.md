\# Orion Health Services Ransomware Incident



\## Overview



This case study analyses a simulated ransomware incident at Orion Health Services, a healthcare technology provider operating in Australia and New Zealand. The initial access was a phishing email with a malicious Excel attachment sent to a Finance team member.



\## Incident impact



\- \*\*Operations:\*\* Employees were locked out of systems. The file server, HR and Finance systems, and part of the backup server were affected.

\- \*\*Data confidentiality:\*\* Payroll records, patient appointment schedules, and internal credentials were listed as compromised.

\- \*\*Recovery:\*\* Partial encryption of the backup server may make recovery more difficult.

\- \*\*Financial and reputational impact:\*\* Investigation, recovery, service disruption, and reduced trust may create costs for the organisation.



The scenario does not confirm whether the compromised data was copied outside the network. This should be investigated before stating that data exfiltration occurred.



\## Response priorities



1\. Contain affected systems and investigate the suspicious outbound traffic.

2\. Protect remaining backups and assess whether they can be safely restored.

3\. Investigate compromised credentials and secure affected accounts.

4\. Recover systems from verified clean backups.

5\. Assess the scope of data exposure and communicate findings to the appropriate stakeholders.



The ransom payment should not be treated as a guarantee that files will be restored or that stolen data will not be disclosed.



\## Evidence gaps



\- Whether data was exfiltrated.

\- Which accounts and systems were accessed.

\- Whether clean backups are available.

\- The duration and full scope of the incident.



\## Learning reflection



Explain which impact you would prioritise first and what evidence you would need to confirm the full scope of the breach.

