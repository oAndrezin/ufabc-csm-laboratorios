# Conferência dos slides com o relatório — 03/12/2026

Fonte: https://docs.google.com/presentation/d/1-3qa259Pwxx7yV0k5MFT6I9_3AYDQJRgWlTZARF8KWA/edit

Foram lidos os textos e as tabelas nativas dos dez slides. A conferência numérica usou os notebooks vinculados na própria apresentação: FOA (1Dt0rxvR7Cr8Aw1_HDLw74Zs1JxTRdWMF) e Surround (1zJAQC-_VoIPujwwvOwuyFFxFy5pQsPK4). Os slides não foram modificados.

| Slides | Conferência e ajuste |
|---|---|
| 1 | Identificação: Codificação de Sinais Multimídia, Laboratório 7, vídeos FOA e Surround. Nome da disciplina corrigido no relatório. |
| 2 | Mesmos trechos: FOA 60–70s, 300 quadros, 29,970 FPS; Surround 71–91s, 1.199 quadros, 59,940 FPS. Mesma referência CIF e GOP. |
| 3 | MAD, fluxo médio e p95 iguais aos notebooks: FOA 2,63 / 0,49 / 1,70; Surround 0,18 / 0,02 / 0,09. |
| 4–5 | Amostras dos primeiros quadros de cada tipo não comprovam pulsação temporal nem preferência humana. Essa limitação foi preservada. Não foi feita nova avaliação perceptiva. |
| 6 | Todos os tamanhos médios I/P/B conferidos e incluídos no relatório. |
| 7 | PSNRs e taxas efetivas dos dois vídeos conferidos. A tabela FOA foi completada com dados exatos, substituindo taxas arredondadas e campos anteriormente não disponíveis no registro em texto. |
| 8 | Todas as razões de compressão e PSNRs de quantização fixa coincidem. H.264 Main tem maior PSNR no Surround nesse modo; H.265 tem maior razão de compressão. |
| 9 | Tempos históricos FOA: 0,37 / 0,37 / 1,28 / 1,70 / 4,76s. H.265 é o maior nesse registro. Não misturar com os tempos zerados do notebook Surround. |
| 10 | H.265 tem PSNR médio 45,11 dB no FOA e 47,48 dB no Surround no ensaio de taxa-alvo. Conclusão mantida com ressalva sobre taxas efetivas. |

## FOA — meta nominal de 400 kbit/s

| Codec | PSNR médio (dB) | Taxa efetiva (kbit/s) |
|---|---:|---:|
| H.261 | 37,99 | 497,77 |
| H.263 | 40,32 | 512,31 |
| H.264 Baseline | 42,73 | 387,95 |
| H.264 Main | 44,02 | 381,95 |
| H.265 | 45,11 | 375,67 |

Os CSVs e imagens de FOA foram acrescentados à subpasta FOA, com seu notebook e o extrator. Os arquivos da raiz correspondem ao Surround. Não houve nova execução das codificações. O teste com oito convidados permanece pendente.

## Acessibilidade da página do Lab 7

Idioma pt-BR; um H1, dez H2 e sete H3; texto selecionável e links descritivos. Prévia de telefone: largura de conteúdo e largura total de 351px, sem transbordamento horizontal. Atalho de teclado para conteúdo principal transferiu o foco para o início do relatório. A apresentação foi liberada como leitor para qualquer pessoa com o link. Legendas e transcrição verificadas permanecem pendentes. Testes parciais, sem declaração de conformidade integral WCAG.
