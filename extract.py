from pyspark.sql import SparkSession

# Create Spark Session
spark = SparkSession.builder \
    .appName("DataExtraction") \
    .getOrCreate()

# Read CSV file
df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .csv("input.csv")

# Display data
df.show()

# Print schema
df.printSchema()

# Stop Spark
spark.stop()