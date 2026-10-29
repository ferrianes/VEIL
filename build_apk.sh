#!/usr/bin/env bash
set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUILD_DIR="$PROJECT_DIR/build"
OUTPUT_APK="$BUILD_DIR/VEIL-v1.0.2.apk"

export ANDROID_HOME="/home/ferrianes/.hermes/tools/android-sdk"
export ANDROID_SDK_ROOT="/home/ferrianes/.hermes/tools/android-sdk"
export JAVA_HOME="/home/ferrianes/.hermes/tools/jdk-17"
export PATH="$JAVA_HOME/bin:$ANDROID_HOME/build-tools/34.0.0:$PATH"

mkdir -p "$BUILD_DIR"

echo "==> Building VEIL Android APK with Godot 4.3..."
godot --headless --path "$PROJECT_DIR" --export-debug "Android" "$OUTPUT_APK"

echo "==> Verifying signature..."
"$ANDROID_HOME/build-tools/34.0.0/apksigner" verify --verbose "$OUTPUT_APK"

echo "==> APK successfully generated at: $OUTPUT_APK"
