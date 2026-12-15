# OmniForge Materials Ltd. | Employee Central Payroll

## The Story

OmniForge is a fictional 46,000-employee materials group across 31 countries, as in HR02. The payroll lab assumes a first wave of two plants with 2,400 workers in one approved localization. Country selection, contracted availability and legal obligations are Explore decisions. A late shutdown shift file and a retroactive premium correction put first pay at risk. Learners decide whether to release, hold or invoke a rehearsed fallback.

## Hire-to-Pay Architecture

Recruiting and onboarding hand off a completed hire to EC. EC owns approved effective-dated worker records. Approved time comes from the designated time source. ECP receives mapped payroll inputs and calculates payroll. EC Data Replication Monitor and ECP application logs supply replication evidence. Payroll Control Center (where in scope) coordinates validation and exception review. Finance reconciles and posts results. Treasury approves payment and monitors acknowledgements. Plant readiness stays with plant operations.

## Fit-to-Standard Decisions

Demonstrate PTP replication and the payroll control record in the selected product edition. Confirm payroll control, time integration, localization, PCC and posting capabilities against the tenant and contracted scope. Treat shift-premium mapping and exception thresholds as design decisions. Take bank format gaps and local obligations to the responsible owners. Record the demonstrated evidence and the decision for each item.

## Release Gates

Use two comparable parallel payroll cycles as a case assumption. Tie out employee counts, gross-to-net variances by employee and currency, finance posting, and bank controls. Hold if a critical replication or pay variance is unresolved, a control total fails, or an approval is missing. Payroll, Finance and Treasury sign their own controls. Record the fallback decision before bank transmission.

## Business Case

Reduce avoidable first-pay errors, undetected shift premium variance and manual exception handling. Baseline first-pay accuracy, payroll exceptions per 1,000 workers, time-to-resolution, out-of-cycle correction rate and hours spent on reconciliation. Report pilot results against a legacy baseline with equivalent population and periods. Avoid a monetary benefit claim until the baseline and realization assumptions are signed.

## Operating Model

Local payroll owns exceptions and country-policy decisions. EC owns approved data corrections, Integration owns replication recovery, Finance owns posting approval, and Treasury owns bank release. Hypercare exits only after first-cycle evidence, monitoring and open work are accepted by operations.

## LIME 12 Learning Map

HR02 provides the upstream hiring handoff. HR01 provides EC foundations. HR07 owns payroll architecture and assurance. HR08 supplies approved time. Finance owns posting reconciliation. Use Flow to map handoffs, Design for standards, Connect for replication, Validate for parallel payroll, Govern for release, and Support for hypercare.

## Tabletop labs

### LAB-01 · Employee Master Data API Disabled

Before the first PTP dry run, the API option in HRSFEC_PTP_CONFIG is disabled. Capture the environment, screen state, applicable edition, role and setup prerequisites. Stage a synthetic test employee only after approved diagnosis.

**Decision and evidence**  
Hold replication readiness until the option is explained and an EC/ECP confirmation is demonstrated. Escalate with redacted screen, timestamps, system version and evidence.

### LAB-02 · Late Shift and Retro Premium

Plant A submits 42 late shifts after the case cutoff. A previous-period premium correction also arrives while payroll is locked. Use separately identified populations and inspect the payroll control record.

**Decision and evidence**  
Route each item through its authorized correction path. Evidence includes origin period, affected records, settlement period and reconciliation. Do not move the payroll status as an unapproved shortcut.

### LAB-03 · Matching Totals, Wrong People

Two workers in a synthetic parallel run have +125 and −125 net variance in the same currency. The aggregate net delta is zero. Treasury is waiting on the file.

**Decision and evidence**  
Hold the release. Show 250 absolute variance and two exception records. Reconcile the corrected employee-level output, posting and bank totals and obtain approvals before transmission.

## References

- [SAP Help · Point-to-point integration](https://help.sap.com/docs/successfactors-employee-central-payroll/implementing-employee-central-payroll-based-on-sap-human-capital-management-for-sap-erp-hcm/setting-up-point-to-point-integration)
- [SAP Help · Payroll control record](https://help.sap.com/docs/successfactors-employee-central-payroll/implementing-employee-central-payroll-based-on-sap-human-capital-management-for-sap-erp-hcm/payroll-control-record)
- [SAP Help · Payroll Control Center](https://help.sap.com/docs/successfactors-employee-central-payroll/implementing-payroll-control-center-for-employee-central-payroll-based-on-human-capital-management-for-sap-s-4hana/integrate-payroll-control-center-in-employee-central)
- [OmniForge recruiting companion](https://nbnayak88.github.io/learning-township/01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR02-ATA2-Architecting-Autonomous-Talent-Acquisition/02-HR02-MAT-materials/05-Ultimate/bootcamp/omniforge-smartrecruiters/)
- [LIME 12 · HR architecture](https://nbnayak88.github.io/learning-township/lime12/#hr)
