# UK-28 (SUS-4) data manifest

Retrieval date: 2026-07-21. All sources open, no account or wall. Licence OGL 3.0
except where noted. Produced by code/01_download.py (deterministic, idempotent).

## Files

### capital_project.json
- Source: EA Asset Management API, https://environment.data.gov.uk/asset-management/id/capital-project.json?_view=full (paged with _offset, _limit=1000)
- Bytes: 792175
- sha256: 7249b275a48da5d5c6213de8f16e937e8aae6a8067d6b31902efd06b2fc7de44
- Coverage: 617 active current-programme capital schemes. Fields present at 100 per cent: easting, northing (BNG), governmentInvestment, grantInAid, projectType, county, notation, area, hasRfcc. riskSource 99.2, westminsterConstituency 86.7, leadRiskManagementAuthority 83.8. governmentInvestment sum = 755553 (GBP thousand), matching the GOV.UK 2026/27 in-year list. Reference-doc fields homesProtected, homesProtectedOnCompletion, contributions, indicativeContributions, governmentIndicativeInvestment are absent from every live record.
- Licence: OGL 3.0 (meta.licenseName "OGL 3"), publisher Environment Agency, API version 0.1 (alpha)

### completed_capital_project.json
- Source: EA Asset Management API, https://environment.data.gov.uk/asset-management/id/completed-capital-project.json?_view=full (paged with _offset)
- Bytes: 1114196
- sha256: 2f7dc657a28e4ed3b1602b7d0b920ba5bbb312556d49fa768409fcf0f9670c61
- Coverage: 1211 completed capital schemes. Fields at 100 per cent: easting, northing, homesBetterProtected, isPartOf, notation, authorityType. homesBetterProtected sum = 350491. isPartOf @id separates CapitalProgramme2015To2023 (1067) and CapitalProgramme2024To2025 (144). No funding fields on completed schemes.
- Licence: OGL 3.0, publisher Environment Agency

### govuk_schemes_2026_27.xlsx
- Source: https://assets.publishing.service.gov.uk/media/69bd49c913101e99087049ac/List_of_schemes_invested_in_between_April_2026_and_March_2027_V2.xlsx (GOV.UK "Programme of flood and coastal erosion risk management schemes", published 17 March 2026)
- Bytes: 71073
- sha256: 2a932cbd21eea758223579c05e5eef5644192da3cd08979f615cf143099030e2
- Coverage: 617 schemes, 2026/27 in-year list. Columns: Project Name, ONS Region, RFCC, Parliamentary Constituency, Ceremonial County, Lead RMA, Project Type, Risk Source, Indicative Government Investment 2026/27 (GBP k). Sum 755553. No point location, no properties-benefiting field. Used only as a cross-check on the API funding total.
- Licence: OGL 3.0

### iod2025_file7_lsoa.csv
- Source: https://assets.publishing.service.gov.uk/media/691ded56d140bbbaa59a2a7d/File_7_IoD2025_All_Ranks_Scores_Deciles_Population_Denominators.csv (MHCLG, English Indices of Deprivation 2025, File 7)
- Bytes: 9897666
- sha256: b1b716aa2e476449f987b9de3e08255b4794eabfd270626de5de18b2f5eff3ef
- Coverage: 33755 LSOAs (2021), England. Carries IMD rank, score, decile (1 = most deprived 10 per cent) and population denominators. Join key for the deprivation gradient.
- Licence: OGL 3.0

### lsoa21_pwc_ew.csv
- Source: ONS ArcGIS FeatureServer, LSOA_PopCentroids_EW_2021_V4 (https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services/LSOA_PopCentroids_EW_2021_V4/FeatureServer/0/query), outSR 27700 (BNG)
- Bytes: 1649863
- sha256: eaa516043720b54142b37cff8efde7115080424e271244111bc19d463bf9c397
- Coverage: 35672 LSOA (Dec 2021) population-weighted centroids, England and Wales, BNG easting/northing. Used for the nearest-centroid scheme-to-LSOA join (no geopandas in the shared venv, so point-in-polygon is deferred to build time).
- Licence: OGL 3.0 (ONS / OS)

### RoFRS_Postcodes_in_Areas_at_Risk.zip  (extracted under rofrs_postcodes/)
- Source: EA Defra Data Services Platform, https://environment.data.gov.uk/api/file/download?fileDataSetId=97781741-2982-4802-af2e-313fe3fd8f7e&fileName=RoFRS_Postcodes_in_Areas_at_Risk.zip (Risk of Flooding from Rivers and Sea, NaFRA2 client product)
- Bytes: 5060727 (zip); extracted DATA/NaFRA2client.RoFRS_Postcodes_AtRisk.csv = 16922931 bytes, sha256 ce6a0ad966dfd844aa88eb1e9fada236935cd441637bb3af3c0fc121fe5fb132
- Coverage: 270314 at-risk unit postcodes; properties at risk by band (VeryLow 799975, Low 981991, Medium 341114, High 332282; total 2455362) split residential / non-residential / uncertain. The exposure denominator; aggregable to LSOA via the open ONSPD/NSPL postcode-to-LSOA lookup (a build-time step, not yet downloaded).
- Licence: OGL 3.0

## User-side blockers
None. Every lead dataset is a direct open download. The only deferred item is the
ONSPD/NSPL postcode-to-LSOA lookup for aggregating the RoFRS exposure denominator
to LSOA, which is itself open (ONS Open Geography Portal) and adds at build time.

## Package gap (worked around, not installed)
geopandas / shapely / pyproj / fiona are absent from the shared venv, so the
scheme-to-LSOA assignment uses nearest population-weighted centroid (scipy cKDTree)
rather than point-in-polygon. Point-in-polygon would tighten the assignment at
build time and needs one of those libraries.
