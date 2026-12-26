# Paunegro ANGLE + GL4ES para ZalithLauncher 2 (experimental)

Variante experimental separada do renderer: compila GL4ES 1.1.4-extra para `arm64-v8a` e empacota EGL/GLES da ANGLE. Destinada ao perfil Forge 1.8.9 e ao plugin Renderer V2 do ZalithLauncher. Alvo informado: Android 14 com Mali-G57; ainda não foi validada no aparelho nem comparada em benchmark.

## Baixar e testar

1. Abra [GitHub Actions](../../actions/workflows/build.yml) e baixe o artefato `Paunegro-ANGLE-GL4ES-ARM64-experimental-debug` de uma execução concluída.
2. Instale o APK de debug no celular e, no ZalithLauncher 2.9.3, escolha `Paunegro ANGLE + GL4ES 1.8.9 (experimental)` para Forge 1.8.9.
3. Teste primeiro em uma instalação/perfil de jogo separado e observe o log de inicialização. O renderer é experimental; não o selecione para substituir ou apagar o renderer já utilizado.

O APK é de **debug**, assinado com a chave de teste automática do Android Gradle Plugin, e não é um lançamento de produção. Build bem-sucedido não comprova que o launcher inicia o jogo, que o renderer funciona na GPU ou que há ganho de FPS.

## Seleção de bibliotecas

A configuração entrega `LIBGL_EGL` como caminho do `libEGL_angle.so` e fornece GLES ao GL4ES por `PAUNEGRO_ANGLE_GLES`. Ela **não** exporta `LIBGL_GLES`: no ZalithLauncher 2.9.3, o código da bridge trata `LIBGL_GLES` como candidato ao EGL, exceto para um caso especial de basename; um caminho absoluto do GLES pode, portanto, causar falha de carregamento/símbolos EGL. O loader GL4ES neste build experimental foi patchado para priorizar apenas a variável privada `PAUNEGRO_ANGLE_GLES`, mantendo o override `LIBGL_EGL` upstream.

O workflow verifica o patch fail-closed (marcador único e preservação de `LIBGL_EGL`), a configuração do APK e a presença das bibliotecas/licenças ARM64. O ZalithLauncher/GL4ES Plus upstream não é alterado; o patch é aplicado só ao snapshot de GL4ES no diretório temporário durante o build.

## Base e compatibilidade

- Renderer upstream: [`PojavLauncherTeam/gl4es-114-extra`](https://github.com/PojavLauncherTeam/gl4es-114-extra), commit `144d0dc79855b392e5256dd15fb2dbdedb17141a`, licença MIT.
- ANGLE Android ARM64: [build-angle release `angle-bb10246`](https://github.com/abnormalmaps/build-angle/releases/tag/angle-bb10246), verificada por SHA-256 no script de build; licença empacotada.
- ABI `arm64-v8a`; Android API mínima 26; NDK 27.2.12479018; Gradle 8.9; Java 17.
- O script também aplica somente no checkout temporário do upstream a inclusão de `<ctype.h>` necessária à compilação com o NDK atual.
- GL4ES traduz chamadas OpenGL legadas para OpenGL ES. Isso não garante suporte a todo mod/shader, estabilidade na Mali-G57, inicialização no dispositivo ou melhora de desempenho.
