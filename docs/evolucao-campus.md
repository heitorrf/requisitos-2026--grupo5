# Evolução do produto — UniShare Campus

<p align="center"><img src="assets/logo-unishare.png" alt="UniShare" width="360"></p>

## Objetivo

Ampliar a experiência de internacionalização por meio de uma comunidade universitária que oferece utilidade tanto a estudantes locais quanto a intercambistas e interessados em ingressar na instituição. O foco inicial é a Unifor, sem pretensão de substituir serviços institucionais.

## Alterações demonstradas

| Identificador de evolução | Comportamento apresentado | Limite / condição |
| --- | --- | --- |
| EC-01 | Entrada pública com cursos, campus, eventos e relatos | Informações exemplificativas; portal institucional como referência |
| EC-02 | Conta de visitante com perguntas e solicitações de contato | Sem acesso a turmas e comunidades privadas; interação com estudantes voluntários |
| EC-03 | Conversão de visitante em estudante | Vínculo simulado; preservação da conta local |
| EC-04 | Personalização de interesses, idiomas, curso e semestre | Preferências locais |
| EC-05 | Feed segmentado por contexto, conexões e curso | Regras locais, sem algoritmo remoto |
| EC-06 | Publicações com foto, pergunta, pedido de equipe, enquete e visibilidade | Arquivos locais e permissões simuladas |
| EC-07 | Perfil com avatar, capa, habilidades, projetos e opção de orientar visitantes | Dados locais; sem verificação institucional |
| EC-08 | Comunidades permanentes por curso e grupos de interesse | Participação local |
| EC-09 | Comunidades de turma associadas aos registros de matrícula de exemplo | Sem acesso ao sistema acadêmico; exige parceria futura |
| EC-10 | Chat e discussões da turma; lista de participantes restrita | Sem notas, provas ou avaliação |
| EC-11 | Monitoria por disciplina, designação pelo professor e horários de atendimento | Função adicional do estudante; sem autenticação institucional |
| EC-12 | Buddy e solicitações de contato | Convites, aceitação e conversas locais |
| EC-13 | Eventos de estudantes e professores, confirmação e interesse | Eventos e participações de exemplo |
| EC-14 | Guia do campus e cidade | Ilustrações e informações orientativas; sem dados geográficos em tempo real |
| EC-15 | Mensagens privadas com solicitação, resposta, imagens e compartilhamento de locais e eventos | Entre contas do mesmo navegador |
| EC-16 | Busca ampliada, notificações, preferências, tema escuro | Não equivale a um serviço operacional |

## Relação com a documentação da P3

A edição Campus é uma evolução demonstrativa posterior à especificação de referência da P3. Os identificadores EC acima servem para explicitar a diferença entre as versões e não substituem os RF/CDU já versionados. A visão v5.0, o SRS v2.0, o catálogo, os diagramas e o pitch da P3 descrevem a versão anterior; precisam de revisão formal caso a evolução seja incorporada como nova linha de base acadêmica. Não se declara que os novos comportamentos foram homologados por usuários ou pela instituição.

## Validação técnica da evolução

Foram verificados, em Chromium com os recursos da aplicação incorporados a uma página de teste e armazenamento local substituído por um equivalente em memória: abertura das áreas principais, criação e votação em enquete, mensagens de turma, criação de evento privado e restrição ao visitante, criação e chat de grupo, publicação de horário de monitoria, solicitação de orientação, pergunta de visitante, solicitação e aceitação de mensagem, resposta entre contas, conversão de visitante, matrícula simulada, ingresso em turma, convite Buddy e alteração de tema. Foi verificada a largura do documento em uma janela de 390 px. Não houve erros JavaScript nos fluxos testados. Não foram executados testes com usuários reais, verificação completa de acessibilidade ou testes de segurança. A publicação no GitHub Pages depende do envio dos arquivos.

[Capturas e acesso ao protótipo](../prototipo/README.md).
