# Registro de verificações — UniShare

<p align="center"><img src="../assets/logo-unishare.png" alt="UniShare" width="360"></p>

**Grupo 5 · Sprint 3 · 30/11/2026**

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
