# UniShare — Etapa 04: Mensagens e chats

## Base e escopo
A versão parte do ZIP final da etapa 03. Preserva as páginas anteriores, o modelo local de usuários, conexões, solicitações, turmas, grupos, publicações e notificações. A interface substitui as rotas de mensagens, chat de turma e chat de comunidade e acrescenta `private-chat`. Não há backend, integração institucional, comunicação entre dispositivos ou criptografia de ponta a ponta.

## Implementação
- `scripts/pages/messages.js`: workspace de comunicação, lista e filtros, histórico, respostas, reações, edição, exclusão, pesquisa, favoritos, fixação, arquivamento, silenciamento, traduções associadas a exemplos, anexos, compartilhamentos, solicitações e grupos privados.
- `styles/pages/messages.css`: layout integral, temas, balões, composição responsiva e painel de detalhes.
- `scripts/pages/feed.js`: atalho de conversa da equipe. O grupo privado da equipe acompanha seus integrantes aceitos. Não substitui a futura etapa de turmas/comunidades.
- `index.html`: integra o módulo e CSS. `build-standalone.py` continua gerando HTML independente.
- As mensagens anteriores foram preservadas; novos dados são introduzidos por migração com marcador `chat4Seed` e IDs próprios. Instalação limpa: 12 pares de conversas privadas, 82 mensagens privadas, 13 mensagens em 3 turmas, 30 mensagens em 10 comunidades, 2 chats de equipes. Total de 125 mensagens, abaixo da meta de 150. Novas conexões de demonstração foram acrescentadas entre personagens fictícios.
- Anexos são locais, até 4 por envio e 500 KB por arquivo, com proteção adicional aproximada de tamanho total do estado. Imagens PNG/JPEG/WebP/GIF, PDF e texto. O áudio usa MediaRecorder quando o navegador oferece suporte, com consentimento de microfone, cancelamento e prévia; não foi testado com microfone real. Sem IndexedDB nesta versão.
- As traduções disponíveis são pré-associadas; não há tradução automática livre. Algumas imagens de lugares são ilustrações de categoria, não fotografias reais. A interface respeita as preferências de idioma para os principais novos controles, mas não foi feita uma auditoria integral das traduções.
- Acesso por função/participação e bloqueios locais. O compartilhamento reavalia a visibilidade do conteúdo para quem o abre. Denúncias de mensagem registram a evidência selecionada no fluxo demonstrativo. Não constitui proteção real contra inspeção do armazenamento local.

## Avaliação por bloco
1. Estrutura: workspace de 1368 × 900 em janela de 1440 × 900, sem cabeçalho/rodapé global; teste visual e funcional. A lista compacta e os balões respeitam os temas, com espaço dedicado ao histórico.
2. Comunicação: texto, envio por Enter, resposta, reação, edição e visualização em outra conta verificados. Implementados rascunho por conversa, exclusões, menus e encaminhamento de texto; não houve teste exaustivo de todas as ações.
3. Mídias: envio de imagem e persistência serializada verificados, cartões de publicação e local testados. Áudio dependente do ambiente ainda não validado. Não foi implementada galeria em mosaico completa nem armazenamento IndexedDB.
4. Organização: pesquisa, favoritos, grupos privados e restrição de acesso a visitantes testados. A gestão aprofundada de grupos, permissões de equipe e convites fica para revisão e etapas futuras; não há convites com aceitação para grupos privados criados entre contatos autorizados.
5. Internacionalização e conteúdo: exemplos principalmente em português e inglês, 125 mensagens, abaixo das metas de 150 e três idiomas. Conteúdo mais variado; ainda pode ser humanizado. Não há presença ou digitação em tempo real; não há tradução automática.
6. Validação: duas baterias novas passaram sem erros de página; regressões `entry-smoke.py` e `entry-roles.py` passaram antes dos últimos ajustes de mensagens. A largura foi verificada em 320, 390, 768, 1024, 1440 e 1920 px, sem rolagem horizontal no fluxo testado. A origem HTTPS de teste foi bloqueada pelo administrador do ambiente; os testes usaram armazenamento simulado. Não houve auditoria axe/Lighthouse, testes em aparelhos físicos, teclado virtual real nem validação completa de áudio, acessibilidade ou segurança.

## Testes
A partir de `prototipo/`, gerar HTML e executar com Python + Playwright e Chromium:

```sh
python build-standalone.py /tmp/unishare.html
python tests/messages-interactions.py /tmp/unishare.html
python tests/messages-extra.py /tmp/unishare.html
python tests/entry-smoke.py /tmp/unishare.html
python tests/entry-roles.py /tmp/unishare.html
```

Os scripts usam Chromium em `/usr/bin/chromium` e armazenamento simulado. `messages-captures.py` gera capturas limpas. Os testes de interação gravam capturas temporárias em `/mnt/data`; não usar essas capturas para apresentação sem regenerar com o script de capturas limpas.

## Situação
Implementada, ainda em refinamento. O objetivo estrutural e as principais interações foram alcançados. Persistência real, áudio, testes completos de permissões, refinamento visual, conteúdo e acessibilidade precisam de revisão antes de considerar a etapa plenamente consolidada. Não publicada no GitHub.

## Revisão final da etapa 04
A revisão preserva as etapas 01–03 e privilegia a integração do mensageiro com a experiência universitária. Foram acrescentados atalhos para turmas, comunidades, pessoas e Buddy (cursos no perfil visitante), retorno contextual ao perfil/turma/comunidade/proposta de equipe, identificação de professor/monitor por vínculo e indicação de participantes. A lista distingue grupos por símbolo, cor e iniciais; filtros usam rolagem horizontal, arquivadas e solicitações ficam separados. Os balões são mais compactos, cartões compartilhados usam superfície independente e o compositor agrupa anexos e compartilhamento. Imagens PNG/JPEG/WebP maiores que 500 KB e até 20 MB passam por tentativa de compressão a 1200 px antes da validação; o limite final de 500 KB e o limite agregado de armazenamento permanecem. Encaminhamento privado preserva texto, anexo e referência; mensagens coletivas não são encaminhadas para fora do chat. Referências são reavaliadas na visualização. Grupos privados novos exigem convite aceito; convidados podem recusar, integrantes não organizadores podem sair. Equipes continuam vinculadas ao feed.

Testes da revisão final: `messages-interactions.py`, `messages-final-extra.py`, `messages-integration.py`, `entry-smoke.py` passaram; 17 rotas não-chat foram abertas e verificadas quanto a conteúdo renderizado e ausência do workspace de mensagens; teste de retorno a perfil/turma, encaminhamento de local, convites e acesso de visitante passou. Testes de largura do chat (320–1920 px) passaram. Capturas limpas em `capturas-mensagens/final/`. A verificação de recarga real via file:// foi bloqueada pelo administrador do ambiente. A validação utiliza armazenamento simulado; não foi feita auditoria integral de permissões, acessibilidade ou todos os fluxos das 17 rotas. A compressão de arquivos grandes não foi testada separadamente; áudio com microfone real, IndexedDB, galeria aprofundada e gestão completa de integrantes continuam pendentes. Permanecem 125 mensagens iniciais e traduções demonstrativas. Sem backend, sem publicação no GitHub. A etapa está consolidada no escopo dos fluxos validados, não pronta para produção.
