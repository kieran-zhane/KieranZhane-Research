# UK-12 Blockers

## 1. Property-level EPC bulk register requires user registration (standing blocker)

The full domestic EPC register (`https://epc.opendatacommunities.org/`) provides
certificate-level records (address, modelled energy consumption kWh/m²/yr, floor area,
band, lodgement date) but bulk download requires a GOV.UK One Login registration that
only the user can complete. Per PAPER-PROTOCOL.md this is documented, not worked
around.

**Consequence for the design:** the paper's first stage is *area-level*: the
modelled-vs-metered gap is computed from open aggregate EPC statistics (MHCLG live
tables D1/D3, local-authority level) against DESNZ metered LSOA/LA consumption. This
is an ecological design — it identifies area-level divergence between labelled and
realized consumption, not household-level prediction error. All inferences are stated
at that level. If the user completes EPC bulk registration later, a property-level
tier (LSOA-aggregated certificate data) can be added without changing the pipeline
architecture.

**Specific limitations that the area-level design must carry honestly:**
- MHCLG live-table EPC medians describe *certificates lodged* (a flow of transacted /
  newly-let / new-build dwellings), not the dwelling stock; certified dwellings are a
  selected sample of each area's stock.
- Metered consumption covers *all* dwellings with meters, certified or not, and
  reflects occupancy, behaviour, prices, weather and prepayment self-rationing.
- The modelled EPC energy-use variable (kWh/m²/yr) is SAP/RdSAP *space + water heating
  and lighting* under standardised occupancy; metered gas+electricity includes
  appliances and real occupancy. Level differences therefore mix definition and
  behaviour; the analysis emphasises *cross-area and cross-decile patterns* of the
  gap rather than its absolute level, and reports the definitional wedge explicitly.

## 2. Resolved during build (for the record)

- DESNZ postcode-level gas/electricity files exist but LSOA-level stacked CSVs
  (2010–2024) were used instead: postcode files carry no deprivation join key, while
  LSOA joins IMD 2019 (via ONS 2011→2021 LSOA lookup) and sub-regional fuel poverty
  directly. This satisfies task 2a with the geography the analysis actually needs.
- No open aggregate publishes modelled energy consumption at LSOA level; modelled
  energy use (median kWh/m²/yr) is open at local-authority level in MHCLG live table
  D3 — documented in RESULTS.md. LSOA-level label measures used instead: fuel-poverty
  LILEE energy-efficiency component and (where obtainable) ONS/nomis median energy
  efficiency score.
