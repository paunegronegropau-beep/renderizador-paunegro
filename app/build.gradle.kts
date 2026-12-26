plugins {
 id("com.android.application")
}
android {
 namespace = "com.movtery.zalithplugin.renderer.paunegro.gl4es"
 compileSdk = 34
 defaultConfig {
 applicationId = "com.movtery.zalithplugin.renderer.paunegro.gl4es.angle.batchfps"
 minSdk = 26
 targetSdk = 34
 versionCode = 5
 versionName = "0.1.4-angle-batch-fps-test"
 ndk { abiFilters += listOf("arm64-v8a") }
 }
 packaging { jniLibs { useLegacyPackaging = true } }
 compileOptions {
 sourceCompatibility = JavaVersion.VERSION_17
 targetCompatibility = JavaVersion.VERSION_17
 }
}
