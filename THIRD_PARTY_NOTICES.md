# Avisos de terceiros

O APK de teste contém GL4ES de `PojavLauncherTeam/gl4es-114-extra`, commit `144d0dc79855b392e5256dd15fb2dbdedb17141a`. A base está licenciada sob MIT; o texto completo é copiado para `app/src/main/assets/licenses/GL4ES-MIT.txt` durante o build e incluído no APK.

A compilação aplica localmente ao arquivo `src/gl/vgpu/shaderconv.c` uma única inclusão de `<ctype.h>` para satisfazer o Clang do Android NDK atual. Esse patch temporário não é enviado ao upstream nem armazenado como fonte vendorizada neste repositório.
