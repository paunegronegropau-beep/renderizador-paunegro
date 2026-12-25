# Paunegro GL4ES para ZalithLauncher 2

Plugin Android V2 que empacota GL4ES para **Minecraft Java Forge 1.8.9** em dispositivos **Android ARM64**. O APK é montado para a ABI `arm64-v8a`, que corresponde ao ARM64 do seu celular.

## O que ele é (e o que não é)

Este projeto não inventa um backend gráfico novo nem altera os shaders do jogo. Ele empacota uma versão licenciada do GL4ES, uma camada OpenGL sobre OpenGL ES, e registra o renderer pelo formato V2 do ZalithLauncher 2. O dispositivo continua usando as bibliotecas EGL/GLES do Android. Não há patch específico para a Mali-G57 e não prometemos aumento de FPS: compatibilidade e desempenho só podem ser julgados depois de testar no aparelho.

## Build e teste

O GitHub Actions compila o GL4ES a partir do commit fixado, monta um APK de depuração instalável e verifica a assinatura, a ABI ARM64, o registro V2 e a licença incluída. O APK de teste fica no artefato `Paunegro-GL4ES-ARM64-debug` da execução mais recente de **Actions** (retenção de 30 dias).

1. Baixe `app-debug.apk` do artefato da execução concluída.
2. Instale o APK no Android e abra o ZalithLauncher 2.
3. Escolha **Paunegro GL4ES 1.8.9** como renderer para uma instância Forge 1.8.9.
4. Teste primeiro sem mods e depois com sua configuração usual; se fechar, guarde o log do launcher.

O build automatizado valida o pacote, mas não executa Minecraft. Ainda é necessário confirmar a inicialização e a estabilidade no celular com Mali-G57 MP1.

## Base e licenças

- Protocolo do plugin V2: [ZalithLauncher/RendererPlugin-v2](https://github.com/ZalithLauncher/RendererPlugin-v2).
- Biblioteca nativa: [PojavLauncherTeam/gl4es-114-extra](https://github.com/PojavLauncherTeam/gl4es-114-extra), no commit indicado em [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- Licença MIT original do GL4ES é copiada para dentro do APK durante o build.
