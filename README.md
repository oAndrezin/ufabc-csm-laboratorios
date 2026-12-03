# Laboratórios de Codificação de Sinais Multimídia — UFABC

Grupo 2 · 2026.3

[Índice dos relatórios](https://sites.google.com/view/relatrio-1-csm/relat%C3%B3rios)

Códigos, resultados e instruções para conferir os experimentos. Cada ZIP inclui README e dependências. Os originais ficam nas pastas indicadas em cada pacote.

| Laboratório | Pacote e escopo |
|---|---|
| Lab 01 | [Baixar pacote](Lab01_pacote.zip) — Confirma PCM16 nos quatro WAVs, estatísticas por canal e igualdade integral BMP/PPM nas cinco cenas. Erro de quantização é teórico, sem referência analógica. |
| Lab 02 | [Baixar pacote](Lab02_pacote.zip) — Recalcula predição de primeira ordem dos dois áudios e Paeth inteiro/float32 de quatro imagens. A identidade algébrica das imagens não substitui um decodificador causal independente. Os resultados históricos FLAC/PNG do relatório não são reproduzidos por este script. |
| Lab 03 | [Baixar pacote](Lab03_pacote.zip) — Inspeciona quatro WAVs. O arquivo est4.wav tem apenas 0,092880 s. Nomes locais usam o identificador Drive para distinguir arquivos com nomes semelhantes. Estatísticas digitais não identificam sozinhas o microfone ou a posição de captação. |
| Lab 04 | [Baixar pacote](Lab04_pacote.zip) — Recalcula reduções de tamanho e associa a resposta A1 ao gabarito G4. Uma resposta por par não permite inferência populacional. Não há CSV individual de notas de áudio neste pacote. |
| Lab 05 | [Baixar pacote](Lab05_pacote.zip) — Preserva resultados, figuras e logs da análise de 17/11/2026. Os scripts adaptados usam entrada e saída configuráveis. Bitrates efetivos diferem apesar da meta nominal comum de 280 kbit/s: não é comparação em taxa efetiva igual. |
| Lab 06 | [Repositório de áudio espacial](https://github.com/oAndrezin/ufabc-csm-lab6-audio-espacial) |

As análises numéricas não substituem testes perceptivos, comprovação de participantes ou vídeos ausentes. Nenhuma nota de ouvinte foi criada. Os hashes permitem identificar os arquivos efetivamente analisados.

## Verificação dos Labs 1–4

```sh
python -m pip install -r requirements.txt
python verificar_labs.py --lab 1 --entrada originais --saida resultados
```

Para Lab 2, use o ZIP original como entrada. Para Lab 3, use a pasta dos WAVs. Para Lab 4, use os CSVs incluídos no pacote.
