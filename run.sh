#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
export MSYS_NO_PATHCONV=1
x() { docker compose exec -T spark-master "$@"; }
case "$1" in
  up)     docker compose up -d --build ;;
  check)  x python -c "import pyspark,os,subprocess;subprocess.run([os.path.dirname(pyspark.__file__)+'/bin/spark-submit','--master','spark://spark-master:7077','src/distributed/cluster_check.py'],check=True)" ;;
  serial) shift; x python src/serial/train.py "$@" ;;
  down)   docker compose down ;;
  *)      echo "usage: bash run.sh up|check|serial [--data PATH] [--normalize]|down"; exit 1 ;;
esac
