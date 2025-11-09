from pyspark.sql import SparkSession

# Create Spark session
spark = SparkSession.builder \
    .appName("WordCountApp") \
    .getOrCreate()

data = [
    "Hello VS Code",
    "Hello Spark",
    "Hello GitHub"
]

rdd = spark.sparkContext.parallelize(data)

word_counts = (
    rdd.flatMap(lambda x: x.split(" "))
       .map(lambda x: (x, 1))
       .reduceByKey(lambda a, b: a + b)
)

print("Word Count Result:")
for word, count in word_counts.collect():
    print(word, count)

spark.stop()
