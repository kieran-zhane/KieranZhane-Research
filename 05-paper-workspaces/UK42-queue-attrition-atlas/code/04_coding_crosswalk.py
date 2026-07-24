"""UK-42 G1. Institutional coding table and definitional attrition crosswalk.

Two released artefacts:
  1. institutional_coding_table.csv -- each queue design coded on five
     dimensions (admission, study design, entry deposits/readiness, milestone
     regime, source) with verified citations. Citation dates confirmed this
     session against the primary regulators (FERC, Ofgem/NESO, CRU) and the
     LBNL codebook.
  2. attrition_crosswalk.csv -- the definitional crosswalk that Attack 2 needs:
     what "entering the queue" and "exit without connection" MEAN in each
     register, the entry stage each register captures, and the strict vs loose
     event definitions. This is the crosswalk that shows the three registers
     sit at different commitment stages, which is the heart of the attack.

Verification note: full reference verification is a G1/G3 obligation; the dates
below were checked against primary-source regulator pages 2026-07-24.
Writes results/coding_crosswalk.json plus the two CSVs.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

HERE = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
            "Summer 2026 Research/05-paper-workspaces/UK42-queue-attrition-atlas")
PROC = HERE / "data" / "processed"
RES = HERE / "results"

# ------------------------------------------------ institutional coding table
coding = [
    {"design": "GB pre-reform TEC", "jurisdiction": "GB",
     "admission": "First come first served; application to NGET/NESO",
     "study_design": "Serial bilateral connection offer",
     "entry_readiness": "Modest application fee; no readiness proof",
     "milestone_regime": "Weak until CUSC progression milestones (2023 on)",
     "source": "CUSC; NESO TEC register guidance"},
    {"design": "GB Gate 2 (2025)", "jurisdiction": "GB",
     "admission": "Gate 2 readiness gate: land rights plus planning progression",
     "study_design": "Aligned to strategic plans (CSNP/SSEP), 'first ready and needed'",
     "entry_readiness": "Land and planning evidence required at Gate 2",
     "milestone_regime": "Queue management with milestone-based termination",
     "source": "Ofgem TMO4+ package approved 15 Apr 2025 (Gate 2 Criteria "
               "Methodology Final Decision, Apr 2025; Decision on a Modification "
               "to Transition to Connections Reform, Jan 2025); CUSC CMP434/435"},
    {"design": "US pre-Order 2023 (typical)", "jurisdiction": "US",
     "admission": "Serial first come first served (Order No. 2003 baseline; "
                  "some ISOs clustered earlier)",
     "study_design": "Serial impact studies (feasibility, system impact, facilities)",
     "entry_readiness": "Study deposits, varied; withdrawal cheap",
     "milestone_regime": "Weak; withdrawal cheap",
     "source": "FERC Order No. 2003 (2003); LBNL Queued Up 2026 codebook"},
    {"design": "US Order 2023", "jurisdiction": "US",
     "admission": "First ready first served; cluster study windows",
     "study_design": "Cluster studies with shared network-upgrade cost allocation",
     "entry_readiness": "Larger study deposits plus commercial-readiness deposits",
     "milestone_regime": "Withdrawal penalties; binding study timelines",
     "source": "FERC Order No. 2023, RM22-14-000, issued 28 Jul 2023; "
               "Order No. 2023-A issued 21 Mar 2024"},
    {"design": "IE ECP-2 batches", "jurisdiction": "IE",
     "admission": "Annual capped batch; Category A ranked by renewable output "
                  "then planning-grant date",
     "study_design": "Batch processed jointly by TSO and DSO",
     "entry_readiness": "Application fee; planning permission generally required "
                        "to make the Category A list",
     "milestone_regime": "Batch cycle itself is the milestone clock",
     "source": "CRU/20/060 ECP-2 Decision, 10 Jun 2020 (batch windows Sep "
               "2020-2022 = ECP-2.1/2.2/2.3), and successor ECP decisions cited "
               "in the EirGrid/ESB SO publications"},
]
df_c = pd.DataFrame(coding)
df_c.to_csv(PROC / "institutional_coding_table.csv", index=False)

# ------------------------------------------------ definitional attrition crosswalk
crosswalk = [
    {"jurisdiction": "US", "register": "LBNL request-level (Queued Up 2026)",
     "entry_event": "interconnection request date (q_date)",
     "entry_stage": "REQUEST -- earliest, cheapest, most speculative entry",
     "exit_event_loose": "q_status = withdrawn (any withdrawal)",
     "exit_event_strict": "q_status = withdrawn (explicit register flag)",
     "connection_event": "q_status = operational (on_date)",
     "committed_stage_proxy": "signed interconnection agreement (ia_date)"},
    {"jurisdiction": "IE", "register": "EirGrid/ESB ECP batch + contracted lists",
     "entry_event": "membership of the published Category A batch list",
     "entry_stage": "BATCH APPLICATION -- planning-permission-filtered entry",
     "exit_event_loose": "status Removed OR Lapsed",
     "exit_event_strict": "status Removed (hard removal only)",
     "connection_event": "status Energised (contracted/live are intermediate)",
     "committed_stage_proxy": "connection offer / contracted (signed)"},
    {"jurisdiction": "GB", "register": "NESO TEC register snapshot panel (UK-22)",
     "entry_event": "first appearance in the snapshot panel",
     "entry_stage": "TRANSMISSION ENTRY AGREEMENT -- most committed stage",
     "exit_event_loose": "disappearance from a later snapshot without Built",
     "exit_event_strict": "n/a -- register has NO explicit withdrawal status",
     "connection_event": "Built (mw_connected > 0)",
     "committed_stage_proxy": "the register itself is post-agreement"},
]
df_x = pd.DataFrame(crosswalk)
df_x.to_csv(PROC / "attrition_crosswalk.csv", index=False)

out = {
    "paper": "UK-42 coding table + crosswalk",
    "coding_table": coding,
    "attrition_crosswalk": crosswalk,
    "citations_verified_2026_07_24": {
        "FERC_Order_2023": "issued 28 July 2023 (RM22-14-000); Order 2023-A 21 March 2024 (ferc.gov)",
        "Ofgem_TMO4plus": "approved 15 April 2025; Gate 2 Criteria Methodology Final Decision Apr 2025 (ofgem.gov.uk)",
        "CRU_ECP2": "CRU/20/060 ECP-2 Decision 10 June 2020; ECP-2.2 window Sep 2021 (cru.ie)",
        "FERC_Order_2003": "serial FCFS pro-forma baseline (2003)",
        "LBNL_codebook": "Queued Up 2026 edition, sheet 04 register semantics",
    },
    "crosswalk_key_point": (
        "the three registers capture DIFFERENT commitment stages: US request "
        "(cheap pre-commitment) vs IE batch application (planning-filtered) vs "
        "GB transmission-entry agreement (post-agreement). Any raw attrition "
        "contrast conflates queue DESIGN with the STAGE each register observes "
        "and with the strictness of the exit definition; the strict common "
        "definition (explicit register-confirmed hard exit) is unavailable for "
        "GB, and the entry-stage difference is the dominant confound."),
}
with open(RES / "coding_crosswalk.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print("coding table rows:", len(coding), "; crosswalk rows:", len(crosswalk))
print("written:", RES / "coding_crosswalk.json",
      PROC / "institutional_coding_table.csv", PROC / "attrition_crosswalk.csv")
