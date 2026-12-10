from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TEST ETL").getOrCreate()