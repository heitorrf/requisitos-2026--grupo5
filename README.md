# UniShare — Sua universidade, além da sala de aula.

## Entrega atual — P3 / versão completa

[**Pitch em PDF**](apresentacao/Pitch-UniShare.pdf) · [PowerPoint editável](apresentacao/Pitch-UniShare.pptx) · [Roteiro de 9min20s](apresentacao/roteiro-apresentacao.md) · [Pitch web](pitch.html) · [Escopo das 18 etapas e rastreabilidade das extensões](docs/versao-completa.md) · [HTML independente](prototipo/UniShare-Completo.html)

[**Revisão da tradução bidirecional**](docs/validacao/traducao-p3.md) · [Captura do feed traduzido](apresentacao/capturas/UniShare-Traducao-Feed.png)

A versão atual integra descoberta, matrícula simulada, comunidades, Guia Local, campus, Buddy, eventos, futuros estudantes e monitoria. A documentação formal abaixo é a linha de base P3; as extensões estão registradas separadamente. A aplicação é demonstrativa e independente da Unifor. Os dados são fictícios.


<p align="center"><img src="docs/assets/logo-unishare.png" alt="Logomarca UniShare" width="560"></p>

**Uma comunidade universitária multicultural.**

O UniShare conecta futuros estudantes, alunos locais, intercambistas, monitores e professores. A aplicação demonstrativa é independente da Unifor, com foco inicial na comunidade da instituição.

[**Acessar UniShare**](https://heitorrf.github.io/requisitos-2026--grupo5/prototipo/) · [Edição Campus e mudanças](docs/evolucao-campus.md) · [Capturas atuais](prototipo/README.md).

## Sobre o projeto

Estudar em outro país exige conhecer pessoas, compreender a rotina universitária, encontrar informações de adaptação e superar barreiras linguísticas. O UniShare propõe uma rede social acadêmica que aproxima estudantes locais, intercambistas e professores em um ambiente de colaboração e integração cultural.

A proposta combina a dinâmica de comunicação do Twitter/X, a descoberta de pessoas e oportunidades do LinkedIn e a exploração de destinos inspirada em plataformas de turismo como a Decolar. O Guia Local reúne orientações de moradia, turismo, cultura, gastronomia, transporte, serviços e estudo. A comunicação e a tradução sob demanda apoiam a integração entre culturas. A plataforma complementa, mas não substitui, sistemas acadêmicos oficiais.

<p align="center"><img src="prototipo/capturas-campus/feed.png" alt="Interface inicial navegável do UniShare" width="950"></p>

*Captura do protótipo navegável, com dados fictícios.*

## Público e funcionalidades — linha de base P3

A edição Campus amplia a experiência de entrada, convivência, matrícula simulada e monitoria. O [registro de evolução](docs/evolucao-campus.md) descreve os comportamentos adicionais. As tabelas, documentos e diagramas abaixo permanecem como referência histórica da P3 e não constituem uma especificação integral da nova edição.

Estudantes locais e intercambistas participam da rede, enquanto professores autorizados organizam suas turmas. Administradores atuam na governança da plataforma. Visitantes e candidatos a professor têm acesso condicionado ao seu papel.

| Módulo | Responsabilidade |
| --- | --- |
| M01 — Identidade e Perfis | Cadastro, autenticação, perfis e solicitação de autorização docente |
| M02 — Rede Social e Comunicação | Busca, conexões, mensagens, publicações e grupos de estudo |
| M03 — Integração Cultural e Descoberta | Guia de adaptação, locais, eventos e recomendações |
| M04 — Integração Acadêmica | Turmas para agrupar colegas e gerenciar participação |
| M05 — Acessibilidade Linguística | Seleção do idioma e tradução textual sob demanda |
| M06 — Administração e Moderação | Acessos, autorização docente, catálogos, denúncias e exclusão |

## Documentação

| P1 — Elicitação e modelagem | P2 — Especificação e prototipação |
| --- | --- |
| [Visão da Demanda v5.0](docs/01-visao-demanda.md) | [SRS v2.0 — estrutura IEEE 830](docs/srs/SRS-UniShare-v2.0.md) |
| [Stakeholders](docs/02-stakeholders.md) | [Especificações dos 35 casos de uso](docs/casos-de-uso/README.md) |
| [Roteiro de entrevistas](docs/elicitacao/roteiro-entrevistas.md) | [Matriz de rastreabilidade](docs/validacao/matriz-rastreabilidade.md) |
| [Resultados de elicitação e situação das entrevistas](docs/elicitacao/resultados-entrevistas.md) | [Revisão de consistência](docs/validacao/revisao-consistencia.md) |
| [Requisitos funcionais](docs/requisitos/requisitos-funcionais.md) | [Registro de verificações](docs/validacao/verificacoes.md) |
| [Requisitos não funcionais](docs/requisitos/requisitos-nao-funcionais.md) | [Wireframes e mockups](prototipo/README.md) |
| [Regras de negócio](docs/requisitos/regras-de-negocio.md) | [Modelagem UML atualizada](diagramas-uml/README.md) |
| [Backlog priorizado](gestao/backlog.md) | [Acompanhamento P1/P2](gestao/entregas-p1-p2.md) |
| [Glossário](docs/requisitos/glossario.md) | — |

## Modelagem UML

| Diagrama | Visualização | Fonte editável |
| --- | --- | --- |
| Visão geral dos casos de uso | [SVG](diagramas-uml/casos-de-uso/visao-geral.svg) | [PlantUML](diagramas-uml/casos-de-uso/visao-geral.puml) |
| Casos de uso por módulo | [Índice dos seis módulos](diagramas-uml/README.md) | [Fontes](diagramas-uml/casos-de-uso/) |
| Hierarquia dos atores | [SVG](diagramas-uml/casos-de-uso/atores.svg) | [PlantUML](diagramas-uml/casos-de-uso/atores.puml) |
| Componentes | [SVG](diagramas-uml/componentes/componentes.svg) | [PlantUML](diagramas-uml/componentes/componentes.puml) |
| Implantação | [SVG](diagramas-uml/implantacao/implantacao.svg) | [PlantUML](diagramas-uml/implantacao/implantacao.puml) |

O contexto e os diagramas modulares complementam a visão geral. As imagens SVG são prévias; as fontes PlantUML representam a proposta UML editável.

## Prototipação

O [protótipo navegável publicado via GitHub Pages](https://heitorrf.github.io/requisitos-2026--grupo5/prototipo/) representa a experiência de entrada, adaptação e integração do usuário. O acesso também está disponível pelo arquivo [index.html](prototipo/index.html), após extração ou clonagem do repositório.

O Guia Local contém 24 exemplos de lugares, regiões, gastronomia e orientações, distribuídos em sete categorias. A jornada de adaptação, os favoritos, o feed, as conexões, os grupos, as turmas, as mensagens e a moderação utilizam estado local no navegador, com contas de demonstração distintas. Não há servidor, autenticação real, envio de e-mails ou comunicação entre dispositivos. A tradução PT/EN usa exemplos locais e tradução automática condicional.

<p align="center"><img src="prototipo/capturas-campus/guia.png" alt="Guia Local do UniShare" width="950"></p>

O [índice visual e guia de utilização](prototipo/README.md) reúne as capturas da edição Campus e o histórico visual da P3. Consulte também a [cobertura de requisitos do protótipo](docs/validacao/cobertura-prototipo.md).

## Apresentação final — P3 (histórico)

[Pitch em PDF](apresentacao/Pitch-UniShare.pdf) · [Pitch HTML](pitch.html) · [Roteiro da apresentação](apresentacao/roteiro-apresentacao.md) · [Evolução por sprint](gestao/entregas-p3.md)

O pitch segue as seções do [template Feira Livre](https://github.com/marcelobezerra-dotcom/requisitos-projeto-feira-livre-2026-01). Para executar a demonstração localmente, extraia ou clone o repositório e abra `prototipo/index.html` no navegador. O GitHub não executa HTML diretamente; a publicação por Pages depende de configuração.

## Gestão do projeto

[Kanban](https://github.com/users/heitorrf/projects/1/views/1) · [Issues](https://github.com/heitorrf/requisitos-2026--grupo5/issues) · [Milestones](https://github.com/heitorrf/requisitos-2026--grupo5/milestones)

| Sprint | Marco | Foco |
| --- | --- | --- |
| 1 | M1 | Elicitação, requisitos e UML inicial |
| 2 | M2 | SRS, consistência e prototipação |
| 3 | M3 | Revisão do escopo, protótipo navegável e pitch final |

A Sprint 3 incorpora o feedback docente de 25/11/2026: internacionalização como foco, turmas exclusivamente para agrupamento e ligação das interfaces. A especificação de referência da P3 contém 35 RFs/CDUs, 22 RNFs e 16 regras de negócio. Os IDs retirados são documentados no [registro de evolução](gestao/entregas-p3.md). As entrevistas com usuários finais ainda não foram comprovadas; o estado das issues deve ser consultado no GitHub Projects.

## Organização

```text
docs/            Visão, stakeholders, elicitação, requisitos, CDUs, SRS e validação
diagramas-uml/   Diagramas e fontes de modelagem
gestao/          Backlog e acompanhamento de entregas
prototipo/       Protótipo navegável, wireframes e capturas
apresentacao/    Pitch PDF e roteiro
pitch.html       Pitch no formato web
index.html       Página de entrada para publicação estática
```

## Referências

- [LAPIS — guia metodológico, templates e exemplos](https://github.com/marcelobezerra-dotcom/Lapis-unifor).
- Orientações P1, P2 e P3 da disciplina (estrutura SRS solicitada: IEEE 830).
- Twitter/X e LinkedIn — referências conceituais de interação e interface, não integrações.

## Sobre a edição

Aplicação demonstrativa independente; sem autenticação, integração institucional ou comunicação entre dispositivos em produção.

## Descoberta e pesquisa

[Documentação da etapa 06](prototipo/DESCOBERTA.md) · [Abrir protótipo](prototipo/index.html)
