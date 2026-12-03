# Revisão de acessibilidade — 03/12/2026

Escopo: índice de relatórios e Labs 1–6 do [Google Sites](https://sites.google.com/view/relatrio-1-csm/relat%C3%B3rios). Revisão parcial, sem declaração de conformidade integral WCAG.

## Verificações realizadas

| Verificação | Resultado e limite |
|---|---|
| Idioma e título | Índice e seis relatórios com `pt-BR`, títulos distintos e um H1 por página. |
| Imagens de conteúdo | Adicionada descrição à tabela de ensaios do Lab 1. Corrigidas as descrições BMP/PPM do xadrez e removidos comentários de edição das tabelas do Lab 2. Figuras dos Labs 5 e 6 com descrições; resultados discutidos em texto. |
| Teclado | Tab percorreu controles/links. Enter no atalho de navegação transferiu foco para NAV; no atalho de conteúdo, para a região principal. Abertura de links externos em nova aba não validada por esse teste. |
| Tela pequena | Prévia Telefone do Google Sites: largura interna de 351 px e scrollWidth de 351 px nos seis Labs. Sem transbordamento horizontal da página. Não certifica o conteúdo interno de todas as incorporações. |
| Contraste textual amostrado | Mínimo calculado 8,98:1 em textos/links escuros sobre branco. Foram amostrados 29 elementos no índice e 237, 136, 57, 87, 147 e 102 nos Labs 1–6. Excluídos cabeçalhos sobre imagem, gráficos rasterizados e players. Não é medição universal de contraste. |
| Organização | Índice com links nomeados para os seis Labs e repositórios. Cada Lab 1–5 tem pacote específico; Lab 6 tem repositório próprio. |
| WAVE online | Executado no endereço do índice; Google Sites recusou o carregamento no iframe da ferramenta. Não foi produzido relatório automático válido. Não se atribui pontuação nem aprovação WAVE. |

## Limitações ainda existentes

- Legendas sincronizadas, transcrições integrais e audiodescrição dos vídeos não foram validadas em conjunto. O texto técnico não substitui esses recursos.
- O teste histórico com NVDA descrito pelo grupo no Lab 1 não foi repetido nesta revisão.
- Os três ícones de produto Drive no Lab 2 não possuem `alt`; os rótulos adjacentes identificam os materiais. São controles gerados pela plataforma, não figuras do experimento.
- Incorporações do Lab 4 têm título genérico da plataforma. As seções adjacentes identificam as tabelas; os dados conferidos de imagem estão também em CSV no pacote.
- A pasta de áudio do Lab 4 retornou 404 na integração do Drive. Não foram recalculadas as notas individuais de áudio nem comprovada a composição dos participantes.
- A pasta de originais do Lab 3 é compartilhada, mas a integração não forneceu permissões suficientes para confirmar acesso anônimo.
- Pastas LAB1, LAB2 e Lab4_CSM já apresentavam permissão `anyone: writer`; esta revisão não alterou essas permissões. Para distribuição de resultados finais, revisar se a edição pública é realmente desejada.
- A pasta de versões do Lab 5 foi liberada como `anyone: reader` após autorização explícita do proprietário.

## Referências de método

- [W3C WAI — Easy Checks](https://www.w3.org/WAI/test-evaluate/preliminary/): verificações iniciais não substituem avaliação abrangente.
- [WAVE](https://wave.webaim.org/): ferramenta acionada, com bloqueio de incorporação registrado acima.

## Limites acadêmicos

O trabalho editorial não cria gravações ausentes, respostas de ouvintes, presença em aula ou comprovantes de extensão. O Lab 3 registra a divergência sobre a participação presencial de João; o Lab 4 distingue N=5 observações consolidadas de número de pessoas distintas. O Lab 6 mantém explícitas as mídias e evidências não fornecidas.
