[app]
title = PIXEL QUEST
package.name = pixelquest
package.domain = org.leandro
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3,pygame
orientation = landscape
fullscreen = 1

[buildozer]
log_level = 2
warn_on_root = 1

[app:android]
android.permissions =
android.api = 35
android.minapi = 21
android.archs = arm64-v8a
android.accept_sdk_license = True
