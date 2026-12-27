# Technical scope and evidence

Source: [official system description report](https://crowdsourcing.cisco.com/lrac-challenge/2026/assets/files/proceedings/track2/lrac2_track2_10_juan1orozco_system_report.pdf), December 2026 (pp. 138–143). See sections 1–5 for experimental methods and caveats.

## System scope

| Item | Reported value |
|---|---:|
| Parameters | 1,478,626 |
| Adapted parameters (within total) | 81,586 |
| Frame hop | 10 ms |
| Index payload rates | 1, 6, 12, 24 kb/s |
| Structural delay, challenge convention | 30 ms |
| Analytical persistent memory traffic | 334.2932 MB/s |

The architecture reuses the pretrained baseline; the adaptation is not a new end-to-end codec architecture. The 32 kb/s cap uses the 24 kb/s index payload. The rates exclude physical framing and signaling; the delay excludes execution and network transport. Memory traffic is an analytical estimate, not a hardware bandwidth measurement.

## Evaluation discipline

- The report documents bounded-state inference, exact PCM parity in specific regression tests and independent-process checks on one CPU host.
- Development objective metrics were mixed; they do not demonstrate improved perceived audio quality.
- The published rank and final score belong to the organizers’ evaluation. The final score includes the Track 2 bandwidth penalty.
- The report explicitly discusses incomplete independent source-byte verification, cross-session drift, and CPU execution slower than real time in the prototype.

## Public reproducibility boundary

The included checker validates transcription arithmetic only. A full independent codec reproduction requires reviewing the original code, exact upstream version and licenses, checkpoint rights, dataset terms, environment, and evaluation access. Those materials are not part of this initial public release.

## References

- [Challenge results and official CSV link](https://crowdsourcing.cisco.com/lrac-challenge/2026/results)
- [Challenge rules](https://crowdsourcing.cisco.com/lrac-challenge/2026/rules)
- [Official system description report](https://crowdsourcing.cisco.com/lrac-challenge/2026/assets/files/proceedings/track2/lrac2_track2_10_juan1orozco_system_report.pdf)
