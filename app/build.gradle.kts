plugins {
 id("com.android.application")
}

android {
 namespace = "com.movtery.zalithplugin.renderer.paunegro.gl4es"
 compileSdk = 34

 defaultConfig {
 applicationId = "com.movtery.zalithplugin.renderer.paunegro.gl4es"
 minSdk = 26
 targetSdk = 34
 versionCode = 3
 versionName = "0.1.2"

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
