# Boltz-2 and High-PepBinder on present Turing hardware

Status: **documentary feasibility clarification; no model execution or adoption**,
2026-11-10. Parent: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
This supplements the [destination comparison](complex_prediction_infrastructure_review_2026_11_10.md)
after the investigator asks whether the RTX 2080 Ti can already support Boltz-2
or a peptide-binder model. The earlier preference to postpone Boltz-2 until a
5070 Ti was too restrictive: it was a prioritization, not evidence of impossibility.
Original receiving receipts remain unchanged.

## Boltz-2: present-hardware feasibility remains open

The inspected upstream source remains
`jwohlwend/boltz@b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc`.
Its [official prediction guide](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/docs/prediction.md)
explicitly documents `--no_kernels` for older NVIDIA GPUs, avoiding the optional
cuEquivariance kernels. This is positive evidence for investigating old-GPU
execution, not a measured 2080 Ti/11 GiB profile.

The [CLI source](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/src/boltz/main.py)
still selects `bf16-mixed` for Boltz-2. `--no_kernels` does not select FP32.
Turing lacks native BF16, but that fact alone does not establish failure of
every framework/fallback route. Receive the exact Torch/Lightning execution
path before deciding compatibility. If a separate FP32 profile is needed,
review/pin it and its numerical results; do not silently edit the accepted
provider or assume FP16 is an interchangeable substitute. Reduced-precision
and FP32 paths can differ in speed, memory and numerical behaviour.

**Disposition:** include Boltz-2 as a conditional present-Turing feasibility
candidate. A received 5070 Ti could offer a better precision/memory profile,
but is not a proven prerequisite for a small case. The observed 85+13-group
1YCR view is a reasonable technical size to investigate; padding, MSA depth,
compilation and activations still prevent any guarantee of fit. No local
Boltz-2 RAM/VRAM/runtime has been measured. Three GPUs remain three separate
11 GiB devices.

Propose a separately reviewed one-device technical admission, one fixed input,
one seed, batch one and one diffusion sample, with exact recycling/step counts,
kernel/precision policy, mapped chemistry, MSA/template provenance and limits.
Preserve all failures and native outputs; do not enable an affinity endpoint.
The earlier proposed GPU/RAM envelopes require explicit admission and may be
too small. This clarification does not commission the run or a provider patch.

## High-PepBinder: likely identity of the remembered model

[High-PepBinder, Mao et al., JCIM 2026](https://doi.org/10.1021/acs.jcim.6c00253)
is a target-sequence-conditioned latent-diffusion **peptide sequence generator**.
It is not a fixed-sequence complex predictor. It uses protein-language-model
encoders and an affinity classifier, with separate structural/physical screening.
The received abstract reports predicted-complex/interface and screening results;
experimental binding validation and independent MDM2 performance were not
received in this follow-up. `affinity_pred` is a classifier output, not a measured
Kd or a qualified quantitative peptide-affinity observable.

The [official repository](https://github.com/mqyii/High-PepBinder/tree/7d0a22d4d0da8816e925af5be4f87dfefadebab5)
was inspected at `7d0a22d4d0da8816e925af5be4f87dfefadebab5`:

| Contract / resource | Observation and implication |
| --- | --- |
| Inputs / outputs | Target sequence → generated peptide sequences and `affinity_pred`; pose prediction/evaluation is a separate operation |
| Tested stack | README reports Python 3.12 and Torch 2.7.1/CUDA 12.6; isolate from the routine Python 3.14 environment |
| GPU operations | Examined encoder uses PyTorch scaled-dot-product attention; inspected inference code does not establish a mandatory native-BF16 requirement. This makes Turing worth investigating, not qualified |
| Weights | [Zenodo metadata](https://zenodo.org/records/18282817) lists `pepldm_step=882-val_loss=0.51.ckpt`, **5,686,846,982 bytes**, CC-BY-4.0. Only 3,660 bytes of JSON metadata were retrieved; no checkpoint was downloaded or deserialized |
| Code / dependencies | MIT code. `pyproject.toml` also requests trifast/cuEquivariance packages; receive actual inference/import requirements and compatible builds rather than assuming all declared packages are optional or Turing-compatible |
| RAM / VRAM / runtime | No verified 2080 Ti/11 GiB measurements or minimum footprint received. Checkpoint disk size is not peak VRAM. Dual ESMC encoders, diffusion, attention, loading and scoring add memory; source defaults are not proof of actual checkpoint hyperparameters |
| Published command | [CLI](https://github.com/mqyii/High-PepBinder/blob/7d0a22d4d0da8816e925af5be4f87dfefadebab5/src/pepldm/main.py) hardcodes 1,000 diffusion steps, 1,000 samples per attempt, 3,000 desired unique sequences and up to twenty attempts. It exposes no CLI options for these caps; it is not a one-sample smoke test |
| Bounded receiving option | The underlying pipeline exposes sample/retry controls. A future owner-reviewed candidate could use one target, one sample, one attempt and an explicit diffusion budget, keeping empty/filtered results. Do not implement or run it under documentary authority |
| Reproducibility / data | Existing [issue #1](https://github.com/mqyii/High-PepBinder/issues/1) reports missing training entry points/processed data. Source inspection also finds generation, not a delivered training CLI. This does not prove inference fails; it limits training/data reproducibility and exposure review. PepPBA/data and encoder-asset terms need separate receiving |

**Disposition:** a plausible small-batch generator candidate for current-hardware
feasibility review, with actual memory, dependency/packaging, checkpoint loading
and scientific acceptance still unresolved. Do not launch its published command
as an unbounded first experiment. Generating new target-conditioned peptides is
scientifically separate from receiving a known-pair pose operation.

The subsequent [requested binder-model shortlist](binder_model_shortlist_2026_11_10.md) assesses the investigator's
additional named tools, including original BindCraft versus BC2, original
RFdiffusion versus RFD2/RFD3, and antibody-specific methods.

## Recommendation and authority

Do not exclude AI methods because the installed devices are Turing. Keep
Boltz-2 alongside AF2-Multimer as current-hardware **conditional pose candidates**;
keep High-PepBinder alongside the other **separate generator candidates**.
The latter does not replace Boltz-2, and running both would be a new compound
generation/structure/selection experiment requiring its own reviewed contract.

The next authorized action remains documentary provider/recipe and bounded-pilot
resolution. No install, weights/PCA/pickle load, model, GPU computation, scientific
campaign, external issue/comment/contact or commit/push occurred. MolSysMT owns
molecular preparation, DockingMT the complex-prediction provider, and PeptideMT
the scientific question, generation/selection orchestration and interpretation.
