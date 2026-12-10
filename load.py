from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("LoadData").getOrCreate()

df = spark.read \
    .format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load("employees.csv")

df.show()