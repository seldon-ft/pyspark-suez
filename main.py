from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("Suez")
    .master("local[*]")
    .getOrCreate()
)

df_suez = spark.createDataFrame()