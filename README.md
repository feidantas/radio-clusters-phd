[README.md](https://github.com/user-attachments/files/35629389/README.md)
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
| [`ami/`](ami) | Redução de dados do **Arcminute Microkelvin Imager** (arranjos LA e SA): carga, flagging, calibração, self-cal, imageamento, subtração de fontes pontuais com PyBDSM, ruído térmico e estimativa de massa via efeito **Sunyaev–Zel'dovich**. Inclui geração de scripts para o AIPS. |
| [`evla-casa/`](evla-casa) | Scripts para o **CASA**: flagging, modelagem e extração de modelos de céu, subtração de fontes no plano uv, self-calibration e listas de componentes para os dados EVLA. |
| [`a222-a223/catalogue/`](a222-a223/catalogue) | Catálogo de fontes do campo A222/A223: **contagens diferenciais de fontes**, completeza, comparação com o NVSS, offsets de posição, redshifts, potência rádio e imagens com APLpy. |
| [`a222-a223/rm-synthesis/`](a222-a223/rm-synthesis) | **Síntese de rotação de Faraday**: RMSF, busca de picos no espectro de Faraday, espectros completos, ajuste QU e mapas do RM synthesis. |
| [`a222-a223/diffuse-emission/`](a222-a223/diffuse-emission) | Emissão difusa no sistema A222/A223: imagens multi-frequência (EVLA, DSS, raio-X), fontes × redshift e correlações potência rádio × luminosidade X. |
| [`radio-halos/`](radio-halos) | Relações de escala de **halos rádio** (potência rádio × temperatura e × luminosidade X). |
| [`cluster-magnetic-field/`](cluster-magnetic-field) | Modelo do **campo magnético do aglomerado** a partir de perfis de densidade (B₀, n₀…). |
| [`fitting/`](fitting) | Ajustes e gráficos: índice espectral do **3C196**, rotação de Faraday, população de fontes rádio e correlações com raio-X. |
| [`flux-plots/`](flux-plots) | Perfis de densidade de fluxo ao longo de segmentos da imagem e ajustes gaussianos. |

---

## Como usar

- **Python 3.** Todos os scripts e notebooks foram convertidos para Python 3 (todos compilam em Python 3; os que não dependem de dados externos foram executados com NumPy 2, SciPy e Matplotlib atuais). Cada arquivo começa com um cabeçalho que diz o que ele faz e como rodar.
- **Scripts do CASA.** Os que usam tarefas do CASA (`gaincal`, `applycal`, `clean`, `ft`, `uvsub`...) rodam **dentro do CASA**: `casa -c script.py`. Eles funcionam no CASA 5 (Python 2) e no CASA 6 (Python 3), com uma ressalva: o CASA 6 removeu a tarefa `clean`, então nele essas chamadas precisam virar `tclean`.
- **Variáveis de ambiente** (no lugar dos caminhos fixos das máquinas de Manchester):
  - `MYTASKS`: caminho do `mytasks.py` com as tarefas auxiliares do grupo (`fixscan`, `setjy_ami`, `gencal_rain`), usado pela pipeline do AMI;
  - `AMI_DATA`: pasta com os arquivos `.idi` brutos do AMI;
  - `AIPS_SCRIPTS`: pasta com os arquivos RUN do AIPS.
- **Dados não incluídos.** Os scripts esperam arquivos FITS, measurement sets e tabelas de texto que não fazem parte do repositório. Os dados do VLA são públicos no [NRAO Data Archive](https://data.nrao.edu).
- **Dependências principais:** `numpy`, `scipy`, `matplotlib`, `astropy`, `aplpy`, `pyparsing`, `python-casacore`, o CASA, o **AIPS** e o **PyBDSF** (`bdsf`, sucessor do PyBDSM).

## O que mudou em relação ao código original

O código foi escrito entre 2014 e 2018. Em 2026 ele foi revisado:

- conversão de Python 2 para Python 3 (`print`, `execfile`, `raw_input` etc.);
- troca de APIs removidas: `pyfits` → `astropy.io.fits`, `scipy.misc.factorial` → `scipy.special.factorial`, `hist(normed=…)` → `hist(density=…)`, `np.float` → `float`, argumentos obsoletos de `savefig`;
- caminhos absolutos trocados por variáveis;
- formatação padronizada com o `black`;
- cabeçalho explicativo em cada script e notebook;
- correção de erros que impediam a execução: indentação quebrada, vírgulas e aspas faltando, parâmetros com nomes trocados (`gainfield`/`interp`), variáveis com nome errado, `True`/`False` escritos como `T`/`F`, linhas coladas por engano;
- o `FluxCalculator_nosources.py` agora lê fontes e posições direto da lista de componentes, em vez de exigir a digitação de 20 fontes à mão, e calcula a distância angular corretamente (com o fator cos δ);
- as chamadas ao PyBDSM interativo (`inp`/`go`) viraram chamadas à API do PyBDSF.

A lógica científica (modelos, ajustes, parâmetros físicos) foi mantida.

## Licença e citação

O código é disponibilizado sob a [licença MIT](LICENSE). Se ele for útil no seu trabalho, cite a tese acima.

## Conteúdo relacionado

Explico os conceitos por trás deste trabalho (interferometria, rotação de Faraday, aglomerados de galáxias) no meu canal **Prof. Fernando [Física]**: [youtube.com/@feidantas](https://www.youtube.com/@feidantas).
