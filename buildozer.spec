
[app]

title = RAJU CALCULATOR
package.name = rajucalculator
package.domain = in.coderraju

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.archs = arm64-v8a, armeabi-v7a
android.minapi = 24
android.api = 35
android.skip_update = True
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
