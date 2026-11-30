# Etapa 05 — Perfis pessoais e acadêmicos

Base: repositório final da etapa 04. A etapa 05 acrescenta uma experiência de perfil própria, sem substituir as páginas de feed, mensagens, turmas, comunidades, Guia Local, campus ou Buddy. O protótipo continua estático e demonstrativo; não use credenciais ou dados pessoais reais.

## Decisões e implementação

- Layout editorial com capa, avatar, apresentação, ações e abas; temas claro/escuro e organização adaptável.
- Capas iniciais com recursos ilustrativos existentes e gradientes. Envio de fotografia e capa, prévia, compressão WebP e ajuste vertical da capa. Sem recorte livre.
- Perfis de estudantes, intercambistas, visitantes, monitores e docentes adaptados ao vínculo existente. Monitor é uma atribuição, não um cargo autodeclarado.
- Afinidades calculadas por interseção de turmas acessíveis, interesses, conexões e idiomas; não há porcentagem de compatibilidade.
- Seções de interesses, níveis de idiomas autodeclarados, objetivos, habilidades, cursos de interesse e atalhos para Buddy, monitoria e cursos.
- Reutilização das publicações originais do feed, galeria de imagens associadas e até três publicações fixadas.
- Projetos com criação, edição, exclusão confirmada, descrição, habilidades e links HTTP(S); propostas de equipes vinculadas às publicações. Projetos antigos em texto migrados quando presentes.
- Reutilização do sistema de conexões, solicitações, bloqueio e mensagens das etapas anteriores. Prévia rápida em avatares do feed e em listas de participantes compatíveis.
- Editor por seção, privacidade por campo e prévia simplificada por público. Restrições de biografia/idiomas aplicadas também a busca de pessoas, Buddy e páginas públicas de cursos; curso protegido em metadados do feed e conversas privadas.
- Não são exibidas notas, faltas ou número de matrícula. As alterações do vínculo não são feitas livremente no editor.

## Revisão realizada

A primeira captura tinha uma capa excessivamente alta e a tela mobile escondia o contexto secundário sem indicar como acessá-lo. A capa foi reduzida, recursos ilustrativos existentes foram reaproveitados e um acesso explícito à aba Sobre foi acrescentado. Corrigiu-se a introdução de um elemento main aninhado, detectada pela regressão. A preservação da biografia privada foi ampliada para descoberta e Buddy. Os testes foram repetidos depois das correções.

## Testes executados

- `profile-interactions.py`: cinco vínculos, edição da biografia, criação de projeto, prévia e visibilidade em outra conta, mobile e navegação.
- `profile-extra.py`: fixação/desfixação, upload/remoção de capa, prévia rápida, seis larguras (320, 390, 768, 1024, 1440, 1920 px), ocultação da biografia na descoberta e Buddy.
- `messages-integration.py`: 17 rotas, atalhos contextuais, encaminhamento e restrição a visitantes.
- `entry-smoke.py` e `entry-roles.py`: entrada pública, cadastro, recuperação, permissões, idioma, tema e fotografia.
- Verificação de sintaxe JavaScript (`node --check`).

As cinco baterias concluíram sem erros JavaScript registrados. Foram executadas em Chromium/Playwright com HTML incorporado e armazenamento simulado. O teste por HTTP local foi bloqueado (`ERR_BLOCKED_BY_ADMINISTRATOR`), portanto persistência após recarga real não foi comprovada.

## Pendências e limites

- A etapa ainda precisa de refinamento: novos retratos para as contas antigas restantes, capas próprias mais variadas e conteúdo pessoal mais natural.
- Projetos não incluem imagem própria, colaboradores ou gestão de equipes além dos vínculos já existentes. Não há recorte livre ou editor avançado de aparência.
- Afinidades usam dados existentes e não um sistema de recomendação avançado. Os níveis de idioma são autodeclarados. Tradução livre não foi implementada.
- A prévia por público é uma aproximação local, não um teste de autorização de servidor; as demais superfícies legadas não passaram por auditoria exaustiva de privacidade. Não há segurança real.
- Acessibilidade integral, aparelhos físicos, persistência HTTP/file e avaliação por estudantes reais continuam pendentes. Não foi publicado no GitHub.

## Revisão final — etapa 05

A revisão preserva as funcionalidades das etapas 01–04 e os dados já editados. Foram criadas sete capas vetoriais originais, temáticas e escaláveis para Ana, Oliver, Lucas, Maya, Sofia, Beatriz e Alex. As imagens não são fotografias de locais reais. Capas enviadas pelo usuário são redimensionadas separadamente (até 1800 px); avatares até 1000 px. As biografias de demonstração foram atualizadas apenas quando correspondiam ao texto original, evitando sobrescrever personalizações.

- Cabeçalho desktop mais compacto, abas vazias ocultadas quando se visita outra pessoa, e painel de afinidades recolhível em telas menores. A primeira publicação passa a aparecer na área inicial da tela mobile testada.
- Afinidades com atalhos para turmas autorizadas, perfis de conexões mútuas, comunidades e Buddy. Idiomas mostram a direção da colaboração. Comparações normalizam aliases de interesses e idiomas; não há porcentagens artificiais.
- Editor com seleção visual de interesses e objetivos e opção de valores livres, favoritos opcionais, campos culturais e experiências voluntariamente destacadas. Experiências são referências aos lugares e eventos públicos existentes, não inferem presença nem expõem itens salvos automaticamente.
- Projetos com imagem opcional, situação, link, habilidades e convite a colaboradores conectados. Convites ficam pendentes até aceitação da conta convidada; nomes de colaboradores aceitos respeitam as regras de visibilidade de perfil. O perfil não é um gerenciador de tarefas.
- Contexto de futuros estudantes, intercambistas, monitores e docentes refinado com links para cursos, perguntas, Guia Local, eventos e monitoria. Mantido o acesso independente às áreas acadêmicas e sociais.
- Regra comum de visibilidade por campo para perfil e superfícies anteriores que usam profileFieldVisible. Prévia por público é explicitamente geral e conservadora para turmas/grupos privados; não simula uma pessoa específica nem segurança de servidor. Experiências possuem controle de privacidade próprio.

### Verificações desta rodada

Chromium/Playwright, HTML independente com armazenamento simulado:
- `profile-interactions.py`: passou (edição, projetos, privacidade, cinco vínculos, mobile e navegação).
- `profile-extra.py`: passou (fixação, envio/remoção de capa, prévia, seis larguras, privacidade na descoberta/Buddy).
- `profile-final-review.py`: passou (afinidades acionáveis, seleção visual, favoritos, experiências, imagem e estado do projeto, aceite de colaborador entre contas, privacidade de experiências, painel mobile recolhível).
- `messages-integration.py`: passou (17 rotas, atalhos, encaminhamento, permissões).
- `entry-smoke.py` e `entry-roles.py`: passaram (cadastro, retorno, permissões, tema, idioma e foto).
- Sintaxe JS verificada com Node. Capturas limpas de desktop e mobile geradas após a revisão. O teste com file:// foi bloqueado pelo ambiente (ERR_BLOCKED_BY_ADMINISTRATOR); persistência após recarga real segue não comprovada.

### Limitações restantes

Capas são ilustrações vetoriais, não um novo ensaio fotográfico. Os avatares antigos restantes foram preservados; não foram produzidos novos retratos. Editor mantém posicionamento vertical e prévia, sem recorte livre/zoom. A prévia de audiência é conservadora e não reproduz todos os estados específicos de outra conta. Traduções livres e autenticação real exigem backend; a tradução demonstrativa de Oliver foi acrescentada para o texto inicial. Anexos e preferências ainda estão sujeitos ao limite de armazenamento local. Auditoria integral de privacidade de todas as rotas legadas, acessibilidade WCAG, testes em aparelhos físicos e avaliação com estudantes reais permanecem pendentes. O protótipo não foi publicado no GitHub.
