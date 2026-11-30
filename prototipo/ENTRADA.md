# Experiência de entrada — etapa 02

Base: Etapa 01 Final. Mantidos o modelo de dados local, as contas de demonstração e os módulos autenticados. A entrada pública e autenticação foram isoladas em `styles/pages/entry.css` e `scripts/pages/entry.js`.

## Revisão por bloco

| Bloco | Implementação e revisão |
|---|---|
| Página pública | Layout editorial, fotografia ilustrativa, caminhos por perfil, conteúdo público derivado do estado da aplicação. A revisão identificou apenas um post público e ausência de eventos explicitamente públicos; adicionados dois posts e dois eventos fictícios, sem expor registros privados. |
| Navegação | Acesso sem conta a cursos, perguntas, campus, catálogo de Fortaleza, eventos e publicações. O caminho do futuro estudante prioriza exploração de cursos. |
| Autenticação | Formulários próprios, rótulos, opção de senha visível, erros inline, recuperação e conta de exemplo separada. O tema e idioma estão disponíveis antes do login. |
| Cadastro | Nome fictício, e-mail `.demo`, código de acesso e consentimento sobre o ambiente local. Não são coletados documentos ou data de nascimento reais. |
| Vínculo | Confirmação de e-mail não concede permissões acadêmicas. Atribuição acadêmica simulada é separada. Candidato docente permanece visitante até autorização administrativa. |
| Personalização | Interesses, idiomas, biografia e foto opcionais; pular é permitido. O fluxo de chegada muda conforme o perfil. |
| Contexto | Retorno após login por rota permitida, incluindo perfil, evento, local e publicação; verificações da aplicação continuam válidas. |
| Qualidade | Testes em Chromium com Playwright; armazenamento em memória por restrições do ambiente. Rotas públicas e 14 áreas autenticadas testadas, cadastro local, visitante, intercambista, docente, recuperação, upload de foto, idioma, tema e larguras 320–1440. Não houve erros JS nos fluxos concluídos. |

## Recursos visuais

`assets/entry-community.webp`: imagem original gerada para representar convivência de estudantes fictícios, não representa pessoas ou instalações reais da Unifor. Otimizada para WebP. Os cartões de locais continuam com ilustrações existentes. Foram localizadas fotos licenciadas (Wikimedia Commons: UNIFOR 01.jpg e Beira-Mar de Fortaleza (01).jpg, Joelkaula, CC BY-SA 4.0), mas o ambiente impediu o download; não foram incorporadas. O aprofundamento do catálogo está reservado às etapas 09 e 10.

## Limites

Não é autenticação segura: código fixo e dados no navegador, sem e-mail enviado, validação real de matrícula, backend ou proteção real de menores. Não use informações pessoais. A tradução dos textos fixos novos é bilíngue, mas conteúdo livre e parte do catálogo legado podem continuar no idioma de origem. Ainda não foi realizada auditoria WCAG/axe/Lighthouse integral, teste em aparelho físico, nem publicação no GitHub Pages. A persistência foi verificada no armazenamento simulado, não após recarga de uma origem HTTP real, bloqueada pelo ambiente de teste. A etapa 03 tratará o feed.

## Refinamento final da etapa 02
- Hero mais compacto, exemplos visuais de turma e idiomas, cabeçalho público móvel expansível.
- Seletor de contas em grade, formulário de login mais amplo, interesses em mosaico, biografia multilinha e prévia de avatar com remoção.
- Saída antecipada do onboarding para explorar como visitante; verificação acadêmica fictícia exige @unifor.demo.
- Destino de autenticação guardado no armazenamento local; preservação de textarea e foto em memória durante mudanças de interface.
- Filtro público de perguntas exclui registros marcados como privados, de campus ou não públicos e autores indisponíveis. Registros legados sem marcação continuam tratados como perguntas públicas.
- Testes entry-smoke.py e entry-roles.py passaram no Chromium com armazenamento simulado antes dos últimos ajustes menores de limpeza de rascunho e indicação de página atual.
- Limites: não há backend, e-mail real, segurança de produção, validação de idade, fotografias licenciadas de locais incorporadas ou auditoria completa WCAG. Não foi verificada a persistência após recarga real; recomendações iniciais são sugestões simples, não ranking personalizado. As páginas legadas e seus idiomas continuam sendo refinados nas etapas posteriores.
