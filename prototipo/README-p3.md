# Protótipo navegável — UniShare

<p align="center"><img src="../docs/assets/logo-unishare.png" alt="UniShare" width="360"></p>

**Grupo 5 · Sprint 3 · Revisão ampliada · 30/11/2026**

[Acessar protótipo pelo GitHub Pages](https://heitorrf.github.io/requisitos-2026--grupo5/prototipo/) · [Arquivo HTML](index.html) · [Pitch](../pitch.html)

## Acesso

A aplicação é executada em HTML, CSS e JavaScript, sem instalação de dependências. Abra `prototipo/index.html` após extrair ou clonar o repositório, ou acesse a publicação pelo GitHub Pages. Na tela de entrada, escolha uma conta de teste ou use o e-mail e o código `demo123`.

| Conta de teste | E-mail | Papel |
| --- | --- | --- |
| Oliver Martin | `oliver@unishare.demo` | Intercambista |
| Ana Ribeiro | `ana@unishare.demo` | Estudante local |
| Maya Chen | `maya@unishare.demo` | Intercambista |
| Alex Costa | `professor@unishare.demo` | Professor |
| Equipe UniShare | `admin@unishare.demo` | Administrador |

O cadastro local permite criar contas de estudante, intercambista ou candidato docente. A confirmação e a recuperação são simuladas com o código fictício `123456`, sem envio de e-mail. Em Configurações, é possível trocar a conta de teste ou restaurar os dados iniciais.

## Experiência demonstrativa

- **Internacionalização:** Guia Local com 24 itens e sete categorias, busca, comparação de regiões, gastronomia, detalhes, fontes externas, favoritos, recomendações e jornada de chegada.
- **Comunidade:** feed, publicação, edição, exclusão, reações, comentários, compartilhamento, busca de perfis, pedidos de conexão, mensagens entre conexões aceitas e bloqueio.
- **Grupos e turmas:** criação, edição, entrada, pedidos, decisões do responsável e participação. Turmas apenas agrupam pessoas; não há notas ou atividades.
- **Idioma:** interface em português e inglês, traduções pré-definidas de textos de exemplo e indicação de limite para texto livre.
- **Eventos e oportunidades:** busca, favoritos, divulgação por professor e recomendações de recursos conforme perfil.
- **Governança:** autorização docente, suspensão demonstrativa de conta, gestão de locais e recursos, denúncias e tratamento demonstrativo de pedidos de encerramento.

## Capturas da versão ampliada

<p align="center"><img src="mockups/guia.png" alt="Guia Local" width="950"></p>

| Interface | Captura | Casos de uso relacionados |
| --- | --- | --- |
| Acesso | [PNG](mockups/acesso.png) | CDU-02, CDU-03, CDU-04 |
| Cadastro | [PNG](mockups/cadastro.png) | CDU-01, CDU-07 |
| Início | [PNG](mockups/feed.png) | CDU-12, CDU-13, CDU-14 |
| Tradução no feed | [PNG](mockups/feed-traducao.png) | CDU-36, CDU-37 |
| Explorar pessoas | [PNG](mockups/explorar.png) | CDU-06, CDU-09, CDU-10 |
| Mensagens | [PNG](mockups/mensagens.png) | CDU-11, CDU-37 |
| Grupos | [PNG](mockups/grupos.png) | CDU-15, CDU-16, CDU-17 |
| Criar grupo | [PNG](mockups/criar-grupo.png) | CDU-15 |
| Detalhes do grupo | [PNG](mockups/grupo.png) | CDU-15, CDU-17 |
| Turmas | [PNG](mockups/turmas.png) | CDU-22 a CDU-25 |
| Criar turma | [PNG](mockups/criar-turma.png) | CDU-22 |
| Detalhes da turma | [PNG](mockups/turma.png) | CDU-23 a CDU-25 |
| Guia Local | [PNG](mockups/guia.png) | CDU-18 |
| Moradia | [PNG](mockups/moradia.png) | CDU-18 |
| Turismo | [PNG](mockups/turismo.png) | CDU-18 |
| Gastronomia | [PNG](mockups/gastronomia.png) | CDU-18 |
| Detalhes de local | [PNG](mockups/local.png) | CDU-18 |
| Minha jornada | [PNG](mockups/jornada.png) | Extensão demonstrativa do CDU-18 |
| Itens salvos | [PNG](mockups/salvos.png) | CDU-14; extensão do CDU-18 |
| Eventos | [PNG](mockups/eventos.png) | CDU-19, CDU-20 |
| Recomendações | [PNG](mockups/recomendacoes.png) | CDU-21 |
| Perfil | [PNG](mockups/perfil.png) | CDU-05, CDU-06 |
| Notificações | [PNG](mockups/notificacoes.png) | CDU-10, CDU-15, CDU-24, CDU-25 |
| Configurações | [PNG](mockups/configuracoes.png) | CDU-04, CDU-07, CDU-08, CDU-36, CDU-44 |
| Administração | [PNG](mockups/administracao.png) | CDU-38 a CDU-45 |
| Catálogo de referências | [PNG](mockups/catalogo.png) | CDU-41 |

Os [wireframes da etapa anterior](wireframes/) permanecem como evidência de evolução do desenho de interfaces. As capturas acima refletem a nova aplicação navegável. A [cobertura dos requisitos](../docs/validacao/cobertura-prototipo.md) registra o que está representado e os limites da simulação.

## Limites e dados

O protótipo usa armazenamento local do navegador. As contas de teste compartilham o mesmo catálogo e estado apenas naquele navegador, e não há comunicação entre dispositivos. A autenticação, autorização, verificação e recuperação são fictícias; não se deve inserir senha ou dado pessoal real. O serviço de tradução livre, o backend, a autenticação segura e a persistência em servidor não foram implementados. A persistência depende da disponibilidade do armazenamento local no navegador.

O Guia Local contém descrições orientativas, ilustrações originais conceituais (não fotografias) e referências a locais reais. Não oferece preços, avaliações, horários, disponibilidade, garantias de segurança, aluguel, reservas nem rotas em tempo real. A localização é consultada por busca externa. Relatos e eventos internos são fictícios. As fontes de referência estão em [fontes-guia.md](fontes-guia.md).
