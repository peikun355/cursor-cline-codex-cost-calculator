#!/usr/bin/env python3
"""Cursor, Cline, Roo Code & OpenAI Codex CLI API Cost Estimator."""
import argparse


def estimate_monthly_cost(input_m: float, output_m: float, pack_ratio: float = 69.0 / 250.0) -> dict[str, float]:
    official_usd = input_m * 2.50 + output_m * 10.00
    fastvend_usd = (input_m * 1.85 + output_m * 7.40) * pack_ratio
    savings_usd = official_usd - fastvend_usd
    pct = (savings_usd / official_usd * 100.0) if official_usd > 0 else 0.0
    return {
        "official_gpt4o_usd": round(official_usd, 2),
        "fastvend_prepaid_usd": round(fastvend_usd, 2),
        "monthly_savings_usd": round(savings_usd, 2),
        "savings_pct": round(pct, 1),
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Compare AI coding agent monthly API spend vs 1/5 prepaid routing.")
    p.add_argument("--input-m", type=float, default=40.0, help="Monthly input tokens (millions)")
    p.add_argument("--output-m", type=float, default=10.0, help="Monthly output tokens (millions)")
    p.add_argument("--tier", choices=["starter", "pro", "scale"], default="scale")
    args = p.parse_args()
    ratios = {"starter": 9.9 / 25.0, "pro": 29.0 / 90.0, "scale": 69.0 / 250.0}
    res = estimate_monthly_cost(args.input_m, args.output_m, ratios[args.tier])
    print(f"Input={args.input_m}M / Output={args.output_m}M ({args.tier} pack):")
    print(f"  Official API:    ${res['official_gpt4o_usd']}/mo")
    print(f"  FastVend (1/5):  ${res['fastvend_prepaid_usd']}/mo")
    print(f"  Saved:           ${res['monthly_savings_usd']}/mo ({res['savings_pct']}%)")
    print("\nQuick setup -> https://codex.tavonilo.com/ | Instant key -> https://fastvend.tavonilo.com/")
