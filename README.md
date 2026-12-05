# ITIPTECH Final Practical Examination

## Project
**Integrated Python Student Records Processing and Backup System**

This project checks system information, reads student records from XML, generates an HTML report, and safely backs up project files.

## Folder Structure
```text
ITIPTECH_FinalExam_YourSurname/
|-- Data/
|   |-- students.xml
|-- Reports/
|   |-- students.xsl
|   |-- students.html
|-- Backups/
|-- Logs/
|-- Screenshots/
|-- system_info.py
|-- sax_reader.py
|-- dom_reader.py
|-- xpath_report.py
|-- transform_report.py
|-- safe_backup.py
|-- test_record.txt
|-- README.txt
```

## Requirements
- Python 3
- Install `lxml`:

```bash
pip install lxml
```

## How to Run

Run these commands from the main project folder:

```bash
# Part A - System info
python3 system_info.py

# Part B - XML parsing
python3 sax_reader.py
python3 dom_reader.py

# Part C - XPath and XSLT report
python3 xpath_report.py
python3 transform_report.py

# Part D - Backup
python3 safe_backup.py --dry-run
python3 safe_backup.py
```

> Note: If your backup script uses a different dry-run option, follow the option used in `safe_backup.py`.

## Expected Output
- `system_info.py` shows system/computer info and checks required folders/files.
- `sax_reader.py` and `dom_reader.py` display all 6 student records.
- `xpath_report.py` shows XPath results and average grade (`1.63`).
- `transform_report.py` creates `Reports/students.html`.
- `safe_backup.py` copies files to `Backups/`, skips duplicates, and writes `Logs/backup.log`.

## DO THIS FIRST (Everyone)

| Done | Task | Details | Output |
|:---:|---|---|---|
| - [x] | Create project folder | Create `ITIPTECH_FinalExam_YourSurname/` with the exact required folders | Correct folder structure |
| - [x] | Add supplied XML | Put the given `students.xml` in `Data/` (do not change it) | `Data/students.xml` |
| - [ ] | Install dependency | Run `pip install lxml` | `lxml` ready for XPath/XSLT |

## Group Task Distribution

| Group | Main Responsibility | What to Do | Files to Finish | Needs From Others |
|---|---|---|---|---|
| **Group 1 – Setup & Backup** | System info, backup, logging | Create `system_info.py`, `safe_backup.py`, backup log, and README updates. | `system_info.py`, `safe_backup.py`, `Logs/backup.log`, `Backups/`, `README.txt` | Shared setup; final `Reports/students.html` for final backup |
| **Group 2 – XML Parsing & XPath** | Read and query XML | Create SAX, DOM, and XPath scripts. Check expected results. | `sax_reader.py`, `dom_reader.py`, `xpath_report.py` | `Data/students.xml` |
| **Group 3 – Report, Testing & Submission** | HTML report, testing, scheduling, final zip | Create XSLT/report, test all programs, collect screenshots, prepare final submission. | `Reports/students.xsl`, `transform_report.py`, `Reports/students.html`, `test_record.txt`, `Screenshots/`, final `.zip` | All files from Group 1 & 2 |

## Group 1 Checklist – Setup & Backup

- [x] Create/check required folder structure
- [ ] Make `system_info.py` show: OS name, OS version/release, machine architecture, Python version, current user, current working directory
- [ ] Check required paths using `pathlib`
- [ ] Auto-create `Reports/` if missing
- [ ] Make `safe_backup.py` backup `Data/` and `Reports/` to `Backups/`
- [ ] Add dry-run mode (preview only, no copying)
- [ ] Use `shutil.copy2()` for actual backup
- [ ] Skip existing backup files (do not overwrite)
- [ ] Handle errors: `FileNotFoundError`, `PermissionError`, `OSError`
- [ ] Write logs to `Logs/backup.log`
- [ ] Show backup summary (copied/skipped/failed)
- [ ] Update `README.txt` with run instructions

## Group 2 Checklist – XML Parsing & XPath

- [x] Make `sax_reader.py` using `xml.sax`
- [x] Read student `id`, `program`, `name`, and `grade`
- [x] Handle SAX text buffering correctly
- [ ] Display all 6 student records in SAX output (needs verification/fix)
- [x] Make `dom_reader.py` using `xml.dom.minidom`
- [x] Use namespace-aware `getElementsByTagNameNS()` with `http://example.edu/ipt1`
- [ ] Display all 6 student records and total count in DOM output (needs verification)
- [ ] Make `xpath_report.py` using `lxml.etree`
- [ ] Get all student IDs and names
- [ ] Get all BSIT students
- [ ] Get total number of students
- [ ] Get students with grades below `1.75`
- [ ] Calculate average grade and display as `1.63`

## Group 3 Checklist – Report, Testing & Submission

- [ ] Create `Reports/students.xsl`
- [ ] Add XSLT and XML namespace declarations
- [ ] Set report title to `Student Academic Report`
- [ ] Create table columns: Student ID, Student Name, Program, Grade
- [ ] Show all 6 students and total record count in report
- [ ] Make `transform_report.py` to generate `Reports/students.html`
- [ ] Run and test all programs
- [ ] Complete `test_record.txt` with PASS/FAIL results
- [ ] Include missing XML file error test (restore correct filename after)
- [ ] Verify one backup copy using file size or SHA-256
- [ ] Take screenshots (system info, SAX, DOM, XPath, HTML report, dry-run, actual backup, scheduling)
- [ ] Prepare scheduling evidence: `ITIPTECH_Practical_Backup_Demo` or approved written config
- [ ] Disable/delete temporary scheduled task after demo
- [ ] Create final zip: `ITIPTECH_FinalExam_YourSurname.zip`

## Simple Handoff Order

| Step | Who | Action |
|---:|---|---|
| 1 | Everyone | Create same folder structure and add `students.xml`. |
| 2 | Group 1 & 2 | Work in parallel. |
| 3 | Group 3 | Create XSLT and generate `students.html`. |
| 4 | Group 1 | Run final backup after `students.html` is ready. |
| 5 | Group 3 | Complete tests, screenshots, scheduling evidence, and final zip. |
| 6 | Everyone | Final check before submission. |

## Final Check Before Submission

- [ ] All required filenames and folders are correct
- [ ] `Data/students.xml` is unchanged
- [ ] All scripts run without errors
- [ ] Backup does not overwrite existing files
- [ ] `Logs/backup.log` has required backup details
- [ ] `test_record.txt` is complete
- [ ] Screenshots are included
- [ ] `README.txt` is included
- [ ] Final zip contains only required/project files

## Notes
- Keep all work inside the project folder.
- Do not use personal/system/network/external folders as source or destination.
- Do not store passwords or credentials in files.
- Do not use destructive commands (delete, format, etc.).
