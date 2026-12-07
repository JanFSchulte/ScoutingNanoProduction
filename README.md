# ScoutingNanoProduction

Production of the scouting NanoAOD for the scouting VVV analysis: the official Run-3 scouting NanoAOD
(`customiseScoutingNano`) plus the derived collections of PhysicsTools/PatFromScouting
(`customiseScoutingNanoDerived`: reclustered AK4/AK8 jets with the scouting UParT taggers, CHS and, with the
`scoutingPuppi` branch, PUPPI jets and PUPPI MET), slimmed for the analysis with
`vvvScoutingNanoCustomisations.customiseScoutingNanoSlim`.

## Installation

```
cmsrel CMSSW_17_1_0_pre1
cd CMSSW_17_1_0_pre1/src
cmsenv
git cms-init
git cms-merge-topic JanFSchulte:scoutingPuppi
scram b -j 8

git clone -b derivedScoutingv3 https://github.com/JanFSchulte/ScoutingNanoProduction.git
mkdir -p RecoBTag/CombinedScouting/data
cp ScoutingNanoProduction/model*.onnx RecoBTag/CombinedScouting/data/
```

`JanFSchulte:scoutingPuppi` contains the scouting UParT and derived collections (`JanFSchulte:derivedScoutingv3`)
with scouting PUPPI on top. Without PUPPI jets and MET, merge `JanFSchulte:derivedScoutingv3` instead; the
configurations work with both.

The UParT models (`model_v3.onnx`, `model_upartv2.onnx` for the TT4Q scores, `model_tautagging.onnx` for the CHS
jets) are not in a cms-data package yet. Copy them as real files: CRAB does not ship a symlinked
`RecoBTag/CombinedScouting/data` directory.

## Usage

- `scoutingnano_mc_standalone2.py`, `scoutingnano_data_standalone2.py`: MC and data configurations;
  `scoutingnano_data_standalone_sonic.py` runs the UParT inference through SONIC.
- `vvvScoutingNanoCustomisations.py`: `customiseScoutingNanoSlim`, which drops the official scouting NanoAOD
  content the analysis does not use (photons, online PF jets, the ParticleNet AK4 reclustered jets and AK8
  ParticleNet scores, NoVtx muons, L1 objects, muon track covariances). The configurations import it from the
  directory they are in.
- `submit_scoutingNano.py`: configures which samples to process and the processing and publication of the
  ScoutingNano with CRAB.
