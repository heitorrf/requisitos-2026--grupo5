# Roteiro de apresentação — UniShare | P3

**Duração planejada: 9min20s.** Pode ser apresentado por uma única pessoa. Se houver divisão, uma pessoa faz os slides 1–6, outra demonstra e outra encerra. Não ler os tópicos literalmente; as falas abaixo servem como guia.

## 1. Abertura — 0:00–0:25
“Boa noite, professor. Nosso projeto é o UniShare, uma rede social universitária pensada inicialmente para a Unifor. A proposta é aproximar as pessoas e facilitar a experiência universitária dentro e fora da sala de aula.”

## 2. Problema — 0:25–1:15
“Na Unifor, cada disciplina pode ter uma turma diferente. Isso dificulta criar vínculos, principalmente para quem acabou de entrar. Além disso, as conversas e informações acabam espalhadas em grupos de WhatsApp, redes sociais e outros canais. Para intercambistas, existe ainda a dificuldade do idioma e da adaptação à cidade. E quem nem entrou na faculdade muitas vezes não sabe como é a rotina dos estudantes. Identificamos essas necessidades como hipóteses de projeto, não como resultados de entrevistas realizadas.”

## 3. Público-alvo — 1:15–1:55
“Pensamos em cinco experiências: aluno local, intercambista, futuro aluno, monitor e professor. O estudante local é o público principal. O intercambista tem os mesmos recursos sociais e uma camada de integração cultural. O não matriculado conhece cursos e estudantes por meio dos espaços públicos. O monitor é um aluno com atribuições adicionais, e o professor participa da comunidade e das iniciativas acadêmicas. Existe ainda um perfil administrativo separado para moderação.”

## 4. Solução — 1:55–2:35
“O UniShare reúne essas possibilidades em uma rede social com contexto acadêmico. A ideia não é substituir o WhatsApp, o Instagram ou o AVA, mas oferecer algo que eles não integram: encontrar colegas das próprias disciplinas, conhecer comunidades, colaborar em projetos, descobrir oportunidades e explorar a cidade. Retiramos notas, faltas e atividades avaliativas, conforme o feedback recebido. A turma serve para aproximar pessoas.”

## 5. Funcionalidades sociais e acadêmicas — 2:35–3:10
“Temos feed, perfis, conexões, mensagens e comunidades. O perfil permite identificar interesses e turmas em comum. No protótipo, a matrícula é simulada: ao selecionar disciplinas, o estudante ganha acesso aos espaços correspondentes. Também pode procurar integrantes para projetos e participar de encontros de monitoria, sem transformar a plataforma em um sistema de gestão de atividades.”

## 6. Internacionalização e descoberta — 3:10–3:45
“A internacionalização aparece em toda a rede. Um estudante pode traduzir publicações, comentários, respostas, biografias e mensagens nos dois sentidos, de inglês para português e de português para inglês, preservando o texto original. O Buddy aproxima pessoas com objetivos linguísticos compatíveis e o Guia Local ajuda na adaptação. A descoberta reúne eventos, comunidades, projetos, pessoas, campus e cursos. Assim, mesmo quem não pretende publicar ou conversar pode encontrar uma experiência útil.”

## 7. Demonstração ao vivo — 3:45–6:35 (2min50s)
Abra o protótipo antes de iniciar a apresentação. Use **Entrar → Experimentar UniShare** ou as contas abaixo. Todas têm senha `demo123`. Se precisar confirmar cadastro, use `123456` (código fictício). Não faça um cadastro do zero durante o pitch.

| Tempo | O que fazer | O que dizer |
|---|---|---|
| 3:45–4:25 | Ana (`ana@unishare.demo`): abrir Descobrir e a pesquisa vazia; clicar em uma categoria | “A pesquisa não depende de digitar um termo. Ela permite explorar categorias e encontrar conteúdos com contexto.” |
| 4:25–5:05 | Ana: Minhas turmas → abrir uma disciplina → chat ou participantes | “Cada cadeira pode ter sua própria turma e espaço de comunicação. O vínculo com a matrícula é simulado nesta versão.” |
| 5:05–5:55 | Antes de trocar de conta, como Ana, abra a publicação de Oliver (no feed ou `#entry-post/f3p1`) e clique em Traduzir → EN → PT. Troque para Oliver e abra Buddy e Guia Local. | “O idioma não precisa impedir a interação. Aqui podemos traduzir o conteúdo sem perder o original, e também encontrar parceiros de idioma e explorar a cidade.” |
| 5:55–6:35 | Beatriz (`bia@unishare.demo`): Conheça a Unifor → curso → perguntas | “Mesmo antes de se matricular, a pessoa consegue explorar cursos, dúvidas e experiências públicas, sem acessar turmas privadas.” |

Se a internet falhar, abra o HTML independente. Se a troca de conta consumir tempo, use as capturas dos slides 5–7 e explique os fluxos. Não tente demonstrar todas as funções.

## 8. Benefícios e impacto — 6:35–7:10
“Esperamos facilitar a aproximação entre estudantes, diminuir a dificuldade de encontrar informações e incentivar a participação em atividades universitárias. Para intercambistas, esperamos uma adaptação mais fácil; para futuros alunos, uma decisão mais informada. Esses são benefícios esperados: ainda não medimos impacto com usuários reais.”

## 9. Engenharia de Requisitos e repositório — 7:10–8:25
Abra o README do GitHub e mostre a visão, requisitos, SRS, casos de uso, UML e matriz de rastreabilidade. Em seguida abra Issues e GitHub Projects e mostre o estado real dos itens, sem afirmar que foram encerrados se não estiverem.

“Na P1 organizamos visão, stakeholders, necessidades e modelagem. Na P2 avançamos na especificação e no protótipo inicial. Na P3 revisamos o escopo a partir do feedback e passamos a um protótipo navegável, ampliando a internacionalização e os fluxos sociais. Mantivemos a linha de base de 35 requisitos funcionais e casos de uso, e documentamos as extensões da versão atual separadamente para não inventar validações nem perder a rastreabilidade. O Kanban e as issues mostram o acompanhamento do trabalho.”

## 10. Próximos passos — 8:25–8:55
“O protótipo funciona localmente no navegador com dados fictícios. Ainda não existe backend, integração institucional ou autenticação real. A tradução possui exemplos bilíngues locais e suporte condicional a tradução automática do navegador ou serviço externo mediante consentimento. A próxima fase seria validar com estudantes e professores, refinar acessibilidade, implementar segurança e integração autorizada com a instituição.”

## 11. Encerramento — 8:55–9:20
“O objetivo do UniShare é fazer com que a experiência universitária vá além da sala de aula, facilitando conexões, colaboração e integração cultural. Aqui estão o repositório e o protótipo. Obrigado.”

## Antes de apresentar
- Abra o PDF, o protótipo e o GitHub Projects em abas separadas.
- Confira se a versão nova já foi publicada no GitHub Pages; mantenha o HTML local como reserva.
- Confira as issues reais e a situação do Kanban; não invente sprints, datas, entrevistas ou homologações.
- Repositório: https://github.com/heitorrf/requisitos-2026--grupo5
- Protótipo: https://heitorrf.github.io/requisitos-2026--grupo5/prototipo/
- Kanban: https://github.com/users/heitorrf/projects/1/views/1

## Se o professor perguntar
**O que diferencia de outras redes?** Vínculo acadêmico, turmas por disciplina, integração cultural e descoberta de experiências da universidade em uma mesma plataforma.

**Como a matrícula funciona?** É uma seleção demonstrativa no navegador, não integração com a Unifor. A versão real precisaria de autorização e validação institucional.

**As mensagens são reais?** Funcionam entre contas de exemplo no mesmo armazenamento local, não entre dispositivos independentes.

**Como foi validado?** Revisão de consistência e testes de fluxos do protótipo; entrevistas e homologação com público real ainda não foram realizadas.

**Como funciona a tradução?** O botão aparece nos conteúdos textuais de terceiros nos fluxos revisados. Os exemplos demonstrativos têm traduções locais nos dois sentidos; textos livres usam a API do navegador quando disponível, ou MyMemory mediante consentimento. O fluxo externo foi testado com resposta simulada, não com uma chamada real.

**O projeto substitui o AVA?** Não. Não inclui notas, faltas, provas, entrega de atividades ou registros oficiais.
