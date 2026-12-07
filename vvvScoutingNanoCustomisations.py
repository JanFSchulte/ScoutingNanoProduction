"""Customisations of the scouting NanoAOD for the scouting VVV analysis, applied by the scoutingnano_*
configurations of this repository after the CMSSW ones (customiseScoutingNano, customiseScoutingNanoDerived).
cmsRun and the CRAB client both find this module next to the configuration."""


def customiseScoutingNanoSlim(process):
    """Drop official scouting NanoAOD content not used by the scouting VVV analysis: photons, online
    PF jets, the AK4 reclustered jets with ParticleNet, the AK8 ParticleNet scores and mass regression,
    NoVtx muons, L1 objects and the muon track covariances."""
    removals = (
        ("scoutingNanoTaskCommon", ("scoutingPhotonTable", "scoutingPFJetTable", "scoutingPFJetReclusterTask")),
        ("scoutingNanoTaskMC", ("scoutingPFJetReclusterMatchGenExtensionTask",)),
        ("scoutingMuonTableTask", ("scoutingMuonNoVtxTable",)),
        ("scoutingMuonDisplacedVertexTableTask", ("scoutingMuonNoVtxDisplacedVertexTable",)),
        ("scoutingTriggerTask", ("l1MuScoutingTable", "l1EGScoutingTable", "l1TauScoutingTable", "l1JetScoutingTable", "l1EtSumScoutingTable")),
        ("scoutingFatPFJetReclusterTask", ("scoutingFatPFJetReclusterParticleNetJetTagInfos",
                                           "scoutingFatPFJetReclusterParticleNetJetTags",
                                           "scoutingFatPFJetReclusterParticleNetMassRegressionJetTags")),
    )
    for taskLabel, labels in removals:
        task = getattr(process, taskLabel)
        for label in labels:
            task.remove(getattr(process, label))

    fatJetVars = process.scoutingFatPFJetReclusterTable.externalVariables
    for name in ("particleNet_prob_QCD", "particleNet_prob_Hbb", "particleNet_prob_Hcc", "particleNet_prob_Hqq", "particleNet_mass"):
        delattr(fatJetVars, name)

    covariances = ("trk_qoverp_lambda_cov", "trk_qoverp_phi_cov", "trk_qoverp_dxy_cov", "trk_qoverp_dsz_cov", "trk_lambda_phi_cov",
                   "trk_lambda_dxy_cov", "trk_lambda_dsz_cov", "trk_phi_dxy_cov", "trk_phi_dsz_cov", "trk_dxy_dsz_cov")
    for tableLabel in ("scoutingMuonTable", "scoutingMuonVtxTable", "scoutingMuonNoVtxTable"):
        if hasattr(process, tableLabel):
            variables = getattr(process, tableLabel).variables
            for name in covariances:
                if hasattr(variables, name):
                    delattr(variables, name)
    return process
