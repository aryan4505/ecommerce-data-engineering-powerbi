from pathlib import Path
from pyspark.sql import SparkSession,functions as F
ROOT=Path(__file__).resolve().parents[1]
spark=SparkSession.builder.appName('EcommerceAnalytics').master('local[*]').getOrCreate()
try:
    o=spark.read.option('header',True).option('inferSchema',True).csv(str(ROOT/'data/raw/orders.csv'))
    p=spark.read.option('header',True).option('inferSchema',True).csv(str(ROOT/'data/raw/products.csv'))
    result=(o.join(p.select('product_id','category'),'product_id','left').withColumn('revenue',F.col('quantity')*F.col('unit_price')).groupBy('category').agg(F.countDistinct('order_id').alias('orders'),F.round(F.sum(F.when(F.col('order_status')=='Delivered',F.col('revenue')).otherwise(0)),2).alias('delivered_revenue')).orderBy(F.desc('delivered_revenue')))
    result.show(truncate=False); result.coalesce(1).write.mode('overwrite').option('header',True).csv(str(ROOT/'output/spark_category_kpis'))
finally: spark.stop()
