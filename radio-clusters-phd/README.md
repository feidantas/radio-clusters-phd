# Radio Clusters PhD: scripts de análise

Scripts em Python e notebooks Jupyter que usei no meu doutorado no **Jodrell Bank Centre for Astrophysics (University of Manchester)**, defendido em 2018:

> **Unifying the Radio Spectrum to Map the Magnetic Universe**
> Fernando E. Dantas dos Santos, PhD Thesis, University of Manchester, 2018.

O trabalho estuda **campos magnéticos em aglomerados de galáxias** combinando observações rádio em várias frequências: interferometria com o **VLA/EVLA** e o **AMI**, síntese de **rotação de Faraday** (RM synthesis), emissão difusa (halos e relíquias) e o efeito **Sunyaev–Zel'dovich**. O alvo principal é o sistema duplo **Abell 222 / Abell 223**.

*English: analysis scripts and notebooks from my PhD on magnetic fields in galaxy clusters (EVLA/AMI interferometry, Faraday rotation measure synthesis, diffuse radio emission, SZ effect), with Abell 222/223 as the main target. Historical research code (Python 2.7 / CASA 4.x era), published for reference and teaching.*

---

## Estrutura

| Pasta | O que tem |
|---|---|
| [`evla-casa/`](evla-casa) | Scripts para o **CASA**: flagging, modelagem e extração de modelos de céu, subtração de fontes no plano uv, self-calibration e listas de componentes para os dados EVLA. |
| [`a222-a223/catalogue/`](a222-a223/catalogue) | Catálogo de fontes do campo A222/A223: **contagens diferenciais de fontes**, completeza, comparação com o NVSS, offsets de posição, redshifts, potência rádio e imagens com APLpy. |
| [`a222-a223/rm-synthesis/`](a222-a223/rm-synthesis) | **Síntese de rotação de Faraday**: RMSF, busca de picos no espectro de Faraday, espectros completos, ajuste QU e mapas do RM synthesis. |
| [`a222-a223/diffuse-emission/`](a222-a223/diffuse-emission) | Emissão difusa no sistema A222/A223: imagens multi-frequência (EVLA, DSS, raio-X), fontes × redshift e correlações potência rádio × luminosidade X. |
| [`radio-halos/`](radio-halos) | Relações de escala de **halos rádio** (potência rádio × temperatura e × luminosidade X). |
| [`cluster-magnetic-field/`](cluster-magnetic-field) | Modelo do **campo magnético do aglomerado** a partir de perfis de densidade (B₀, n₀…). |
| [`fitting/`](fitting) | Ajustes e gráficos: índice espectral do **3C196**, rotação de Faraday, população de fontes rádio e correlações com raio-X. |
| [`flux-plots/`](flux-plots) | Perfis de densidade de fluxo ao longo de segmentos da imagem e ajustes gaussianos. |

---

## Observações importantes

- **Código histórico.** Escrito entre 2014 e 2018, em geral para **Python 2.7** (`print` sem parênteses, `execfile`) e para rodar **dentro do CASA 4.x** (`casapy -c script.py`). Para rodar hoje em Python 3, é preciso adaptar.
- **Os dados não estão incluídos.** Os scripts esperam arquivos FITS, measurement sets e tabelas de texto que não fazem parte do repositório. Os dados do VLA são públicos no [NRAO Data Archive](https://data.nrao.edu).
- **Caminhos fixos.** Alguns arquivos têm caminhos absolutos das máquinas que eu usava (`/Users/...`, `/home/...`). Ajuste para o seu ambiente.
- **Dependências principais:** `numpy`, `scipy`, `matplotlib`, `astropy` (ou o antigo `pyfits`), `aplpy`, `pyparsing`, `pyrap` / `casacore` e o próprio CASA.

---

## Licença e citação

O código é disponibilizado sob a [licença MIT](LICENSE). Se ele for útil no seu trabalho, cite a tese acima.

## Conteúdo relacionado

Explico os conceitos por trás deste trabalho (interferometria, rotação de Faraday, aglomerados de galáxias) no meu canal **Prof. Fernando [Física]**: [youtube.com/@feidantas](https://www.youtube.com/@feidantas).
