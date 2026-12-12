#!/bin/sh
set -eu
cd "$(dirname "$0")"
cmake -S external/SDL_ttf -B build-carrera/ttf -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$PWD/build-carrera/deps" -DSDLTTF_SAMPLES=OFF -DSDLTTF_VENDORED=OFF -DBUILD_SHARED_LIBS=OFF
cmake --build build-carrera/ttf --target install -j 4
cmake -S . -B build-carrera -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$PWD/build-carrera/deps"
cmake --build build-carrera -j 5
