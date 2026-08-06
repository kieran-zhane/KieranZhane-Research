#!/usr/bin/env python3
"""A4 (C3, the label): are the flagged addresses insolvency practitioners at all?

Registered computation. Tokenise CompanyName for every company at the 2,767
flagged addresses and for a control pool drawn from unflagged addresses matched
on the companies-per-address decile, SEED=0. Compute each token's log lift with
a Laplace prior and report the top 30 by lift with raw counts, plus the share of
flagged addresses hosting at least one company carrying any of the top 30.

Falsification: OVERTURNED if no token in the top 30 denotes insolvency,
liquidation, receivership, recovery or restructuring practice. WEAKENED if 1 to
4 do. SURVIVES if at least 5 do and at least half the flagged addresses host a
company carrying one.

Controls. FALSE: the identical procedure on a random size-matched address set;
must return no such token in its top 30. TRUE: the identical procedure on the
six largest hosting addresses, documented formation-agent premises; must
recover formation-agent vocabulary in its top 30 and no insolvency vocabulary.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import INSOLVENT_STATUS, PROC, RESULTS, dump, rng  # noqa: E402

IP_MIN_CO = 3
IP_MIN_SHARE = 0.5
TOPN = 30
_TOK = re.compile(r"[A-Z0-9]+")
# Adjudication stems, applied AFTER the ranked list is printed. Insolvency
# practice vocabulary and, separately, formation-agent vocabulary.
INSOLV_STEMS = ("INSOLVEN", "LIQUIDAT", "RECEIVER", "RECOVER", "RESTRUCTUR",
                "ADMINISTRAT", "TURNAROUND", "WINDING", "REALISAT")
AGENT_STEMS = ("FORMATION", "SECRETAR", "NOMINEE", "REGISTRAR", "COMPANIES",
               "AGENT", "CORPORATE", "SERVICES", "MADE", "SIMPLE")


def tokens(name: str) -> set[str]:
    if not isinstance(name, str):
        return set()
    return {t for t in _TOK.findall(name.upper()) if len(t) > 2
            and t not in {"LTD", "LIMITED", "THE", "AND", "PLC", "LLP"}}


def token_lift(names_a: pd.Series, names_b: pd.Series) -> pd.DataFrame:
    ca: dict[str, int] = {}
    cb: dict[str, int] = {}
    for s, c in ((names_a, ca), (names_b, cb)):
        for nm in s:
            for t in tokens(nm):
                c[t] = c.get(t, 0) + 1
    vocab = sorted(set(ca) | set(cb))
    V = len(vocab)
    na, nb = len(names_a), len(names_b)
    rows = []
    for t in vocab:
        a, b = ca.get(t, 0), cb.get(t, 0)
        lift = np.log(((a + 1) / (na + V)) / ((b + 1) / (nb + V)))
        rows.append((t, a, b, float(lift)))
    return pd.DataFrame(rows, columns=["token", "n_target", "n_control", "log_lift"]) \
             .sort_values("log_lift", ascending=False).reset_index(drop=True)


def adjudicate(top: pd.DataFrame, stems=INSOLV_STEMS) -> list[str]:
    return [t for t in top["token"] if any(s in t for s in stems)]


def main() -> None:
    ch = pd.read_parquet(PROC / "ch_addresses.parquet",
                         columns=["company_number", "company_name", "company_status",
                                  "reg_addr_key"])
    ch = ch[ch["reg_addr_key"].notna()].copy()
    ch["ins"] = ch["company_status"].isin(INSOLVENT_STATUS)
    g = ch.groupby("reg_addr_key", observed=True)["ins"].agg(n="size", k="sum")
    g["share"] = g["k"] / g["n"]
    flagged = g[(g["n"] >= IP_MIN_CO) & (g["share"] >= IP_MIN_SHARE)]
    print(f"flagged addresses: {len(flagged):,}", flush=True)

    elig = g[g["n"] >= IP_MIN_CO].copy()
    elig["decile"] = pd.qcut(elig["n"].rank(method="first"), 10, labels=False)
    dec_of = elig["decile"]
    unflagged = elig.drop(index=flagged.index.intersection(elig.index))

    r = rng(70)
    ctrl_addr = []
    pools = {d: v.index.to_numpy() for d, v in unflagged.groupby("decile")}
    for a in flagged.index:
        d = int(dec_of.get(a, 0))
        p = pools.get(d)
        if p is None or not len(p):
            continue
        ctrl_addr.append(p[r.integers(len(p))])
    ctrl_addr = pd.Index(ctrl_addr).unique()

    names_f = ch.loc[ch["reg_addr_key"].isin(flagged.index), "company_name"]
    names_c = ch.loc[ch["reg_addr_key"].isin(ctrl_addr), "company_name"]
    print(f"target companies {len(names_f):,}; control companies {len(names_c):,}",
          flush=True)
    lift = token_lift(names_f, names_c)
    top = lift.head(TOPN)
    hits = adjudicate(top)

    flag_names = ch.loc[ch["reg_addr_key"].isin(flagged.index),
                        ["reg_addr_key", "company_name"]].copy()
    tokset = set(top["token"])
    flag_names["has_top"] = [bool(tokens(n) & tokset) for n in flag_names["company_name"]]
    share_addr = float(flag_names.groupby("reg_addr_key")["has_top"].any().mean())
    hitset = set(hits)
    flag_names["has_ip"] = [bool(tokens(n) & hitset) for n in flag_names["company_name"]]
    share_ip = float(flag_names.groupby("reg_addr_key")["has_ip"].any().mean())

    out = {"attack": "A4", "claim": "C3 label",
           "flagged_addresses": int(len(flagged)),
           "control_addresses": int(len(ctrl_addr)),
           "target_companies": int(len(names_f)),
           "control_companies": int(len(names_c)),
           "top30": top.to_dict("records"),
           "insolvency_tokens_in_top30": hits,
           "n_insolvency_tokens": len(hits),
           "share_flagged_addresses_hosting_top30_token": round(share_addr, 4),
           "share_flagged_addresses_hosting_insolvency_token": round(share_ip, 4)}

    # ---------------------------------------------------------- CONTROL FALSE
    print("CONTROL FALSE: random size-matched address set", flush=True)
    r2 = rng(71)
    rand_addr, pools2 = [], {d: v.index.to_numpy() for d, v in elig.groupby("decile")}
    for a in flagged.index:
        d = int(dec_of.get(a, 0))
        p = pools2[d]
        rand_addr.append(p[r2.integers(len(p))])
    rand_addr = pd.Index(rand_addr).unique().difference(flagged.index)
    ctrl2 = []
    for a in rand_addr:
        d = int(dec_of.get(a, 0))
        p = pools.get(d)
        if p is not None and len(p):
            ctrl2.append(p[r2.integers(len(p))])
    ctrl2 = pd.Index(ctrl2).unique().difference(rand_addr)
    lf = token_lift(ch.loc[ch["reg_addr_key"].isin(rand_addr), "company_name"],
                    ch.loc[ch["reg_addr_key"].isin(ctrl2), "company_name"])
    hits_f = adjudicate(lf.head(TOPN))
    out["control_false"] = {"top30": lf.head(TOPN).to_dict("records"),
                            "insolvency_tokens": hits_f,
                            "required": "no insolvency-practice token in top 30",
                            "passes": bool(len(hits_f) == 0)}
    print(f"CONTROL FALSE tokens={hits_f} pass={out['control_false']['passes']}",
          flush=True)

    # ---------------------------------------------------------- CONTROL TRUE
    print("CONTROL TRUE: the six largest hosting addresses", flush=True)
    six = g.nlargest(6, "n")
    lt = token_lift(ch.loc[ch["reg_addr_key"].isin(six.index), "company_name"],
                    names_c)
    top_t = lt.head(TOPN)
    agent_hits = adjudicate(top_t, AGENT_STEMS)
    ins_hits = adjudicate(top_t, INSOLV_STEMS)
    out["control_true"] = {
        "addresses": [{"key": str(k), "n_companies": int(v)}
                      for k, v in six["n"].items()],
        "top30": top_t.to_dict("records"),
        "formation_agent_tokens": agent_hits,
        "insolvency_tokens": ins_hits,
        "required": "formation-agent vocabulary present, insolvency vocabulary absent",
        "passes": bool(len(agent_hits) >= 1 and len(ins_hits) == 0)}
    print(f"CONTROL TRUE agent={agent_hits} ins={ins_hits} "
          f"pass={out['control_true']['passes']}", flush=True)

    out["admissible"] = bool(out["control_false"]["passes"]
                             and out["control_true"]["passes"])
    if out["admissible"]:
        if len(hits) == 0:
            v = "OVERTURNED"
        elif len(hits) < 5:
            v = "WEAKENED"
        else:
            v = "SURVIVES" if share_ip >= 0.5 else "WEAKENED"
        out["verdict"] = v
    else:
        out["verdict"] = "UNTESTED (attack inadmissible)"
    print("top 30:", flush=True)
    print(top.to_string(index=False), flush=True)
    print("VERDICT:", out["verdict"], flush=True)
    dump(out, RESULTS / "v2_a4.json")


if __name__ == "__main__":
    main()
