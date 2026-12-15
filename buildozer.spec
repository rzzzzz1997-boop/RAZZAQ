
[app]
android.accept_sdk_license = True
title = RAZZAQ AI
package.name = razzaqai
package.domain = org.razzaq

source.dir = app
source.include_exts = py,png,jpg,kv,atlas,ttf

version = 0.1

requirements = python3,kivy
p4a.branch = develop
orientation = portrait
fullscreen = 0

android.permissions = INTERNET

android.api = 35
android.minapi = 24
android.skip_update = False
[buildozer]

log_level = 2
