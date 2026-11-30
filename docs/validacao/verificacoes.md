# Registro de verificações — UniShare

<p align="center"><img src="../assets/logo-unishare.png" alt="UniShare" width="360"></p>

**Grupo 5 · Sprint 3 · 30/11/2026**

## Registro da primeira versão navegável

| Verificação | Resultado | Limite |
| --- | --- | --- |
| Catálogo, RF, SRS, backlog, IDs de atores/RN/RNF e associações PlantUML | Script de verificação executado com sucesso | Não comprova a semântica integral ou compilação PlantUML |
| Referências Markdown locais | Caminhos conferidos pelo script e revisão de referências HTML/Markdown (882 referências locais) | Não verifica disponibilidade externa nem publicação GitHub |
| Tradução no feed e mudança de idioma | Teste de interação em Chromium aprovado | Tradução de exemplo, sem serviço externo |
| Criação de grupo | Formulário preenchido e confirmação visual verificada | Estado temporário em memória |
| Pedido e aprovação de turma | Troca de papel e acesso após aprovação verificados | Sem autenticação ou controle de acesso real |
| Envio de mensagem | Mensagem demonstrativa exibida | Sem servidor ou destinatário real |
| Formulário em tela de 390 px | Sem rolagem horizontal no teste | Não equivale à homologação responsiva completa |

Os testes de interface foram realizados com o HTML, CSS, JS e logomarca incorporados em uma página local de teste Chromium devido à restrição de abertura de arquivos no ambiente. Não foram testados GitHub Pages, Firefox ou Edge. As capturas correspondem à interface demonstrativa. 

Para repetir a conferência documental: `python gestao/verificar-repositorio.py` na raiz do repositório. Para reprodução manual dos fluxos, consultar [protótipo](../../prototipo/README.md).

## Revisão ampliada do protótipo

| Fluxo testado | Resultado no ambiente de teste |
| --- | --- |
| Acesso com conta de teste, registro e confirmação fictícia | Entrada e transição entre telas verificadas |
| Publicações, reações, comentários, tradução de exemplo e favoritos | Alterações renderizadas e registradas no estado local |
| Guia Local, busca por categoria, gastronomia, comparação de bairros, compartilhamento e recomendações | Listas, detalhes, filtros e ações demonstrativas verificados |
| Jornada e itens salvos | Estado serializado para armazenamento local |
| Solicitação de conexão e envio de mensagem | Transições e conteúdo verificados |
| Grupo restrito, pedido e aprovação por conta responsável | Fluxo entre contas de teste verificado |
| Solicitação de turma e aprovação docente, criação de turma e evento | Fluxos entre contas de teste verificados |
| Edição de perfil, seleção de inglês, denúncia, autorização docente e catálogo | Fluxos testados |
| Layout móvel em 390 px | Guia Local verificado sem rolagem horizontal |

A revisão foi executada em Chromium com os arquivos HTML, CSS, JS e imagens incorporados em uma página de teste, devido ao bloqueio de navegação por arquivo/URL neste ambiente. O armazenamento foi simulado para conferir a serialização e o comportamento do estado, não a persistência real entre sessões no GitHub Pages. Não houve teste de integração com serviços externos, homologação com usuários reais nem verificação de segurança de produção. As capturas foram obtidas da aplicação em execução.

Ver [cobertura e limites](cobertura-prototipo.md) e [instruções de demonstração](../../prototipo/README.md).
