# UK-39: Administrative field histories as measurement instruments

Full title: Structural Breaks with Birthdays: administrative field histories as measurement instruments in four countries
Axis: Methods
Countries: United States, United Kingdom, France, Netherlands
Target journal: International Journal of Forecasting (ladder: then Data and Policy, then Journal of Official Statistics)
Status: Stage-0 running as of 2026-07-23

UK-39 generalises UK-M4's central measurement finding, that a field's population history is itself a measurement instrument and a field born mid-panel can manufacture what standard tools read as structural change, into a six-register census across four countries: Freddie Mac and Fannie Mae (the UK-M4 anchor, assistance and deferral fields born in 2014 and 2016), HMDA (the 2018 field expansion), OpenFEMA's NFIP policy file (the 2021 Risk Rating 2.0 re-fielding), the UK EPC register (RdSAP schema vintages), France's DPE register (the July 2021 reform, published as two separate datasets) and the Netherlands' EP-Online register (the January 2021 NTA 8800 methodology switch). It dates every field birth, death and definition change from each register's own documentation, then runs standard structural-break detection on the series users actually build, measuring what fraction of detected breaks coincide with schema events rather than economic ones. One instant, free API key activation for EP-Online is the only access item, not a blocker. The pre-specified attack is reverse timing: a field is sometimes born because of the phenomenon it records, so before any break test runs, every schema event is classified purely from register documentation as either policy-coincident (the field was created by the event it records) or upgrade-born (a schema change with no coincident phenomenon), and the headline statistic is computed only on upgrade-born events, where a detected economic break is unambiguously spurious. A second named attack applies multiple-testing correction, since a census running hundreds of break tests must not headline raw counts.

Workspace: [`05-paper-workspaces/UK39-field-birthdays/`](../../../05-paper-workspaces/UK39-field-birthdays/).
