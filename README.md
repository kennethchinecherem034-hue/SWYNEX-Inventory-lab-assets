# Task 01 - Inventory lab assets

This project uses fictional practice data only.

## My assumptions
- I am using practice-data.csv, which has 24 records and 6 fields.
- The file does not say who owns each asset, so I will write NOT_SUPPLIED
  for owner and I will not guess owners.
- Every different asset name (LAB-01, LAB-02, LAB-03) counts as one asset.
- I will not fill in missing values silently.

## Tools
- Kali Linux (VirtualBox), terminal, nano
- Python 3.14 (standard library only: csv, re, sys, collections)

## Files
- original/ : untouched inputs (practice-data.csv, data-dictionary.csv, validation-template.csv)
- build_register.py : script that validates the input and builds the register
- asset-register.csv : the deliverable (asset_id, owner, event_count)
- validation-results.csv : 4 test cases with expected result, observed result and evidence
- tests/ : test input files I made (synthetic variants of the practice data)
- evidence/ : saved terminal output of each test

## How to reproduce
1. cd into the project folder.
2. Run: python3 build_register.py original/practice-data.csv asset-register.csv
3. The script checks the header, empty fields, duplicate event_id and asset format (LAB-NN). If any check fails it prints the errors and writes no file.
4. If all checks pass, it groups events by asset and writes one row per asset.

## Result
LAB-01 = 8 events, LAB-02 = 10 events, LAB-03 = 6 events. Owner is NOT_SUPPLIED for all three.

## Validation summary
T01 normal input, T02 empty input, T02b blank asset, T03 duplicate event_id and bad asset format. All four behaved as expected (see validation-results.csv and evidence/).

## Limitations
- The supplied data has no owner field, so owners are not recorded.
- Only 3 assets are in the sample. The LAB-NN format rule is an assumption based on those values.
- The register counts events per asset. It has no hardware details such as type, location or IP address.

## Synthetic data note
All data in this project is fictional practice data or synthetic test data made from it. No real systems, accounts, passwords or personal data were used.
