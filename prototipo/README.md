# UniShare — experiência universitária

## Versão completa atual

[Executar HTML independente](UniShare-Completo.html) · [Escopo e limitações](../docs/versao-completa.md) · [Capturas atuais](capturas-versao-completa/)

As 18 frentes estão reunidas no protótipo, com matrícula simulada, comunidades, eventos, Buddy, campus e monitoria. As capturas anteriores abaixo são históricas. A versão atual pode ser acessada pelo `index.html` ou pelo HTML independente.


<p align="center"><img src="../docs/assets/logo-unishare.png" alt="UniShare" width="360"></p>

**Sua universidade, além da sala de aula.**

[Abrir aplicação publicada](https://heitorrf.github.io/requisitos-2026--grupo5/prototipo/) · [Abrir HTML local](index.html) · [Evolução da experiência Campus](../docs/evolucao-campus.md)

## Acesso

A aplicação funciona no navegador, sem instalação. A página pública permite consultar cursos, campus, perguntas, relatos e eventos abertos antes da autenticação. Selecione **Entrar → Experimentar UniShare** para acessar uma conta de exemplo. A administração está em uma seção de acesso de teste separada. Todos os códigos de acesso de exemplo são `demo123`; o código fictício de confirmação de cadastro é `123456`.

| Conta | E-mail | Experiência |
| --- | --- | --- |
| Beatriz Nunes | `bia@unishare.demo` | Futura estudante |
| Ana Ribeiro | `ana@unishare.demo` | Estudante local |
| Oliver Martin | `oliver@unishare.demo` | Intercambista |
| Lucas Almeida | `lucas@unishare.demo` | Estudante e monitor |
| Alex Costa | `professor@unishare.demo` | Professor |
| Equipe UniShare | `admin@unishare.demo` | Administração |

## Experiência

O feed apresenta conteúdo da comunidade e filtros por curso e conexões. As publicações podem conter fotos locais, perguntas, enquetes, pedidos de equipe e conteúdo compartilhado. Os perfis aceitam fotografia de perfil e capa, interesses, idiomas, semestre, habilidades e projetos. Visitantes podem explorar conteúdo público e solicitar contato com estudantes disponíveis para orientar. A passagem para estudante é simulada sem substituir a conta.

As comunidades incluem grupos de interesse, comunidades permanentes de curso e turmas de disciplinas. A matrícula de exemplo permite incluir estudantes automaticamente nas comunidades das disciplinas; somente usuários com vínculo simulado acessam os participantes e as conversas de suas turmas. Monitores têm funções adicionais em disciplinas específicas. Professores podem designar monitores e divulgar oportunidades. Não há notas, entrega de atividades ou avaliação acadêmica.

O Guia Local preserva o catálogo de Fortaleza e passa a incluir uma área de campus. Buddy, parceiros de idiomas, eventos comunitários e solicitações de mensagens apoiam a convivência. A interface tem navegação responsiva e tema escuro.

## Capturas da edição Campus

<p align="center"><img src="capturas-campus/feed.png" alt="Feed universitário" width="950"></p>

| Tela | Captura |
| --- | --- |
| Entrada pública | [PNG](capturas-campus/entrada.png) |
| Feed | [PNG](capturas-campus/feed.png) |
| Futuro estudante | [PNG](capturas-campus/visitante.png) |
| Descobrir | [PNG](capturas-campus/descobrir.png) |
| Comunidades | [PNG](capturas-campus/comunidades.png) |
| Turma | [PNG](capturas-campus/turma.png) |
| Monitoria | [PNG](capturas-campus/monitoria.png) |
| Buddy | [PNG](capturas-campus/buddy.png) |
| Guia Local | [PNG](capturas-campus/guia.png) |
| Campus | [PNG](capturas-campus/campus.png) |
| Eventos | [PNG](capturas-campus/eventos.png) |
| Mensagens | [PNG](capturas-campus/mensagens.png) |
| Perfil | [PNG](capturas-campus/perfil.png) |
| Mobile | [PNG](capturas-campus/mobile.png) |

As capturas e os [wireframes](wireframes/) da P3 anterior continuam preservados em [README-p3.md](README-p3.md) e [mockups/](mockups/). Não devem ser confundidos com o desenho atual.

## Limites

Ambiente demonstrativo independente, sem vínculo institucional oficial. A matrícula, a monitoria, a autenticação, a recuperação, as permissões e a integração de contas são simuladas. Dados de exemplo e interações ficam no navegador e não são compartilhados entre dispositivos. Não utilize senhas ou dados pessoais reais. A tradução PT/EN oferece exemplos bilíngues locais, API do navegador quando suportada e serviço externo opcional com consentimento; as novas interfaces ainda contêm rótulos em português mesmo com a seleção de inglês. O catálogo não fornece preços, horários ou segurança em tempo real. As ilustrações são conceituais, não fotografias de locais ou pessoas. Consulte [fontes-guia.md](fontes-guia.md) para as referências existentes.

## Experiência de entrada

[Registro técnico e revisão da etapa 02](ENTRADA.md). Para criar um HTML independente: `python build-standalone.py UniShare.html`.

## Etapa 04 — Mensagens e chats

[Registro de implementação e testes](MENSAGENS.md) · [Captura desktop](capturas-mensagens/UniShare-Etapa4-chat.png) · [Tema escuro](capturas-mensagens/UniShare-Etapa4-escuro.png) · [Mobile](capturas-mensagens/UniShare-Etapa4-mobile.png).

## Etapa 06 — Descoberta e pesquisa

Consulte [DESCOBERTA.md](DESCOBERTA.md) para decisões, testes e limitações.
