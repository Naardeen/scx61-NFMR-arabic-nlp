"""Checkpoint proof: tasks really run on the cluster workers (NOT the final pipeline)."""
import socket

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("cluster-check").getOrCreate()


def host(_):
    import time
    time.sleep(1)
    return socket.gethostname()


hosts = spark.sparkContext.parallelize(range(8), 8).map(host).collect()
print("Tasks per worker:", {h: hosts.count(h) for h in set(hosts)})
spark.stop()
