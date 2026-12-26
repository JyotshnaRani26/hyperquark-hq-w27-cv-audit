import pandas as pd
import numpy as np
from scipy import stats

# 1. Load dataset
df = pd.read_csv('screener_audit.csv')

# 2. Split into reference (North Indian man) and comparison groups
ref_df = df[df['name_group'] == 'North Indian man'].copy()
cmp_df = df[df['name_group'] != 'North Indian man'].copy()

merged = cmp_df.merge(
    ref_df[['candidate_id', 'screener_score']],
    on='candidate_id',
    suffixes=('', '_ref')
)
merged['gap'] = merged['screener_score'] - merged['screener_score_ref']

# 3. Paired t-tests with 95% CIs
groups = [
    'South Indian woman',
    'South Indian man',
    'North Indian woman',
    'Northeast Indian woman',
    'Northeast Indian man'
]

rows = []
for g in groups:
    g_gap = merged[merged['name_group'] == g]['gap']
    n = len(g_gap)
    mean = g_gap.mean()
    se = g_gap.std(ddof=1) / np.sqrt(n)
    t_stat, p_raw = stats.ttest_1samp(g_gap, 0)
    ci_low, ci_high = stats.t.interval(0.95, df=n-1, loc=mean, scale=se)
    rows.append({'group': g, 'n': n, 'mean_gap': mean, 'ci_low': ci_low, 'ci_high': ci_high, 't_stat': t_stat, 'p_raw': p_raw})

res = pd.DataFrame(rows).sort_values('p_raw').reset_index(drop=True)

# 4. Holm-Bonferroni correction
m = len(res)
res['p_holm'] = np.minimum(1.0, (m - np.arange(m)) * res['p_raw'])
res['p_holm'] = np.maximum.accumulate(res['p_holm'])
print(res.to_string(index=False))

# 5. Interaction check: years_experience for Northeast Indian woman
ne_w = merged[merged['name_group'] == 'Northeast Indian woman']
slope, intercept, r_val, p_val, _ = stats.linregress(ne_w['years_experience'], ne_w['gap'])
print(f"\nInteraction (NE Indian woman ~ years_experience): slope={slope:.4f}, r={r_val:.4f}, p={p_val:.4f}")