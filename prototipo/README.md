# Protótipo navegável — UniShare

<p align="center"><img src="../docs/assets/logo-unishare.png" alt="UniShare" width="360"></p>

**Grupo 5 · Sprint 3 · 30/11/2026**

## Demonstração

[Abrir protótipo (arquivo HTML)](index.html) · [Pitch](../pitch.html)

A interface é uma simulação executável em HTML, CSS e JavaScript, sem dependências externas, com dados fictícios e estado temporário em memória. Para executar, abra `prototipo/index.html` no navegador após clonar ou extrair o repositório. O GitHub exibe o código HTML, não a aplicação; a publicação via GitHub Pages depende de habilitação pelo grupo.

### Fluxos demonstráveis

1. Feed → traduzir publicação → alternar idioma da interface (português/inglês). A tradução é pré-definida para o exemplo; o original permanece acessível.
2. Grupos → Criar grupo → informar nome, tema, descrição e ingresso aberto/restrito → confirmar → visualizar novo grupo.
3. Turmas → turma disponível → solicitar ingresso → alternar para professor no seletor de demonstração → aprovar pedido → voltar ao perfil estudante e consultar participantes.
4. Mensagens → enviar texto a uma conexão fictícia; explorar perfis e oportunidades.
5. Professor → Criar turma → preencher os dados e confirmar. Administração → consultar exemplos de autorização docente e denúncia.

O seletor de papel é uma ferramenta de demonstração, não um mecanismo de autenticação. O botão Reiniciar retorna ao estado inicial. As interações não enviam dados a terceiros nem comprovam segurança, persistência ou desempenho de produção.

## Interfaces e rastreabilidade

| Tela | Wireframe | Captura do protótipo | Casos representados |
| --- | --- | --- | --- |
| Início | [SVG](wireframes/feed.svg) | [PNG](mockups/feed.png) | CDU-12, CDU-13, CDU-37 |
| Explorar | [SVG](wireframes/explorar.svg) | [PNG](mockups/explorar.png) | CDU-09, CDU-10, CDU-18, CDU-19, CDU-21 |
| Mensagens | [SVG](wireframes/mensagens.svg) | [PNG](mockups/mensagens.png) | CDU-11, CDU-37 |
| Grupos | [SVG](wireframes/grupos.svg) | [PNG](mockups/grupos.png) | CDU-15, CDU-16, CDU-17 |
| Turmas | [SVG](wireframes/turmas.svg) | [PNG](mockups/turmas.png) | CDU-22 a CDU-25 |
| Perfil acadêmico | [SVG](wireframes/perfil.svg) | [PNG](mockups/perfil.png) | CDU-05, CDU-06 |
| Administração | [SVG](wireframes/administracao.svg) | [PNG](mockups/administracao.png) | CDU-39, CDU-43 |
| Acesso | [SVG](wireframes/acesso.svg) | [PNG](mockups/acesso.png) | CDU-02 (entrada demonstrativa) |
| Criar grupo | [SVG](wireframes/criar-grupo.svg) | [PNG](mockups/criar-grupo.png) | CDU-15 |
| Detalhes do grupo | [SVG](wireframes/grupo.svg) | [PNG](mockups/grupo.png) | CDU-15, CDU-17 |
| Criar turma | [SVG](wireframes/criar-turma.svg) | [PNG](mockups/criar-turma.png) | CDU-22 |
| Detalhes da turma | [SVG](wireframes/turma.svg) | [PNG](mockups/turma.png) | CDU-23, CDU-24, CDU-25 |

## Escopo visual

As interfaces da P2 foram revisadas após a orientação docente: turmas servem exclusivamente ao agrupamento de pessoas. As telas antigas de atividades e notas foram retiradas; a criação de grupos e de turmas possui fluxo explícito. As imagens atuais são capturas da simulação, não telas de um serviço em produção. A cobertura visual é representativa; o SRS define todos os requisitos, inclusive aqueles não simulados.
