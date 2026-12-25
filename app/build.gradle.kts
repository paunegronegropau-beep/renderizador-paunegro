plugins {
    id("com.android.application")
}

android {
    namespace = "com.paunegro.renderizador.gl4es"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.paunegro.renderizador.gl4es"
        minSdk = 26
        targetSdk = 34
        versionCode = 1
        versionName = "0.1.0"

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
