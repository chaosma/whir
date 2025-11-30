#!/bin/bash
set -e

#for m in {1..5}; do
#  for d in {10..28}; do
#    echo "Running: cargo run --release --bin ceno_bench -- -m $m -d $d"
#    cargo run --release --bin ceno_bench -- -m $m -d $d
#  done
#done

for m in {1..5}; do
  echo "Running: cargo run --release --bin ceno_bench -- -m $m -d 20"
  cargo run --release --bin ceno_bench -- -m $m -d 20
done

for d in {10..27}; do
  echo "Running: cargo run --release --bin ceno_bench -- -m 4 -d 20"
  cargo run --release --bin ceno_bench -- -m 4 -d 20
done
