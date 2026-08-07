# 4. Not submitting, incomplete

Fifteen papers that were never finished. Nothing here is abandoned and nothing is
close.

BLOCKED BY DESIGN, one. UK-1b cannot start before 2027 or 2028, because Companies
House drops dissolved firms rather than flagging them, so its survival panel must
accrue forward from the snapshot capture that began in July 2026.

BLOCKED ON A USER-SIDE REGISTRATION, two, and neither can be unblocked from this side.
UK-3 needs a UK Data Service registration for Understanding Society microdata. UK-24
needs Ofgem Renewable Electricity Register access, which is a named email request.

QUEUED OR IN PIPELINE, three. UK-6 and UK-9 sit behind the shared Companies House and
Gazette insolvency-event pipeline. UK-10 has its benchmark under active build.

Note that the shared Gazette pipeline these three depend on now carries a known
defect: category code 2452, winding-up orders, returns zero Scottish company numbers
across 8,124 numbered notices while returning 64 Northern Irish ones. Scotland is
278,480 of the 5,734,779 companies on the register. That should be fixed before UK-6,
UK-9 or UK-10 build anything further on it.

PARKED AT A MARGINAL STAGE-0 VERDICT, nine: UK-13, UK-14, UK-21, UK-23, UK-25, UK-28,
UK-30, UK-31 and UK-32. PARKED.md gives the named reason for each, and in every case
the reason is a property of the data rather than of the design. WAVE3-BENCH.md lists
the wave-3 candidates not selected and their promotion conditions.
