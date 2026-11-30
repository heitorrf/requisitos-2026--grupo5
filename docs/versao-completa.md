# Versão completa — extensão da linha de base P3

**30/11/2026 | Grupo 5**

O UniShare propõe uma rede social multicultural para a comunidade da Unifor, incluindo pessoas não matriculadas. A versão completa cobre as 18 frentes planejadas em profundidade desigual. Trata-se de um protótipo navegável local, não de um produto em produção.

A linha de base formal de 35 RF/CDU, 22 RNF e 16 RN permanece preservada para manter os IDs e os diagramas. A tabela abaixo vincula as extensões às áreas relacionadas, sem afirmar que cada novo comportamento já possui um CDU formal próprio ou foi homologado. Alterações futuras da especificação deverão ser aprovadas e rastreadas.

| Etapa | Área | Escopo demonstrativo | Relação com a linha de base |
|---|---|---|---|
| 01 | Design e navegação | Temas, navegação responsiva, componentes | RF-36 / RNF existentes |
| 02 | Entrada e cadastro | Página pública, contas de exemplo e vínculos | RF-01–08 |
| 03 | Feed | Publicações, enquetes, equipes e interações | RF-12–14 |
| 04 | Mensagens | Chats privados, coletivos, anexos e reações | RF-11, 15, 17 |
| 05 | Perfis | Afinidades, projetos, experiências e privacidade | RF-05–06, 10 |
| 06 | Descoberta | Busca por categorias e recomendações | RF-09, 16, 19, 21 |
| 07 | Turmas e matrícula | Seleção simulada de disciplinas e acesso aos chats | RF-22–25 (extensão: seleção de matrícula) |
| 08 | Comunidades | Criação, pedidos, aprovação e participação | RF-15–17 |
| 09 | Guia Local | Categorias, bairros, gastronomia e orientações | RF-18, 40 |
| 10 | Campus | Espaços, serviços e orientação | RF-18 |
| 11 | Buddy | Parceiros, convites e encerramento | RF-09–11, 37 (extensão: Buddy) |
| 12 | Eventos | Descoberta e confirmação de presença | RF-19–20 (extensão: RSVP) |
| 13 | Futuros estudantes | Cursos e perguntas públicas | RF-01, 06, 18–19 (extensão: perguntas) |
| 14 | Monitoria e professores | Encontros e pedidos de atendimento | RF-07, 19–25 (extensão: monitoria) |
| 15 | Complementares | Salvos, jornada, referências e notificações | RF-14, 18, 21 |
| 16 | Configurações e administração | Preferências, bloqueio e moderação demonstrativa | RF-36–45 |
| 17 | Mobile e testes | Responsividade e testes automatizados de fluxos | RNF existentes; auditoria integral pendente |
| 18 | Documentação e publicação | README, pitch, roteiro, matriz e pacote para Pages | Publicação remota depende de push |

## Extensões para validação futura

| ID proposto | Comportamento | Critério demonstrativo |
|---|---|---|
| EXT-01 | Matrícula simulada por disciplina | Selecionar disciplina libera acesso ao grupo; remover retira acesso. Visitante não altera matrícula. |
| EXT-02 | Buddy | Convite exige aceitação; parceria pode ser encerrada. |
| EXT-03 | Presença em eventos | Confirmar presença inclui evento na lista pessoal; cancelar remove. |
| EXT-04 | Perguntas públicas | Futuro aluno publica pergunta; estudante autorizado responde. |
| EXT-05 | Monitoria | Monitor cria encontro; estudante solicita participação. |
| EXT-06 | Projetos e equipes | Criar proposta, convidar colaboradores e respeitar aceitação. |
| EXT-07 | Descoberta global | Resultados respeitam permissões e não indexam mensagens privadas. |
| EXT-08 | Tradução textual bidirecional | Traduzir textos de terceiros PT/EN sem substituir o original; informar falhas e solicitar consentimento antes do serviço externo. |

## Evidências e limites

Os scripts `complete-smoke.py` e `complete-flows.py` exercitam rotas, matrícula, Buddy, comunidades, presença em eventos, perguntas, monitoria e filtros. Usam armazenamento simulado no navegador. As capturas estão na pasta `prototipo/capturas-versao-completa`. A implantação real, autenticação, tradução de produção, sincronização entre dispositivos, segurança no servidor, auditoria de acessibilidade e homologação com usuários permanecem pendentes. Não houve integração com sistemas institucionais. Não há notas, faltas ou avaliação acadêmica. Não declarar que as extensões foram validadas com usuários reais.
