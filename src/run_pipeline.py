from pathlib import Path
import sqlite3
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; RAW=ROOT/'data'/'raw'; OUT=ROOT/'output'; OUT.mkdir(exist_ok=True)
def main():
    customers=pd.read_csv(RAW/'customers.csv'); products=pd.read_csv(RAW/'products.csv')
    orders=pd.read_csv(RAW/'orders.csv'); payments=pd.read_csv(RAW/'payments.csv')
    assert customers.customer_id.is_unique and products.product_id.is_unique
    orders=orders.drop_duplicates('order_id').copy()
    orders['order_date']=pd.to_datetime(orders.order_date,errors='coerce')
    orders=orders.dropna(subset=['order_date','customer_id','product_id'])
    orders['quantity']=pd.to_numeric(orders.quantity,errors='coerce').fillna(0).astype(int)
    orders=orders[orders.quantity>0].drop(columns=['unit_price','unit_cost','sales_amount','cost_amount','profit'],errors='ignore')
    orders=orders.merge(products[['product_id','unit_price','unit_cost','category','product_name']],on='product_id',how='left')
    orders=orders.merge(customers[['customer_id','city']],on='customer_id',how='left')
    orders['sales_amount']=(orders.quantity*orders.unit_price).round(2)
    orders['cost_amount']=(orders.quantity*orders.unit_cost).round(2)
    orders['profit']=(orders.sales_amount-orders.cost_amount).round(2)
    orders['order_month']=orders.order_date.dt.to_period('M').astype(str)
    for name,df in [('fact_orders',orders),('dim_customers',customers),('dim_products',products),('payments_clean',payments)]: df.to_csv(OUT/f'{name}.csv',index=False)
    db=OUT/'ecommerce_warehouse.db'
    with sqlite3.connect(db) as conn:
        orders.to_sql('fact_orders',conn,if_exists='replace',index=False); customers.to_sql('dim_customers',conn,if_exists='replace',index=False); products.to_sql('dim_products',conn,if_exists='replace',index=False); payments.to_sql('fact_payments',conn,if_exists='replace',index=False)
        monthly=pd.read_sql_query("SELECT order_month,COUNT(DISTINCT order_id) orders,ROUND(SUM(CASE WHEN order_status='Delivered' THEN sales_amount ELSE 0 END),2) delivered_revenue,ROUND(SUM(CASE WHEN order_status='Delivered' THEN profit ELSE 0 END),2) delivered_profit FROM fact_orders GROUP BY order_month ORDER BY order_month",conn)
        category=pd.read_sql_query("SELECT category,COUNT(*) order_lines,ROUND(SUM(CASE WHEN order_status='Delivered' THEN sales_amount ELSE 0 END),2) revenue,ROUND(SUM(CASE WHEN order_status='Delivered' THEN profit ELSE 0 END),2) profit FROM fact_orders GROUP BY category ORDER BY revenue DESC",conn)
        top=pd.read_sql_query("SELECT customer_id,city,ROUND(SUM(sales_amount),2) gross_sales FROM fact_orders WHERE order_status='Delivered' GROUP BY customer_id,city ORDER BY gross_sales DESC LIMIT 10",conn)
    monthly.to_csv(OUT/'monthly_kpis.csv',index=False); category.to_csv(OUT/'category_kpis.csv',index=False); top.to_csv(OUT/'top_customers.csv',index=False)
    print(f'Pipeline completed. Rows processed: {len(orders)}. Warehouse: {db}')
    print(category.to_string(index=False))
if __name__=='__main__': main()
