# Paunegro ANGLE + GL4ES — LIBGL_BATCH=1 FPS test

Variante de teste independente para o renderer Android do ZalithLauncher 2, direcionada a Minecraft Forge 1.8.9. A única mudança de desempenho em relação à variante ANGLE de base é `LIBGL_BATCH=1` no ambiente do GL4ES. ANGLE, GL4ES 1.1.4-extra, caminhos das bibliotecas e patch privado do loader GLES permanecem os mesmos. É um teste reversível; não promete aumento de FPS e ainda precisa ser medido no aparelho.

## Por que `LIBGL_BATCH=1`

A fonte exata do GL4ES usada neste build é [`PojavLauncherTeam/gl4es-114-extra`, commit `144d0dc79855b392e5256dd15fb2dbdedb17141a`](https://github.com/PojavLauncherTeam/gl4es-114-extra/tree/144d0dc79855b392e5256dd15fb2dbdedb17141a). Em `src/gl/init.c`, o parser chama `GetEnvVarFmt("LIBGL_BATCH", "%d-%d", ...)`; quando recebe apenas um inteiro `n`, define `maxbatch = 10*10*n` e `minbatch = 0`. Portanto `1` é interpretado como ativação da tentativa de agrupar draws elegíveis na faixa de 0–100 vértices, não como um booleano arbitrário nem como uma troca de qualidade. O GL4ES tenta unir chamadas `glDrawXXXX` subsequentes e interrompe o agrupamento diante de mudanças de estado; os limites e o comportamento estão documentados no [USAGE.md](https://github.com/PojavLauncherTeam/gl4es-114-extra/blob/144d0dc79855b392e5256dd15fb2dbdedb17141a/USAGE.md).

O agrupamento pode gerar artefatos gráficos ou instabilidade em jogos/mods que façam draws pequenos com combinações incomuns de estado; por isso este APK fica separado. Se isso ocorrer, troque para o renderer original/GL4ES Plus ou para `Paunegro ANGLE + GL4ES 1.8.9 (experimental)`. Também é possível desinstalar somente o app de teste. O build não altera essas instalações.

## Baixar e instalar em paralelo

1. Abra [GitHub Actions](https://github.com/paunegronegropau-beep/renderizador-paunegro/actions/workflows/build.yml) e baixe `Paunegro-ANGLE-GL4ES-BATCH-FPS-test-debug` de uma execução concluída.
2. Instale o APK de debug. Seu `applicationId` é `com.movtery.zalithplugin.renderer.paunegro.gl4es.angle.batchfps`, diferente do renderer ANGLE existente, então pode ficar instalado ao lado dele.
3. No ZalithLauncher 2.9.3, selecione **Paunegro ANGLE + GL4ES 1.8.9 (FPS test: LIBGL_BATCH=1)** para Forge 1.8.9 e use um perfil de jogo separado.
4. Compare em condições equivalentes com o renderer original e observe FPS e possíveis falhas visuais. Build concluído não comprova funcionamento no celular nem ganho de FPS.

O APK é de debug, assinado com a chave de teste automática do Android Gradle Plugin, não um lançamento de produção.

## Loader, bibliotecas e validação

`LIBGL_EGL` continua apontando para `libEGL_angle.so`; GL4ES recebe `libGLESv2_angle.so` por `PAUNEGRO_ANGLE_GLES`. Não exportamos `LIBGL_GLES`: a bridge do ZalithLauncher 2.9.3 também trata essa variável como candidata ao EGL, e um caminho GLES ali pode causar falha ao carregar símbolos EGL. O patch do loader é aplicado somente ao snapshot temporário do GL4ES no build; a instalação ANGLE e o GL4ES Plus existente não são modificados.

CI executa os testes do patch do loader e da identidade/configuração, compila o GL4ES ARM64 com ANGLE, valida o APK assinado, a configuração de renderer compilada e as bibliotecas/licenças empacotadas. A compilação não valida GPU, launcher, estabilidade ou desempenho real.

## Base e compatibilidade

- Commit de partida desta variante: `212330c14d02e8816e23041fd5a3c287edda9f83`.
- ABI `arm64-v8a`; API mínima Android 26; NDK `27.2.12479018`; Gradle `8.9`; Java 17.
- ANGLE Android ARM64: [build-angle `angle-bb10246`](https://github.com/abnormalmaps/build-angle/releases/tag/angle-bb10246), verificada por SHA-256 e com licença empacotada.
- GL4ES traduz OpenGL legado para OpenGL ES; compatibilidade com todos os mods/shaders e desempenho na Mali-G57 não são garantidos.
