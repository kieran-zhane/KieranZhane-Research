# UK-23 (E4) data manifest

All files retrieved 2026-07-20 from the NESO Data Portal (CKAN API, api.neso.energy),
open direct downloads, no account or wall of any kind. Licence for every file:
NESO Open Data Licence (as declared by the portal packages). Raw files live in
data/raw/ (gitignored); sha256 and byte counts below are the integrity record.

| file | dataset (portal slug) | bytes | sha256 (first 16) | coverage |
|---|---|---|---|---|
| dfs_2022-23_live_utilisation.csv | demand-flexibility-service-live-events | 39,420 | 5339630e4533b9e5 | Winter 2022/23 live events (23-24 Jan 2023), per unit-window |
| dfs_2022-23_live_summary.csv | demand-flexibility-service-live-events | 554 | b560734f8d52c588 | Winter 2022/23 live event windows incl. settled volume/cost |
| dfs_2022-23_live_requirement.csv | demand-flexibility-service-live-events | 187 | 93fcb6a533552661 | Winter 2022/23 live service requirements |
| dfs_2022-23_live_notifications.csv | demand-flexibility-service-live-events | 1,293 | c6e0aaa4f267357a | Winter 2022/23 live industry notifications |
| dfs_2022-23_test_utilisation.csv | demand-flexibility-service-test-events | 145,098 | 62e942ea6ac5eb28 | Winter 2022/23 test events (Nov 2022 - Mar 2023), per unit-window |
| dfs_2022-23_test_summary.csv | demand-flexibility-service-test-events | 2,874 | d5244f364cde5c9e | Winter 2022/23 test event windows incl. settled volume/cost |
| dfs_2022-23_test_requirement.csv | demand-flexibility-service-test-events | 1,164 | 98f2e3c159db8411 | Winter 2022/23 test service requirements |
| dfs_2022-23_test_notifications.csv | demand-flexibility-service-test-events | 8,730 | e96c5fed36f9b8bc | Winter 2022/23 test industry notifications |
| dfs_2023-24_utilisation.csv | demand-flexibility-service | 168,260 | 23c27ea972c6a476 | Winter 2023/24 (Nov 2023 - Mar 2024), test+live, per unit-window |
| dfs_2023-24_summary.csv | demand-flexibility-service | 1,899 | 01be5836b58b8348 | Winter 2023/24 event windows incl. settled volume/cost |
| dfs_2023-24_requirement.csv | demand-flexibility-service | 21,755 | b6411b0458ab3856 | Winter 2023/24 service requirements |
| dfs_2023-24_notifications.csv | demand-flexibility-service | 4,501 | 7a8cf000fe2d1595 | Winter 2023/24 industry notifications |
| dfs_2025-26_archive_utilisation.csv | demand-flexibility | 1,124,609 | 133d01608acaf2de | 29 Nov 2024 - 27 Mar 2026 (winters 2024/25 and 2025/26 plus summer 2025), per unit-window |
| dfs_2025-26_archive_summary.csv | demand-flexibility | 57,831 | 4fdd2f73d5434229 | 29 Nov 2024 - 27 Mar 2026 event windows incl. settled volume/cost |
| dfs_2025-26_archive_requirement.csv | demand-flexibility | 534,921 | c79b15155ed0cb8a | 29 Nov 2024 - 27 Mar 2026 service requirements incl. eligible participants |
| dfs_2025-26_archive_notifications.csv | demand-flexibility | 22,082 | b746d964dd3eb8bf | 29 Nov 2024 - 27 Mar 2026 industry notifications |
| dfs_current_utilisation.csv | demand-flexibility | 493,763 | ed53dc3271bb0268 | 2026/27 service year from Apr 2026 (zone-based schema), per unit-window |
| dfs_current_summary.csv | demand-flexibility | 49,776 | 077678e910ce5195 | 2026/27 service year event windows (settlement in progress) |
| dfs_current_requirement.csv | demand-flexibility | 223,533 | b6e56b7c7436fc92 | 2026/27 service year requirements incl. zonal caps |
| demanddata_2022.csv | historic-demand-data | 1,682,356 | fc6bd5d5a8e8b909 | Half-hourly GB demand outturn (ND, TSD, embedded, flows), calendar 2022 |
| demanddata_2023.csv | historic-demand-data | 1,732,679 | cb6f7b91dd6a5def | Half-hourly GB demand outturn, calendar 2023 |
| demanddata_2024.csv | historic-demand-data | 1,809,707 | fa7895b6e9ab5eb1 | Half-hourly GB demand outturn, calendar 2024 |
| demanddata_2025.csv | historic-demand-data | 1,869,771 | 8b8be946bbb084bc | Half-hourly GB demand outturn, calendar 2025 |
| demanddata_2026.csv | historic-demand-data | 918,220 | df2c36ccd3f75193 | Half-hourly GB demand outturn, calendar 2026 to mid July |
| da_demand_forecast_historic.csv | 1-day-ahead-demand-forecast | 3,828,599 | c220badc59357825 | Day-ahead national demand forecast archive, cardinal points, 2 Jan 2018 - 21 Jul 2026, with forecast timestamps |
| da_demand_forecast_current.csv | 1-day-ahead-demand-forecast | 540 | 1fd9c5dea54f26b8 | Latest day-ahead cardinal-point forecast (single day) |

Full source URLs (portal resource downloads):

- dfs_2022-23_live_utilisation.csv: https://api.neso.energy/dataset/328b830b-4a8e-4dce-a14b-be91ed926b95/resource/4e87244e-2479-4e6e-84c2-698dffaca41f/download/dfs-participant-utilisation-report-live2501231600.csv
- dfs_2022-23_live_summary.csv: https://api.neso.energy/dataset/328b830b-4a8e-4dce-a14b-be91ed926b95/resource/011f1a15-f63f-4a95-b1eb-453e5ffcd176/download/utilisation-report-summary-live2501231600-fs.csv
- dfs_2022-23_live_requirement.csv: https://api.neso.energy/dataset/328b830b-4a8e-4dce-a14b-be91ed926b95/resource/663f3f82-fec8-4c9a-a837-df5db8690a6f/download/dfs-service-requirement-live230120231430.csv
- dfs_2022-23_live_notifications.csv: https://api.neso.energy/dataset/328b830b-4a8e-4dce-a14b-be91ed926b95/resource/a59a9d56-af4b-4044-b0c8-6379ce1213f8/download/service-update-industry-notifications-live070320231430.csv
- dfs_2022-23_test_utilisation.csv: https://api.neso.energy/dataset/22bc9bdd-4919-439a-95b8-5213bb3bdf4c/resource/fc466b76-6823-4dd9-8b4a-aab464e0e77b/download/dfs-participant-utilisation-report-test280320231300.csv
- dfs_2022-23_test_summary.csv: https://api.neso.energy/dataset/22bc9bdd-4919-439a-95b8-5213bb3bdf4c/resource/e4804faf-92be-43d0-a1ec-3e52a50f9666/download/utilisation-report-summary-test280320231300-fs.csv
- dfs_2022-23_test_requirement.csv: https://api.neso.energy/dataset/22bc9bdd-4919-439a-95b8-5213bb3bdf4c/resource/000066dc-aa75-4bec-a5a2-9c935b1873d2/download/dfs-service-requirement-test270320231430.csv
- dfs_2022-23_test_notifications.csv: https://api.neso.energy/dataset/22bc9bdd-4919-439a-95b8-5213bb3bdf4c/resource/a2dd7992-32d5-4723-b0f5-273caaecbde1/download/service-update-industry-notifications-test270320231430.csv
- dfs_2023-24_utilisation.csv: https://api.neso.energy/dataset/e5277fca-2a2b-4836-933b-f24a676b9ed8/resource/ed7019b0-32b7-425c-a2fb-5ba9e32733fb/download/dfs-utilisation-report.csv
- dfs_2023-24_summary.csv: https://api.neso.energy/dataset/e5277fca-2a2b-4836-933b-f24a676b9ed8/resource/71a9cb04-8935-4e3a-bdd6-17f6fff0a7c6/download/dfs-utilisation-report-summary.csv
- dfs_2023-24_requirement.csv: https://api.neso.energy/dataset/e5277fca-2a2b-4836-933b-f24a676b9ed8/resource/7914dd99-fe1c-41ba-9989-5784531c58bb/download/dfs-service-requirements.csv
- dfs_2023-24_notifications.csv: https://api.neso.energy/dataset/e5277fca-2a2b-4836-933b-f24a676b9ed8/resource/94b4d470-a54e-41d7-ae6e-be158db9b9d4/download/dfs-industry-notification.csv
- dfs_2025-26_archive_utilisation.csv: https://api.neso.energy/dataset/829e325f-8926-40ab-9dd6-8b7aea6cb244/resource/cc36fff5-5f6f-4fde-8932-c935d982ecd8/download/dfs-utilisation-report.csv
- dfs_2025-26_archive_summary.csv: https://api.neso.energy/dataset/829e325f-8926-40ab-9dd6-8b7aea6cb244/resource/25698259-0b66-42f0-ac59-ef0df5245812/download/dfs-utilisation-report-summary.csv
- dfs_2025-26_archive_requirement.csv: https://api.neso.energy/dataset/829e325f-8926-40ab-9dd6-8b7aea6cb244/resource/f5605e2b-b677-424c-8df7-d0ce4ee03cef/download/dfs-service-requirement.csv
- dfs_2025-26_archive_notifications.csv: https://api.neso.energy/dataset/829e325f-8926-40ab-9dd6-8b7aea6cb244/resource/3d042450-b556-450f-a4b5-cdb075cdf9c1/download/dfs-industry-notification.csv
- dfs_current_utilisation.csv: https://api.neso.energy/dataset/829e325f-8926-40ab-9dd6-8b7aea6cb244/resource/3ebf77d7-05df-466e-a023-dc45a90efeea/download/dfs-utilisation-report.csv
- dfs_current_summary.csv: https://api.neso.energy/dataset/829e325f-8926-40ab-9dd6-8b7aea6cb244/resource/705e573c-ddac-4675-b410-82916b35c4fe/download/dfs-utilisation-report-summary.csv
- dfs_current_requirement.csv: https://api.neso.energy/dataset/829e325f-8926-40ab-9dd6-8b7aea6cb244/resource/3635fd80-49d7-4d02-964d-cc8c08d50302/download/dfs-service-requirement.csv
- demanddata_2022.csv: https://api.neso.energy/dataset/8f2fe0af-871c-488d-8bad-960426f24601/resource/bb44a1b5-75b1-4db2-8491-257f23385006/download/demanddata_2022.csv
- demanddata_2023.csv: https://api.neso.energy/dataset/8f2fe0af-871c-488d-8bad-960426f24601/resource/bf5ab335-9b40-4ea4-b93a-ab4af7bce003/download/demanddata_2023.csv
- demanddata_2024.csv: https://api.neso.energy/dataset/8f2fe0af-871c-488d-8bad-960426f24601/resource/f6d02c0f-957b-48cb-82ee-09003f2ba759/download/demanddata_2024.csv
- demanddata_2025.csv: https://api.neso.energy/dataset/8f2fe0af-871c-488d-8bad-960426f24601/resource/b2bde559-3455-4021-b179-dfe60c0337b0/download/demanddata_2025.csv
- demanddata_2026.csv: https://api.neso.energy/dataset/8f2fe0af-871c-488d-8bad-960426f24601/resource/8a4a771c-3929-4e56-93ad-cdf13219dea5/download/demanddataupdate_2026.csv
- da_demand_forecast_historic.csv: https://api.neso.energy/dataset/8fbc8a09-06af-4c90-886f-d3025d38a349/resource/9847e7bb-986e-49be-8138-717b25933fbb/download/archive_1dayahead.csv
- da_demand_forecast_current.csv: https://api.neso.energy/dataset/8fbc8a09-06af-4c90-886f-d3025d38a349/resource/aec5601a-7f3e-4c4c-bf56-d8e4184d3c5b/download/ng_demand_1da_20260721.csv

## Notes and user-side items
- The NESO 'Demand Flexibility Service' package (slug demand-flexibility) archives
  seasons in place: its Archive 2025/2026 resources in fact span 29 Nov 2024 to
  27 Mar 2026, i.e. they contain winter 2024/25 as well as the year-round 2025/26
  service. There is no separate 2024/25 dataset on the portal.
- The full sha256 of every file is in results/download_manifest.json.
- Weather adjustment (build stage, not Stage 0): Met Office HadUK-Grid sits behind
  CEDA registration; if gridded weather is wanted the user-side step is a free CEDA
  account at archive.ceda.ac.uk covering HadUK-Grid. Open substitutes (Met Office
  historic station data, ERA5-derived open series) require no registration and are
  the default plan; no Stage-0 check depends on weather data.
