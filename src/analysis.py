# Order-level KPIs, monthly trends and category profitability.
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]

def load_data():
    df=pd.read_csv(ROOT/'data/orders.csv',parse_dates=['order_date'])
    assert df.order_id.is_unique and not df.isna().any().any()
    assert df.units.ge(1).all() and df.discount_pct.between(0,1).all()
    assert df.returned.isin([0,1]).all()
    return df

def run():
    df=load_data();out=ROOT/'visualizations';out.mkdir(exist_ok=True)
    gross=df.units*df.unit_price_eur
    realized=(1-df.returned)
    df['gross_sales_eur']=gross
    df['net_sales_eur']=gross*(1-df.discount_pct)*realized
    df['gross_profit_eur']=(gross*(1-df.discount_pct)-df.units*df.unit_cost_eur)*realized
    df['month']=df.order_date.dt.to_period('M').astype(str)
    monthly=df.groupby('month')[['net_sales_eur','gross_profit_eur']].sum()
    by_cat=df.groupby('category')[['net_sales_eur','gross_profit_eur']].sum().sort_values('gross_profit_eur',ascending=False)
    regions=df.groupby('region').net_sales_eur.sum().sort_values(ascending=False)
    revenue=float(df.net_sales_eur.sum());profit=float(df.gross_profit_eur.sum());returns=float(df.returned.mean())
    metrics={'orders':len(df),'net_revenue_eur':revenue,'gross_profit_eur':profit,'gross_margin_pct':100*profit/revenue,'return_rate_pct':100*returns,'top_profit_category':by_cat.index[0],'top_revenue_region':regions.index[0]}
    fig,ax=plt.subplots(figsize=(9,4));monthly.net_sales_eur.plot(marker='o',ax=ax);ax.set(title='Monthly net sales',ylabel='Net sales (€)',xlabel='2025 month');ax.tick_params(axis='x',rotation=35);fig.tight_layout();fig.savefig(out/'monthly_sales.png',dpi=150);plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,4));by_cat.gross_profit_eur.sort_values().plot.barh(ax=ax);ax.set(title='Gross profit by category',xlabel='Gross profit (€)');fig.tight_layout();fig.savefig(out/'category_profit.png',dpi=150);plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,4));regions.sort_values().plot.barh(ax=ax);ax.set(title='Net sales by region',xlabel='Net sales (€)');fig.tight_layout();fig.savefig(out/'region_sales.png',dpi=150);plt.close(fig)
    report=f'''# E-Commerce — Executive Results

**Records:** {len(df):,} synthetic orders in calendar year 2025.

- Net realized sales: €{revenue:,.0f}.
- Gross profit before overhead: €{profit:,.0f}.
- Gross margin: {100*profit/revenue:.1f}%.
- Order return rate: {100*returns:.1f}%.
- Highest gross-profit category: **{by_cat.index[0]}**.
- Highest net-sales region: **{regions.index[0]}**.

## Suggested actions
Validate product-level margins and revisit category discount/returns strategy. Reconcile delivery, tax, platform fees, and customer acquisition costs before treating gross profit as business net income.

## Definitions and limitations
`Net sales = units × unit price × (1 − discount) × (1 − returned)`.
`Gross profit = [discounted order sales − units × unit cost] × (1 − returned)`.
This fictional dataset supports workflow demonstration, not commercial forecasts.
'''
    (ROOT/'reports/results.md').write_text(report,encoding='utf-8')
    print(report);return metrics

if __name__=='__main__':run()
