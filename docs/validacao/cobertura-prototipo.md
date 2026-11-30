# Cobertura demonstrativa dos requisitos

## Cobertura adicional da versão completa

Consultar [registro das 18 etapas e extensões](../versao-completa.md). Os testes locais não equivalem a homologação, segurança real ou integração institucional.


<p align="center"><img src="../assets/logo-unishare.png" alt="UniShare" width="360"></p>

**Grupo 5 · Revisão ampliada do protótipo · 30/11/2026**

A interface navegável demonstra os comportamentos de produto. Não constitui implementação de produção nem comprovação de satisfação de requisitos não funcionais. Os requisitos formais permanecem no [SRS](../srs/SRS-UniShare-v2.0.md) e no [catálogo de RFs](../requisitos/requisitos-funcionais.md).

| RF | Representação na aplicação | Limite |
| --- | --- | --- |
| RF-01 | Cadastro e confirmação com código fictício | Sem e-mail real |
| RF-02 | Entrada em conta local com código de teste | Sem autenticação segura |
| RF-03 | Recuperação simulada com código fictício | Sem token real |
| RF-04 | Encerramento da sessão e tela de acesso | Controle local, não segurança de servidor |
| RF-05 | Perfil editável | Dados locais |
| RF-06 | Consulta de perfil de colega | Visibilidade simulada |
| RF-07 | Pedido de autorização docente | Decisão em conta de teste |
| RF-08 | Solicitação de encerramento | Registro demonstrativo |
| RF-09 | Pesquisa por nome, curso, interesse, país e idioma | Catálogo local |
| RF-10 | Pedidos, aceitação, recusa, cancelamento e remoção de conexão | Contas do mesmo navegador |
| RF-11 | Histórico e envio de mensagens entre conexões aceitas | Sem comunicação externa |
| RF-12 | Feed e filtro de conexões | Visibilidade simulada |
| RF-13 | Criar, editar e excluir publicações próprias | Dados locais |
| RF-14 | Reagir, comentar e salvar publicações | Dados locais |
| RF-15 | Criação, edição, encerramento e gestão de grupos | Permissões simuladas |
| RF-16 | Busca de grupos por tema ou interesse | Catálogo local |
| RF-17 | Entrada direta, pedido, saída e conteúdo condicionado | Permissões simuladas |
| RF-18 | Guia Local: categorias, lugares, detalhes, comparação de bairros e orientações | Sem disponibilidade, preços ou rotas em tempo real |
| RF-19 | Pesquisa e filtro de eventos e oportunidades | Eventos fictícios |
| RF-20 | Criação, edição e retirada de divulgação docente | Dados locais |
| RF-21 | Recomendações de referências por área e interesses | Seleção por regras simples, não motor real de recomendação |
| RF-22 | Criar, editar e encerrar turmas | Apenas agrupamento de pessoas |
| RF-23 | Consultar turmas e participantes conforme vínculo | Visibilidade simulada |
| RF-24 | Pedir ingresso e cancelar solicitação | Dados locais |
| RF-25 | Professor aprova, recusa e remove participantes | Permissões simuladas |
| RF-36 | Interface em português/inglês e preferência local | Conteúdos livres e alguns dados do catálogo mantêm o original |
| RF-37 | Tradução de exemplos de feed, mensagens e biografia | Textos livres e demais trechos requerem serviço externo |
| RF-38 | Suspender e restabelecer contas de teste | Sem autenticação segura |
| RF-39 | Autorizar ou recusar perfil docente | Sem verificação documental real |
| RF-40 | Administrar itens do Guia Local | Catálogo local |
| RF-41 | Manter áreas e referências para recomendações | Catálogo local |
| RF-42 | Denunciar publicação, usuário ou recomendação | Registro local |
| RF-43 | Consultar evidência denunciada e registrar decisão | Moderação demonstrativa |
| RF-44 | Bloquear, desfazer bloqueio e encerrar conexão | Comportamento local simulado |
| RF-45 | Registrar tratamento demonstrativo de solicitação de dados | Sem garantia de exclusão ou retenção real |

A jornada de adaptação, os favoritos do Guia Local e o compartilhamento de locais são extensões demonstrativas de experiência ligadas ao RF-18; não foram acrescentados novos identificadores formais nem alegada validação com usuários. A referência detalhada de interface está em [prototipo/README.md](../../prototipo/README.md).
