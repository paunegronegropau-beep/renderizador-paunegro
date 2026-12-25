# Paunegro GL4ES para ZalithLauncher 2

Plugin inicial de renderer GL4ES para o perfil Forge 1.8.9. Ele empacota a biblioteca GL4ES 1.1.4-extra para `arm64-v8a` e registra a configuração V2 do ZalithLauncher. O alvo de aparelho é Android 14 com Mali-G57, mas a biblioteca usa o EGL/GLES do próprio Android; não há ajuste ou benchmark específico para essa GPU.

## Como compilar e instalar para teste

1. Abra [GitHub Actions](../../actions/workflows/build.yml) e baixe o artefato `Paunegro-GL4ES-ARM64-debug` da execução concluída.
2. Instale `app-debug.apk` no celular e habilite a instalação de APKs para o app que abriu o arquivo.
3. No ZalithLauncher 2, escolha `Paunegro GL4ES · Forge 1.8.9` como renderer e teste uma instalação Forge 1.8.9.

O APK é de **debug**, assinado com a chave de teste automática do Android Gradle Plugin. Não é um lançamento de produção. O primeiro teste precisa ser no aparelho: este projeto não tem acesso ao celular, e a compilação não demonstra que o launcher carrega o renderer nem mede FPS.

## Base e compatibilidade

- Configuração: metadados do plugin Renderer V2 do ZalithLauncher.
- Renderer: `PojavLauncherTeam/gl4es-114-extra`, commit `144d0dc79855b392e5256dd15fb2dbdedb17141a`, licença MIT.
- ABI empacotada: `arm64-v8a`; API Android mínima 26; NDK 27.2.12479018; Gradle 8.9; Java 17.
- O script aplica somente uma correção de compilação temporária ao snapshot upstream: inclui `<ctype.h>` onde `isdigit()` era usado sem declaração. O código upstream baixado não é alterado no repositório.
- GL4ES traduz chamadas OpenGL legadas para OpenGL ES; isso não garante melhora de FPS, compatibilidade com todos os mods/shaders, nem estabilidade na Mali-G57.

O workflow valida a biblioteca ELF ARM64, assina o APK de debug e verifica a presença da biblioteca e da licença no pacote. Isso ainda não substitui o teste no ZalithLauncher e no aparelho.
