from pyspark.sql import SparkSession

# start the spark session
spark = SparkSession.builder.appName("Students").getOrCreate()

# read the csv file
df = spark.read.csv("Students Performance Dataset.csv", header=True, inferSchema=True)

# show all the records
df.show()

# print the schema
df.printSchema()

# the students who got 80 or more
high = df.filter(df.Total_Score >= 80)

# number of students
print("Number of students:", df.count())

# average grade
avg = df.agg({"Total_Score": "avg"}).collect()[0][0]
print("Average grade:", round(avg, 2))

# names and grades only
high.select("First_Name", "Last_Name", "Total_Score").show()

# save the filtered students in a csv file
high.write.csv("high_students", header=True)

spark.stop()
