[app]
title = Calculadora
package.name = calculadora
package.domain = ec.neidelin
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
source.exclude_dirs = .git,.github,tests,bin,.buildozer,__pycache__
version = 1.0.0
requirements = hostpython3==3.11.9,python3==3.11.9,kivy==2.3.1
orientation = portrait
fullscreen = 1
icon.filename = %(source.dir)s/assets/icon.png
presplash.filename = %(source.dir)s/assets/presplash.png

# Android
android.archs = arm64-v8a, armeabi-v7a
android.build_tools_version = 35.0.0
android.ndk = 25b
android.minapi = 23
android.api = 33
android.accept_sdk_license = True
android.skip_update = False
android.allow_backup = True
android.gradle_dependencies =

# Buildozer
[buildozer]
log_level = 2
warn_on_root = 1
