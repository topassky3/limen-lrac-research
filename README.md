# LIMEN-LRAC

**Independent research in low-resource neural speech coding**  
Juan Felipe Orozco Cortés · Telecommunications engineer · Colombia

**Cisco LRAC 2.0 (2026), Track 2 — Memory-Efficient Transparency Codecs**

## Official challenge outcome

| Metric | LIMEN-LRAC | Official baseline |
|---|---:|---:|
| Track 2 rank (published table) | **10th** | 11th |
| Final score | **66.01** | 65.45 |
| Score difference | **+0.56 points** | — |

[Official results and evaluation context](https://crowdsourcing.cisco.com/lrac-challenge/2026/results) · [Official system description report, pp. 138–143](https://crowdsourcing.cisco.com/lrac-challenge/2026/assets/files/proceedings/track2/lrac2_track2_10_juan1orozco_system_report.pdf)

The team identifier is `juan1orozco`. The quoted numbers are the final challenge scores, not a standalone speech quality metric or a statistically significant improvement claim. The system report is a technical report in the organizers’ collection; this repository does not claim an IEEE peer-reviewed paper, a prize, or an invitation to ICASSP.

## Research contribution

LIMEN-LRAC investigates conservative adaptation of the Cisco VoCodec Track 2 baseline while maintaining its neural architecture. Only the decoder's existing output projection was trained; the implementation also explores bounded incremental inference and repeatable regression testing.

```mermaid
flowchart LR
 A["PCM audio (24 kHz mono)"] --> B["Causal encoder"]
 B --> C["RVQ index payload"]
 C --> D["Stateful decoder"]
 D --> E["Adapted output projection"]
 E --> F["Reconstructed PCM"]
```

See [technical notes](RESEARCH.md) for the operating assumptions, experimental scope and limitations.

## Reproducibility

This public portfolio contains the documented outcome, source references, citation metadata and a small audit of the published score comparison:

```sh
python3 verify_results.py
```

The script recomputes the numerical difference using the two transcribed published rows in [results.csv](results.csv). It does **not** run the codec or reproduce the organizers' listening evaluation. Model checkpoints, evaluation audio, private records and research code have not been released here. See [scope and limitations](RESEARCH.md).

## Citation

Juan Felipe Orozco Cortés, *LIMEN-LRAC: Output-Projection Adaptation and Reproducible Incremental Inference for Low-Resource Speech Coding*. In LRAC Challenge Organizing Committee, *LRAC 2.0 Challenge – System Description Reports*, December 2026, pp. 138–143.

Use the citation metadata in [CITATION.cff](CITATION.cff) or cite the official report directly.

## Attribution and rights

Independent individual research entry, not an official Cisco repository. Upstream models, datasets and organizer publications retain their own terms. The official report is linked rather than redistributed. No open-source license for the codec is declared by this portfolio.

---

**En español:** LIMEN-LRAC obtuvo el décimo lugar en Track 2, con 66,01 puntos frente a 65,45 de la línea base. Esta página reúne el resultado oficial, la referencia del informe y los límites de reproducibilidad de la investigación independiente.
