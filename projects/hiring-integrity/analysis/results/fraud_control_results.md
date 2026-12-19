# Fraud-Control Fairness Results -- synthetic data

Seed 20261104; 10,000 synthetic applicants; assumed fraud prevalence 3%. **Fictional client, synthetic people.** Fairness is measured on legitimate applicants only: 'cleared' = not flagged for extra scrutiny. Impact ratio = group cleared rate / highest group cleared rate; flag if < 0.80.


## 1. Does it catch fraud?

| design                              |   flagged | flag_rate   |   fraud_caught |   fraud_total | recall   | precision   |   legit_applicants_flagged | false_positive_rate   |
|:------------------------------------|----------:|:------------|---------------:|--------------:|:---------|:------------|---------------------------:|:----------------------|
| A. Trait checklist                  |      1845 | 18.4%       |            218 |           302 | 72.2%    | 11.8%       |                       1627 | 16.8%                 |
| B. Identity evidence                |       654 | 6.5%        |            297 |           302 | 98.3%    | 45.4%       |                        357 | 3.7%                  |
| C. Identity only (no trait signals) |       783 | 7.8%        |            292 |           302 | 96.7%    | 37.3%       |                        491 | 5.1%                  |


## 2. Who bears the burden? -- A. Trait checklist

| origin_group        |   applicants |   flagged |   cleared | cleared_rate   | false_positive_rate   |   impact_ratio | fpr_multiple_vs_lowest   | p_value   | flag_below_0.80   |
|:--------------------|-------------:|----------:|----------:|:---------------|:----------------------|---------------:|:-------------------------|:----------|:------------------|
| Naturalized citizen |         2191 |      1031 |      1160 | 52.9%          | 47.1%                 |           0.54 | 26.2x                    | <0.001    | **YES**           |
| Permanent resident  |         1003 |       479 |       524 | 52.2%          | 47.8%                 |           0.53 | 26.5x                    | <0.001    | **YES**           |
| U.S.-born citizen   |         6504 |       117 |      6387 | 98.2%          | 1.8%                  |           1    | 1.0x                     | 1.000     |                   |


## 2. Who bears the burden? -- B. Identity evidence

| origin_group        |   applicants |   flagged |   cleared | cleared_rate   | false_positive_rate   |   impact_ratio | fpr_multiple_vs_lowest   | p_value   | flag_below_0.80   |
|:--------------------|-------------:|----------:|----------:|:---------------|:----------------------|---------------:|:-------------------------|:----------|:------------------|
| Naturalized citizen |         2191 |       118 |      2073 | 94.6%          | 5.4%                  |           0.97 | 2.1x                     | <0.001    |                   |
| Permanent resident  |         1003 |        70 |       933 | 93.0%          | 7.0%                  |           0.96 | 2.7x                     | <0.001    |                   |
| U.S.-born citizen   |         6504 |       169 |      6335 | 97.4%          | 2.6%                  |           1    | 1.0x                     | 1.000     |                   |


## 2. Who bears the burden? -- C. Identity only (no trait signals)

| origin_group        |   applicants |   flagged |   cleared | cleared_rate   | false_positive_rate   |   impact_ratio | fpr_multiple_vs_lowest   | p_value   | flag_below_0.80   |
|:--------------------|-------------:|----------:|----------:|:---------------|:----------------------|---------------:|:-------------------------|:----------|:------------------|
| Naturalized citizen |         2191 |       148 |      2043 | 93.2%          | 6.8%                  |           0.97 | 1.7x                     | <0.001    |                   |
| Permanent resident  |         1003 |        78 |       925 | 92.2%          | 7.8%                  |           0.96 | 1.9x                     | <0.001    |                   |
| U.S.-born citizen   |         6504 |       265 |      6239 | 95.9%          | 4.1%                  |           1    | 1.0x                     | 1.000     |                   |


## 3. Bottom line

- Trait checklist: flags 1,845 applicants to catch 218 of 302 frauds (precision 11.8%); 1,627 legitimate applicants burdened.

- Identity evidence: flags 654 to catch 297 of 302 (precision 45.4%); 357 legitimate applicants burdened.

- Identity only: flags 783 to catch 292 of 302 (precision 37.3%); 491 legitimate applicants burdened.

- Designs B and C check the *claim*, not the *person*: far more fraud caught, far fewer false alarms than A, and impact ratios well above 0.80.

- Neither B nor C is disparity-free: foreign-born applicants are still flagged ~2x as often (statistically significant), partly because identity-verification tools and network checks err more often for them. Removing trait-like soft signals (C) narrows the gap slightly but adds false alarms overall. That is a governance decision, not a technical one -- see the Control Framework, control HI-07.

- The guardrail that makes B or C acceptable: a flag triggers a short live re-verification, never a rejection, and false-positive rates by group are monitored quarterly.


## Limitations

- All rates are assumptions chosen to be plausible, not measured from real applicants.
- Real fraud rates vary widely by role and channel; precision falls as prevalence falls.
- A flag here means step-up identity verification, never automatic rejection.
- National origin is not collected in most U.S. hiring; 'origin group' stands in for the kind of voluntary self-ID or post-hoc audit sample an employer could lawfully analyse.
