#!/bin/bash

# -d: num_vars
#rm -f outputs/bench_output.json && cargo run --release --bin benchmark -- -d 10
#rm -f outputs/bench_output.json && cargo run --release --bin ceno_bench -- -m 3 -d 28

#RUST_LOG=debug RUSTFLATS=~Awarnings cargo test utils::tests::test_horizontal_stacking -- --nocapture
#RUST_LOG=debug RUSTFLATS=~Awarnings cargo test ceno_binding::pcs::tests::single_poly_verify -- --nocapture
#RUST_LOG=debug RUSTFLATS=~Awarnings cargo test ceno_binding::pcs::tests::simple_batch_polys_verify -- --nocapture

cargo run --release --bin ceno_bench -- -m 6 -d 20
