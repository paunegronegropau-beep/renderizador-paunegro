plugins {
 id("com.android.application")
}

android {
 namespace = "com.movtery.zalithplugin.renderer.paunegro.gl4es"
 compileSdk = 34

 defaultConfig {
 applicationId = "com.movtery.zalithplugin.renderer.paunegro.gl4es.diag"
 minSdk = 26
 targetSdk = 34
 versionCode = 1
 versionName = "0.1.3-diagnostico"

 ndk {
 abiFilters += listOf("arm64-v8a")
 }
 }

 packaging {
 jniLibs {
 useLegacyPackaging = true
 }
 }

 compileOptions {
 sourceCompatibility = JavaVersion.VERSION_17
 targetCompatibility = JavaVersion.VERSION_17
 }
}
