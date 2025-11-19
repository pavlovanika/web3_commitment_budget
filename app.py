#!/usr/bin/env python3
import argparse
import json
from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class StyleProfile:
    key: str
    name: str
    base_complexity: float  # 0–1
    base_rigour: float      # 0–1
    note: str


STYLES: Dict[str, StyleProfile] = {
    "aztec": StyleProfile(
        key="aztec",
        name="Aztec-style privacy rollup",
        base_complexity=0.78,
        base_rigour=0.80,
        note="Encrypted state and zk circuits over Ethereum.",
    ),
    "zama": StyleProfile(
        key="zama",
        name="Zama-style FHE compute",
        base_complexity=0.88,
        base_rigour=0.85,
        note="Fully homomorphic encrypted compute around Web3 data.",
    ),
    "soundness": StyleProfile(
        key="soundness",
        name="Soundness-first protocol lab",
        base_complexity=0.65,
        base_rigour=0.98,
        note="Formal specifications and proof-driven engineering.",
    ),
}


def clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def estimate_budget(
    style: StyleProfile,
    circuits_level: int,
    fhe_layers: int,
    formal_level: int,
    chains: int,
) -> Dict[str, Any]:
    circuits_level = max(0, min(10, circuits_level))
    fhe_layers = max(0, min(5, fhe_layers))
    formal_level = max(0, min(10, formal_level))
    chains = max(1, min(10, chains))

    complexity = style.base_complexity
    rigour = style.base_rigour

    complexity += circuits_level * 0.02
    complexity += fhe_layers * 0.03
    complexity += (chains - 1) * 0.015

    rigour += formal_level * 0.015

    complexity = clamp01(complexity)
    rigour = clamp01(rigour)

    # Weeks of work: small heuristic based on complexity, rigour, and chains
    base_weeks = 3.0
    weeks = base_weeks * (0.8 + complexity * 1.2 + rigour * 0.8) * (1 + 0.1 * (chains - 1))

    # Split roughly into buckets
    impl_weeks = weeks * 0.45
    proof_weeks = weeks * 0.35
    audit_weeks = weeks * 0.20

    total_weeks = impl_weeks + proof_weeks + audit_weeks

    if total_weeks < 6:
        label = "small"
    elif total_weeks < 12:
        label = "medium"
    elif total_weeks < 24:
        label = "large"
    else:
        label = "very_large"

    return {
        "style": style.key,
        "styleName": style.name,
        "styleNote": style.note,
        "circuitsLevel": circuits_level,
        "fheLayers": fhe_layers,
        "formalLevel": formal_level,
        "chains": chains,
        "complexityScore": round(complexity, 3),
        "rigourScore": round(rigour, 3),
        "implWeeks": round(impl_weeks, 1),
        "proofWeeks": round(proof_weeks, 1),
        "auditWeeks": round(audit_weeks, 1),
        "totalWeeks": round(total_weeks, 1),
        "projectSize": label,
    }


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        prog="web3_commitment_budget",
        description="Mini estimator for Web3 commitment budget inspired by Aztec, Zama, and soundness-focused labs.",
    )
    p.add_argument("--style", choices=list(STYLES.keys()), default="aztec", help="Base design style.")
    p.add_argument("--circuits", type=int, default=7, help="Circuit complexity level 0–10 (default 7).")
    p.add_argument("--fhe", type=int, default=0, help="Number of FHE layers 0–5 (default 0).")
    p.add_argument("--formal", type=int, default=6, help="Formal verification ambition 0–10 (default 6).")
    p.add_argument("--chains", type=int, default=2, help="Number of chains or rollups involved (default 2).")
    p.add_argument("--json", action="store_true", help="Print JSON instead of human-readable text.")
    return p.parse_args()


def print_human(result: Dict[str, Any]) -> None:
    print("🧮 web3_commitment_budget")
    print(f"Style        : {result['styleName']} ({result['style']})")
    print(f"Note         : {result['styleNote']}")
    print("")
    print("Inputs:")
    print(f"  Circuits level     : {result['circuitsLevel']} / 10")
    print(f"  FHE layers         : {result['fheLayers']} / 5")
    print(f"  Formal level       : {result['formalLevel']} / 10")
    print(f"  Chains / rollups   : {result['chains']}")
    print("")
    print("Scores (0–1):")
    print(f"  Complexity         : {result['complexityScore']:.3f}")
    print(f"  Rigour             : {result['rigourScore']:.3f}")
    print("")
    print("Estimated engineering weeks:")
    print(f"  Implementation     : {result['implWeeks']:.1f} weeks")
    print(f"  Proof / research   : {result['proofWeeks']:.1f} weeks")
    print(f"  Audit / review     : {result['auditWeeks']:.1f} weeks")
    print(f"  Total              : {result['totalWeeks']:.1f} weeks ({result['projectSize']})")


def main() -> None:
    args = parse_args()
    style = STYLES[args.style]

    result = estimate_budget(
        style=style,
        circuits_level=args.circuits,
        fhe_layers=args.fhe,
        formal_level=args.formal,
        chains=args.chains,
    )

    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print_human(result)


if __name__ == "__main__":
    main()
