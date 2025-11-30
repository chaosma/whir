#!/bin/bash

# format and clippy the code

#cargo clippy -- src/ceno_binding
#cargo clippy -- src/ceno_binding --tests
cargo fmt -- src/ceno_binding
