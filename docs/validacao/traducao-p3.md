# Revisão P3 — tradução bidirecional

A internacionalização deve estar integrada aos conteúdos de terceiros, não apenas à configuração de idioma ou ao Buddy. A revisão apresenta controles EN → PT e PT → EN nos fluxos de feed, comentários, respostas, chats privados/coletivos, solicitações de contato, biografias, perguntas e respostas públicas, recomendações de lugares, projetos, descrições de grupos, turmas, eventos e monitorias nos pontos revisados. O original permanece visível; não se alteram registros nem permissões.

## Implementação
- `prototipo/scripts/services/translation.js` centraliza o controle e as traduções demonstrativas exatas.
- Exemplos bilíngues locais funcionam sem internet. Texto livre utiliza a API Translator do navegador se disponível; o usuário pode autorizar consulta externa via MyMemory. Não há envio automático de conteúdo. Não utilize conteúdo real confidencial no serviço externo.
- O serviço externo pode falhar por conexão, CORS, limite ou indisponibilidade; o original é preservado. A API não foi validada em produção. Não há tradução de áudio, imagens ou anexos.
- Referências técnicas: https://developer.chrome.com/docs/ai/translator-api e https://mymemory.translated.net/doc/spec.php.

## Testes
Chromium/Playwright: publicação EN→PT, publicação PT→EN, comentário EN→PT, chat EN→PT, texto livre com resposta de provedor simulada e confirmação explícita, navegação de regressão por 19 rotas sem erros de JavaScript. A verificação utilizou armazenamento simulado. Não foi feita auditoria exaustiva de todas as interfaces legadas nem chamada externa real.

## Demonstração
[Amostra do feed](../../apresentacao/capturas/UniShare-Traducao-Feed.png) · [Amostra de conversa](../../apresentacao/capturas/UniShare-Traducao-Chat.png).
