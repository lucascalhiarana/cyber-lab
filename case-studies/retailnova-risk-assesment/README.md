\# RetailNova Cybersecurity Risk Assessment



\## Overview



This case study identifies cybersecurity risks for a simulated Australian retailer with e-commerce, mobile, cloud-connected point-of-sale, SAP, Salesforce, AWS, and third-party services.



\## Initial risk register



| ID | Risk scenario | Evidence from the scenario | Potential weakness to verify | Suggested treatment |

|---|---|---|---|---|

| R-01 | Phishing leads to compromised employee credentials and unauthorised access to customer data. | A phishing incident compromised credentials in 2023. | Employee susceptibility to phishing; the MFA status is not specified. | Provide role-specific phishing training and implement phishing-resistant MFA for remote access and accounts that can access customer data. |

| R-02 | A third-party vendor breach exposes customer data. | A marketing vendor exposed 5,000 customer email addresses in 2025. | Vendor security controls and access restrictions are not specified. | Assess vendor security, limit shared data, and review vendor access regularly. |

| R-03 | Ransomware disrupts e-commerce and store systems. | A ransomware attempt was blocked in 2024 but caused two hours of downtime. | Network segmentation and tested recovery plans are not specified. | Test recovery plans, protect and test backups, and review network segmentation. |



\## Risk scoring



R-01 was initially assessed as \*\*Possible (3)\*\* for likelihood and \*\*Major (4)\*\* for consequence, resulting in a \*\*High\*\* rating in the supplied matrix.



Assess the likelihood, consequence, inherent rating, and residual rating for R-02 and R-03. Record the reasoning for each score and distinguish confirmed controls from controls that still need to be verified.



\## Assessment limitations



The scenario does not specify the company’s MFA deployment, vendor review process, network segmentation, or backup recovery testing. These are information gaps to validate, not confirmed security failures.



\## Learning reflection



Explain which risk you would address first, how you chose its rating, and what additional evidence could change your assessment.

