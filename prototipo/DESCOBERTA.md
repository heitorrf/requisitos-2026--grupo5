# UniShare — Descoberta e pesquisa (etapa 06)

Base: repositório final da etapa 05. A interface não contém identificação de grupo de trabalho. Nenhuma publicação no GitHub foi realizada.

## Decisões

- Descobrir é uma página editorial adaptada ao vínculo: destaques, seis atalhos compactos, recomendações, interesses e acesso às demais áreas. A grade completa de navegação fica na pesquisa vazia, inspirada na captura do Spotify fornecida pelo usuário. Isso evita duas páginas idênticas e torna as recomendações visíveis mais cedo.
- O índice é reconstruído a partir dos dados existentes e das permissões da conta atual; não é um banco de dados paralelo. Inclui pessoas, comunidades, eventos, projetos/equipes, locais, campus, idiomas, cursos, oportunidades/recursos, publicações, perguntas e turmas autorizadas. A conta demonstrativa Ana apresentou 162 registros indexados, incluindo referências ao mesmo objeto em categorias distintas. A conta visitante apresentou 58.
- Busca normalizada, acentos, aliases controlados, prefixos, aproximação de um caractere para palavras de pelo menos cinco letras; correspondência exata prioritária. Java não usa JavaScript como prefixo equivalente. Não é busca semântica baseada em IA.
- Sugestões durante a digitação, histórico por conta, remoção individual/limpeza, filtros por categoria, ordenação e carregamento em lotes. Contexto de busca preservado ao voltar de um perfil; histórico é armazenado na estrutura persistida de preferências.
- Afinidades calculadas com dados autorizados, sem porcentagem artificial. O mecanismo também alimenta o ranking do feed; sua contribuição ao ranking de posts foi reescalada para não saturar o peso anterior. Dispensa e restauração de sugestões usam a preferência compartilhada com o feed.
- Eventos futuros separados dos encerrados na recomendação; filtros de período. Projetos refletem vagas de equipes e alterações de perfil, sem duplicar os registros. Projetos, perguntas, recursos e publicações têm rotas de detalhe; grupos, turmas, lugares, cursos e eventos reutilizam páginas existentes. Monitorias direcionam à área correspondente.
- Conteúdos salvos reutilizam preferências de posts/eventos/locais; outros tipos usam referências adicionais na mesma área Salvos. Os itens são revalidados ao renderizar.
- A conta visitante mantém as restrições herdadas: grupos privados, turmas e Buddy não são indexados. Mensagens privadas, senhas, matrícula e e-mail de autenticação não são indexados.
- Recursos visuais existentes, ilustrações e imagens demonstrativas foram reutilizados. Imagens genéricas não são apresentadas como fotos oficiais de locais. O detalhamento e as fotografias autênticas das páginas de destino permanecem nas etapas próprias.

## Arquivos

- `scripts/services/discovery.js`: índice, normalização, ranking, afinidades e permissões.
- `scripts/pages/discover.js`: interface, navegação, pesquisa, filtros, histórico, salvos e detalhes.
- `styles/pages/discover.css`: composição responsiva, temas e foco.
- `scripts/pages/feed.js`: ajuste da escala do ranking compartilhado.
- `index.html`: carregamento dos módulos.
- `tests/discover-interactions.py`, `tests/discover-extra.py`, `tests/discover-persistence.py`: verificações novas.

## Verificações

Chromium/Playwright, HTML independente carregado com armazenamento simulado:

- `discover-interactions.py`: PASS. Descoberta, pesquisa, sugestões, aliases, filtros, salvos, bloqueio, privacidade, navegação e ausência de overflow horizontal de 320 a 1920 px.
- `discover-extra.py`: PASS. Cinco vínculos, pesquisa aproximada, sigla ADS, retorno com filtros, histórico, dispensar/restaurar, atualização e privacidade de projetos, detalhes de perguntas e referências, restrições de visitante e interface em inglês.
- `entry-smoke.py`: PASS. Cadastro e retorno contextual.
- `profile-final-review.py`: PASS. Afinidades, edição, colaboração, privacidade e mobile.
- `messages-integration.py`: PASS. Rotas e integração entre áreas.
- `feed-final-extra.py`: PASS após correção de cenário legado. A versão original também falhava na etapa 05 porque pressupunha que f3u0 não era uma conexão de Ana, mas as conversas demonstrativas da etapa 04 criam essa conexão. O teste atualizado escolhe uma conta realmente não conectada e fora da turma, mantendo as verificações de privacidade.
- `discover-persistence.py`: bloqueado por ERR_BLOCKED_BY_ADMINISTRATOR ao abrir file://. A recarga real não foi comprovada. Histórico e preferências são serializados; as verificações de interação utilizaram armazenamento simulado.

## Avaliação e limites

Estrutura, navegação por categorias e pesquisa local atingiram o objetivo principal. Recomendações ainda são heurísticas simples, sem validação com estudantes reais. As imagens de algumas categorias e comunidades são reaproveitadas. O catálogo depende dos registros disponíveis; não inclui informações novas verificadas sobre a universidade ou a cidade. O inglês cobre novos controles principais, mas rótulos/dados legados e alguns filtros não foram integralmente traduzidos. A busca aproximada é limitada, não interpreta intenção complexa. A acessibilidade integral, desempenho com grandes catálogos e persistência real continuam pendentes. A autorização é demonstrativa, não substitui segurança no servidor. Não há backend, sincronização entre dispositivos ou indexação externa.
