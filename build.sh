#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 params.py
mkdir -p target/engine
./zigcc -c -std=gnu++17 -I. -Iupstream/dsp -O3 -fPIC -fvisibility=hidden -fwrapv -w bridge.cpp -o target/engine/ob.o
zig ar rcs target/engine/libob.a target/engine/ob.o
export CARGO_TARGET_X86_64_UNKNOWN_LINUX_GNU_LINKER="$PWD/zigcc"
cargo build --locked --release --target x86_64-unknown-linux-gnu --lib --example probe
dest="SD/Native Instruments/VST/OB-Xd.vst3/Contents/x86_64-linux"
mkdir -p "$dest"
cp target/x86_64-unknown-linux-gnu/release/libobxd.so "$dest/OB-Xd.so"
