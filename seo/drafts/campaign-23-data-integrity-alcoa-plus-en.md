# Campaign 23 — Pharmaceutical Data Integrity and ALCOA+
**Editorial draft | English | Not published**

**Proposed title:** Pharmaceutical Data Integrity: ALCOA+ Principles, GMP Documentation and Compliance  
**Proposed slug:** `pharmaceutical-data-integrity-alcoa-plus`  
**Audience:** Pharmacy and pharmaceutical students, QA/QC professionals, production teams, laboratory personnel, IT/CSV specialists and pharmaceutical-industry readers.

## Introduction
Pharmaceutical decisions depend on records. A batch may be released, rejected, investigated or recalled based on manufacturing records, laboratory results, equipment logs, environmental monitoring, distribution records and other evidence. If those records are incomplete, altered without traceability or impossible to reconstruct, confidence in the decision is weakened.

**Data integrity** is the degree to which data are complete, consistent, accurate, trustworthy and reliable throughout their lifecycle. It is not simply an IT issue or a matter of neat handwriting. It depends on people, procedures, facilities, equipment, software, governance and a culture in which accurate reporting is expected.

The ALCOA+ principles provide a practical way to think about reliable GxP records. WHO's 2021 guideline covers paper, electronic and hybrid systems across GxP activities. PIC/S PI 041-1 (effective 1 July 2021) provides guidance on data management and integrity in GMP/GDP inspections. FDA's 2018 guidance explains data integrity expectations in the context of US drug CGMP. These documents are useful references, but their legal scope and applicability differ by jurisdiction.

## 1. What is data integrity?
Data integrity means that information remains complete, consistent and accurate, and can be trusted for the purpose for which it is used. In a regulated pharmaceutical environment, the record should allow the relevant activity and decision to be reconstructed.

The data lifecycle may include:
- Creation and initial recording.
- Processing, calculations, review and approval.
- Modification, correction, reprocessing and transfer.
- Use in reports, batch decisions and regulatory submissions.
- Storage, backup, archival and retrieval.
- Retention and authorised disposition at the end of the retention period.

Controls should protect the data and the contextual information needed to interpret it throughout that lifecycle.

## 2. ALCOA+: the nine data-integrity characteristics
ALCOA describes five foundational characteristics. The “plus” commonly adds four further characteristics.

### A — Attributable
It should be possible to identify who performed an activity or recorded data, and when. Individual user accounts, signatures, timestamps and controlled record attribution help establish accountability. Shared logins undermine attribution.

### L — Legible
Records must remain readable and understandable throughout their required retention period. Handwritten entries should be clear; electronic records should be retrievable in a usable form.

### C — Contemporaneous
Record the activity when it is performed, or as close to the event as the approved procedure allows. Delayed recording increases the risk of memory-based errors and retrospective reconstruction.

### O — Original
Preserve the original record or a verified true copy. For electronic systems, original data may include the electronic file, associated metadata, audit trails and relevant processing information—not merely a printed summary.

### A — Accurate
Data should correctly represent the activity, observation or result. Use suitable methods, calibrated equipment where required, controlled calculations and documented review. Errors must be corrected transparently, without obscuring the original entry.

### Plus: Complete
Include all relevant data, including repeat, invalidated, aborted or atypical results where they form part of the record. Do not selectively retain only results that support a preferred conclusion.

### Plus: Consistent
Records should follow a coherent sequence, with appropriate date/time information and traceable relationships between steps. Changes, repeat tests and reprocessing should be explainable.

### Plus: Enduring
Records should remain preserved and protected for the required retention period. Paper and electronic records need appropriate environmental, security and media controls.

### Plus: Available
Records should be retrievable and accessible to authorised personnel when needed for review, investigation, inspection or other legitimate purposes.

ALCOA+ is a useful framework, not a substitute for specific legal requirements, validated system controls or a site's approved procedures.

## 3. Paper, electronic and hybrid records
Data integrity applies regardless of the medium.

**Paper records** may include batch manufacturing records, logbooks, worksheets, equipment-use records, cleaning records and signed forms. Good practices include controlled forms, clear contemporaneous entries, attributable signatures, traceable corrections and secure storage.

**Electronic records** may be generated by laboratory instruments, manufacturing equipment, LIMS, ERP, electronic batch record systems, spreadsheets and other applications. Controls may include unique user access, role-based permissions, secure timestamps, audit trails, validated intended use, backup and retrieval arrangements.

**Hybrid systems** combine paper and electronic records. The organisation should define which record is authoritative, how records are linked, where metadata and audit trails are retained, and how the complete record can be reconstructed. A paper printout may not contain all the information present in the electronic source system.

## 4. Raw data, metadata and audit trails
**Raw data** are the original records and relevant source information needed to reconstruct and evaluate the activity. The exact form depends on the technology and process.

**Metadata** are contextual information that gives data meaning. Examples can include the date and time, user identity, instrument or equipment ID, sample ID, method version, units, processing parameters and material or batch identifiers.

An **audit trail** is a secure, computer-generated, time-stamped record that enables reconstruction of actions relating to the creation, modification or deletion of an electronic record. It can show who changed information, what changed, when and—where required by the system and procedure—why. An audit trail is not simply a routine activity log, and its existence alone does not guarantee integrity. It must be protected, accessible and reviewed in a manner appropriate to risk and the relevant procedure.

For example, a chromatographic data package may require the original acquisition data, sequence information, method, processing parameters, integration changes, user attribution, audit trail and final report. Keeping only a printed chromatogram may omit information needed to understand how the result was generated and processed.

## 5. Common data-integrity risks in pharmaceutical operations
- Recording activities after the event without a justified, traceable process.
- Shared user accounts or inappropriate access privileges.
- Uncontrolled spreadsheets or undocumented formula changes.
- Deleting, overwriting or selectively excluding original results.
- Reprocessing analytical data without documented justification.
- Missing metadata or incomplete audit-trail review.
- Uncontrolled clock settings or inconsistent timestamps.
- Inadequate backup, restore testing or long-term archival arrangements.
- Paper/electronic records that cannot be reconciled.
- Pressure to alter, omit or present data selectively.
- Procedures that do not match how work is actually performed.

A risk assessment should consider the data's criticality, process, system design, user access, ability to detect changes and possible impact on product quality or patient safety.

## 6. Data governance: responsibility across the organisation
Data integrity requires clear governance and shared accountability.

**Senior management** should establish expectations, provide adequate resources and support a culture where concerns can be raised without retaliation.

**Quality Assurance** should oversee the quality system, approve relevant procedures, ensure appropriate risk assessment and review significant data-integrity concerns.

**QC and laboratory teams** should follow approved methods, retain relevant source data and metadata, document repeat or reprocessed work and ensure results are reviewed appropriately.

**Production and warehouse teams** should make accurate contemporaneous records and follow controlled processes for corrections, equipment logs and material traceability.

**IT and automation/CSV teams** should support secure configuration, access control, system lifecycle management, backup, restoration, time synchronisation and change control.

**All users** should protect their credentials, use approved systems, report errors or concerns promptly and never share passwords or conceal original records.

The organisation should define data owners, system owners, process owners and review responsibilities in procedures and governance documents.

## 7. Computerised systems and access controls
Computerised systems used for GxP activities should be suitable for their intended use and controlled throughout their lifecycle. The exact validation and assurance approach depends on the system, intended use, risk and applicable requirements.

Controls may include:
- Unique user accounts and role-based access.
- Least-privilege permissions and controlled administrator access.
- Secure authentication and timely access removal when roles change.
- Audit-trail functionality and appropriate review.
- Controlled configuration, change management and version control.
- Time synchronisation and secure timestamps.
- Backup, restoration testing, archival and retrieval.
- Incident management and periodic access review.
- Documented assessment of interfaces and data transfers.
- Supplier and service-provider oversight where relevant.

A system's purchase or installation does not itself establish that it is fit for GxP use. The organisation remains responsible for understanding, controlling and periodically reviewing the system in its actual operating context.

## 8. Practical controls in QC laboratories
Laboratory data can be vulnerable when instruments generate electronic records and analysts also create worksheets or reports. Practical controls include:

1. Define and retain the complete data package required for each test.
2. Use individual accounts and appropriate role permissions.
3. Control analytical methods, sequences, processing parameters and software configuration.
4. Preserve original runs, including aborted, repeated or atypical results where relevant.
5. Document the scientific and procedural justification for reprocessing or repeat analysis.
6. Review audit trails according to approved procedures and data risk.
7. Reconcile instrument output with worksheets, LIMS entries and reported results.
8. Ensure instrument clocks, user identities and sample identifiers are reliable.
9. Protect and test backup and restoration arrangements.
10. Train analysts and reviewers on the actual systems and data lifecycle.

These are risk-based control examples, not a universal checklist that replaces the applicable analytical procedure or regulatory requirement.

## 9. Practical controls in manufacturing and packaging
Manufacturing and packaging data may include batch records, equipment parameters, environmental readings, line-clearance checks, reconciliation, alarms, electronic records and manual entries.

Organisations should ensure that:
- Entries are made at the time of the activity and are attributable.
- Corrections preserve the original entry and follow the approved procedure.
- Critical process data are retained with relevant context and metadata.
- Equipment access and parameter changes are controlled.
- Electronic and paper records can be reconciled.
- Deviations, alarms and unexpected events are documented and investigated.
- Batch record review considers relevant source records, not only the final summary.

## 10. Spreadsheets and manual calculations
Spreadsheets are often used for calculations, trending, planning and reporting. Their risk depends on intended use and impact. Where a spreadsheet supports a GxP decision, controls should be proportionate to that use.

Consider:
- Approved templates and controlled versions.
- Restricted editing of formulas and critical cells.
- Independent verification of important calculations.
- Documented testing for intended use.
- Access control and change history where feasible.
- Protection and retention of input data and outputs.
- Clear ownership, review and periodic reassessment.

A password-protected spreadsheet is not automatically validated or compliant. Controls should address the actual risk and the way the file is used.

## 11. What happens when a data-integrity concern is identified?
Do not delete, overwrite or attempt to conceal the original information. Follow the approved deviation or quality-event procedure. Preserve relevant records, metadata, audit trails, system logs and related evidence. Notify the appropriate quality and system owners promptly.

The investigation should establish what happened, the scope of potentially affected data, systems, products and decisions, whether any records or reports are unreliable, and whether external notification or other action may be required under applicable rules. Assess the impact on previous batch decisions or submissions where relevant. Root-cause analysis and CAPA should address both immediate weaknesses and systemic causes. Do not assume misconduct before evidence is assessed, but do not dismiss a serious signal as a simple clerical error without investigation.

## 12. A practical example: chromatographic reprocessing
**Scenario:** During review of an HPLC result, an analyst changes integration parameters and the reported value changes.

**Good practice:** Preserve the original acquisition and processing records. Ensure the system identifies the user and records the change in the audit trail. Document the scientific reason for reprocessing under the approved procedure. A qualified reviewer assesses the original and reprocessed results, relevant metadata, method suitability and any impact on the reported result or batch decision.

**Poor practice:** Reprocess until a passing result appears, omit the original run, use another person's account or provide only a final printed report without the source data needed to reconstruct the work.

The example illustrates why data integrity is about the complete data lifecycle—not simply whether the final number looks acceptable.

## 13. Data-integrity self-assessment checklist
Use this as a discussion aid and adapt it to the organisation's procedures and risk assessment:

- Are data owners and system owners clearly assigned?
- Can each user be uniquely identified?
- Are records made contemporaneously?
- Are original records and relevant metadata retained?
- Can changes be reconstructed through appropriate audit trails?
- Are audit trails reviewed according to approved procedures and risk?
- Are repeat, aborted and atypical results retained and explained?
- Are spreadsheets and manual calculations controlled?
- Are backup, restore, archival and retrieval tested?
- Are paper, electronic and hybrid records linked and reconcilable?
- Are access rights reviewed and removed when no longer required?
- Can the organisation reconstruct the evidence supporting a batch or quality decision?
- Do training and procedures reflect actual working practices?
- Are data-integrity events investigated and CAPA effectiveness assessed?

## 14. Bangladesh context
Pharmaceutical organisations in Bangladesh should assess data-integrity controls against applicable DGDA requirements, relevant national laws and regulations, licence conditions and approved quality-system procedures. International guidance from WHO, PIC/S, FDA or other regulators can provide valuable technical direction, but the legal status and applicability of each document must be checked. A foreign regulator's guidance should not be presented as Bangladesh law without a clear legal basis.

## Key takeaways
- Data integrity is an organisational quality responsibility, not just an IT task.
- ALCOA+ helps explain the characteristics of reliable records.
- Raw data, metadata and audit trails may all be needed to reconstruct an activity.
- Paper, electronic and hybrid records each require appropriate controls.
- Access, system lifecycle, backup, review and governance should be risk-based.
- Never hide, delete or selectively present original data.
- Investigate concerns objectively and address systemic causes.

## References
1. WHO. **Guideline on data integrity**, WHO Technical Report Series No. 1033, Annex 4 (2021). https://cdn.who.int/media/docs/default-source/medicines/norms-and-standards/guidelines/inspections/trs1033-annex4-guideline-on-data-integrity.pdf
2. PIC/S. **PI 041-1: Good Practices for Data Management and Integrity in Regulated GMP/GDP Environments** (adopted 1 June 2021; effective 1 July 2021). https://picscheme.org/docview/4234
3. US FDA. **Data Integrity and Compliance With Drug CGMP: Questions and Answers, Guidance for Industry** (December 2018). https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers
4. WHO. **Guideline on good data and record management practices**, WHO Technical Report Series No. 996, Annex 5 (2016; superseded by the 2021 WHO guideline). https://www.who.int/publications/m/item/trs996-annex05

**Educational disclaimer:** This article is for general educational purposes. It does not replace applicable law, regulatory advice, a site's approved procedures or decisions by its authorised quality unit.