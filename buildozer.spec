[app]

title = Adhkar

package.name = adhkar

package.domain = org.mathsbiof

source.dir = .

source.include_exts = py,kv,png,jpg,jpeg,json,ttf

source.exclude_dirs = __pycache__,bin,.git,.idea,.vscode

version = 1.0

requirements = python3,kivy==2.3.1,kivymd,arabic-reshaper,python-bidi,pillow

orientation = portrait

fullscreen = 0

icon.filename = assets/icon.png

presplash.filename = assets/splash.png

android.api = 33

android.minapi = 21

android.sdk = 33

android.ndk = 25b

android.archs = arm64-v8a

android.accept_sdk_license = True

android.permissions = INTERNET,VIBRATE

android.allow_backup = True

android.enable_androidx = True

android.logcat_filters = *:S python:D

android.entrypoint = org.kivy.android.PythonActivity

android.numeric_version = 100

window.softinput_mode = below_target

android.release_artifact = apk

[buildozer]

log_level = 2

warn_on_root = 1