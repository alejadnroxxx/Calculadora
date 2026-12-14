
[app]

# Nombre de la aplicación
title = Calculadora

# Identificador de la aplicación
package.name = calculadora
package.domain = org.test

# Carpeta donde se encuentra main.py
source.dir = .

# Archivos que se incluirán en la aplicación
source.include_exts = py,png,jpg,jpeg,kv,atlas

# Versión
version = 0.1.0

# Dependencias de Python
requirements = python3,kivy==2.1.0,kivymd==0.104.2,pillow

# Orientación de pantalla
orientation = portrait

# Pantalla completa
fullscreen = 0

# Configuración Android
android.api = 33
android.minapi = 24
android.ndk = 25b
android.ndk_api = 24

# Arquitecturas compatibles
android.archs = arm64-v8a,armeabi-v7a

# Aceptar licencias automáticamente
android.accept_sdk_license = True

# Permitir copias de seguridad
android.allow_backup = True

# Formato de salida
android.debug_artifact = apk

# Configuración de Python for Android
p4a.branch = v2024.01.21


# --------------------------------------------------
# CONFIGURACIÓN DE BUILDOZER
# --------------------------------------------------

[buildozer]

log_level = 2
warn_on_root = 1
