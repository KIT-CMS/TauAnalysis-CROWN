from ..quantities import output as q
from ..quantities import nanoAODv15, nanoAODv12
from code_generation.helpers import defaults
from code_generation.producer import Producer, ProducerGroup, SwitchProducer

####################
# Set of producers used for contruction of met related quantities
####################

with defaults(scopes=["global"]):
    with defaults(call='''lorentzvector::BuildMET({df}, {output}, {input})'''):
        BuildMetVector = Producer(input=[nanoAODv15.PuppiMET_pt, nanoAODv15.PuppiMET_phi], output=[q.puppimet_p4])
        BuildRawMetVector = Producer(input=[nanoAODv15.RawPuppiMET_pt, nanoAODv15.RawPuppiMET_phi], output=[q.rawmet_p4])
        with defaults(output=[q.pfmet_p4]):
            BuildPFMetVector = Producer(input=[nanoAODv15.PFMET_pt, nanoAODv15.PFMET_phi])
            BuildPFMetVector_v12 = Producer(input=[nanoAODv12.MET_pt, nanoAODv12.MET_phi])

    with defaults(call='''event::quantity::Rename<float>({df}, {output}, {input})'''):
        with defaults(output=[q.metcov00]):
            MetCov00 = Producer(input=[nanoAODv15.PuppiMET_covXX])
            MetCov00_v12 = Producer(input=[nanoAODv12.MET_covXX])
        with defaults(output=[q.metcov01]):
            MetCov01 = Producer(input=[nanoAODv15.PuppiMET_covXY])
            MetCov01_v12 = Producer(input=[nanoAODv12.MET_covXY])
        with defaults(output=[q.metcov10]):
            MetCov10 = Producer(input=[nanoAODv15.PuppiMET_covXY])
            MetCov10_v12 = Producer(input=[nanoAODv12.MET_covXY])
        with defaults(output=[q.metcov11]):
            MetCov11 = Producer(input=[nanoAODv15.PuppiMET_covYY])
            MetCov11_v12 = Producer(input=[nanoAODv12.MET_covYY])

        MetSumEt = Producer(input=[nanoAODv15.PuppiMET_sumEt], output=[q.metSumEt])

    with defaults(call='''lorentzvector::GetPt({df}, {output}, {input})'''):
        MetPt_uncorrected = Producer(input=[q.rawmet_p4], output=[q.puppimet_uncorrected])
        PFMetPt_uncorrected = Producer(input=[q.pfmet_p4], output=[q.pfmet_uncorrected])

    with defaults(call='''lorentzvector::GetPhi({df}, {output}, {input})'''):
        MetPhi_uncorrected = Producer(input=[q.rawmet_p4], output=[q.puppimetphi_uncorrected])
        PFMetPhi_uncorrected = Producer(input=[q.pfmet_p4], output=[q.pfmetphi_uncorrected])

    MetBasics = ProducerGroup(
        call=None,
        input=None,
        output=None,
        subproducers=[
            BuildMetVector,
            BuildRawMetVector,
            # BuildPFMetVector,
            MetPt_uncorrected,
            MetPhi_uncorrected,
            # PFMetPt_uncorrected,
            # PFMetPhi_uncorrected,
            MetCov00,
            MetCov01,
            MetCov10,
            MetCov11,
            MetSumEt,
        ],
    )

    MetBasics_v12 = ProducerGroup(
        call=None,
        input=None,
        output=None,
        subproducers=[
            BuildMetVector,
            BuildRawMetVector,
            # BuildPFMetVector_v12,
            MetPt_uncorrected,
            MetPhi_uncorrected,
            # PFMetPt_uncorrected,
            # PFMetPhi_uncorrected,
            MetCov00_v12,
            MetCov01_v12,
            MetCov10_v12,
            MetCov11_v12,
            MetSumEt,
        ],
    )

with defaults(scopes=["et", "mt", "tt", "em", "mm", "ee"]):
    # PuppiMET with jet propagated
    # for run 3 v15

    METTypeI = Producer(
        call='''met::Type1Correction({df}, {output}, {input})''',
        input=[
            q.rawmet_p4,
            q.jet_pt_L1_T1MET_corrected,
            q.jet_pt_T1MET_corrected,
            nanoAODv15.Jet_phi,
            nanoAODv15.Jet_muonSubtrDeltaPhi,
            nanoAODv15.Jet_chEmEF,
            nanoAODv15.Jet_neEmEF,
            nanoAODv15.CorrT1METJet_phi,
            nanoAODv15.CorrT1METJet_muonSubtrDeltaPhi,
            nanoAODv15.CorrT1METJet_EmEF,
        ],
        output = [q.puppimet_p4_jetcorrected],
    )

    # for run 3 v12
    METTypeI_v12 = Producer(
        call='''met::Type1Correction({df}, {output}, {input})''',
        input=[
            q.rawmet_p4,
            q.jet_pt_L1_T1MET_corrected,
            q.jet_pt_T1MET_corrected,
            nanoAODv15.Jet_phi,
            nanoAODv15.Jet_chEmEF,
            nanoAODv15.Jet_neEmEF,
            nanoAODv15.CorrT1METJet_phi,
        ],
        output = [q.puppimet_p4_jetcorrected],
    )

    # for run 2 
    with defaults(call='''physicsobject::PropagateToMET({df}, {output}, {input}, "{propagateJets}", {min_jetpt_met_propagation})'''):
        PartialJetsToMetInput = [
            q.jet_pt_corrected,
            nanoAODv15.Jet_eta,
            nanoAODv15.Jet_phi,
            q.jet_mass_corrected,
            nanoAODv15.Jet_pt,
            nanoAODv15.Jet_eta,
            nanoAODv15.Jet_phi,
            nanoAODv15.Jet_mass,
        ]
        PropagateJetsToMet = Producer(
            input=[q.puppimet_p4] + PartialJetsToMetInput,
            output=[q.puppimet_p4_jetcorrected],
        )
        PropagateJetsToPFMet = Producer(
            input=[q.pfmet_p4] + PartialJetsToMetInput,
            output=[q.pfmet_p4_jetcorrected],
        )

    # apply to both
    with defaults(call='''lorentzvector::PropagateToMET({df}, {output}, {input}, "{propagateLeptons}")'''):
        PropagateLeptonsToMet = Producer(
            input=[q.puppimet_p4_jetcorrected, q.p4_1_uncorrected, q.p4_2_uncorrected, q.p4_1, q.p4_2],
            output=[q.puppimet_p4_leptoncorrected],
        )
        PropagateLeptonsToPFMet = Producer(
            input=[q.pfmet_p4_jetcorrected, q.p4_1_uncorrected, q.p4_2_uncorrected, q.p4_1, q.p4_2],
            output=[q.pfmet_p4_leptoncorrected],
        )

    with defaults(call='''met::RecoilCorrection({df}, correctionManager, {output}, {input}, "{recoil_corrections_file}", "{recoil_method}", "{DY_order}", "{recoil_variation}", {applyRecoilCorrections})'''):
        ApplyRecoilCorrections = Producer(
            input=[q.puppimet_p4_leptoncorrected, q.genboson_p4, q.visgenboson_p4, q.njets_recoil],
            output=[q.puppimet_p4_recoilcorrected],
        )
        ApplyRecoilCorrectionsPFMet = Producer(
            input=[q.pfmet_p4_leptoncorrected, q.genboson_p4, q.visgenboson_p4, q.njets_recoil],
            output=[q.pfmet_p4_recoilcorrected],
        )

    with defaults(call='''met::RecoilCorrection({df}, {output}, {input}, "{recoil_corrections_file}", "{recoil_systematics_file}", {applyRecoilCorrections}, {apply_recoil_resolution_systematic}, {apply_recoil_response_systematic}, "{recoil_systematic_shift_up}", "{recoil_systematic_shift_down}", {is_wjets})'''):
        ApplyRecoilCorrections_Run2 = Producer(
            input=[q.puppimet_p4_leptoncorrected, q.genboson_p4, q.visgenboson_p4, q.jet_pt_corrected],
            output=[q.puppimet_p4_recoilcorrected],
        )
        ApplyRecoilCorrectionsPFMet_Run2 = Producer(
            input=[q.pfmet_p4_leptoncorrected, q.genboson_p4, q.visgenboson_p4, q.jet_pt_corrected],
            output=[q.pfmet_p4_recoilcorrected],
        )

    ApplyUnclusteredMetShift = Producer(
        call='''met::PropagateUnclusteredEnergyToMET({df}, {output}, {input})''',
        input=[
            q.puppimet_p4_recoilcorrected,
            q.PuppiMET_pt_nanoAOD_ref,
            q.PuppiMET_phi_nanoAOD_ref,
            nanoAODv15.PuppiMET_pt,
            nanoAODv15.PuppiMET_phi,
        ],
        output=[q.puppimet_p4_unclustered_corrected],
    )

    with defaults(call='''lorentzvector::GetPt({df}, {output}, {input})'''):
        MetPt = Producer(input=[q.puppimet_p4_recoilcorrected], output=[q.puppimet])
        MetPt_norec = Producer(input=[q.puppimet_p4_leptoncorrected], output=[q.puppimet_norec])
        MetPt_Run3 = Producer(input=[q.puppimet_p4_unclustered_corrected], output=[q.puppimet])
        PFMetPt = Producer(input=[q.pfmet_p4_recoilcorrected], output=[q.pfmet])

    with defaults(call='''lorentzvector::GetPhi({df}, {output}, {input})'''):
        MetPhi = Producer(input=[q.puppimet_p4_recoilcorrected], output=[q.puppimetphi])
        MetPhi_Run3 = Producer(input=[q.puppimet_p4_unclustered_corrected], output=[q.puppimetphi])
        MetPhi_norec = Producer(input=[q.puppimet_p4_leptoncorrected], output=[q.puppimetphi_norec])
        PFMetPhi = Producer(input=[q.pfmet_p4_recoilcorrected], output=[q.pfmetphi])

    with defaults(call=None, input=None, output=None):
        MetCorrections = ProducerGroup(
            subproducers=[
                METTypeI,
                PropagateLeptonsToMet,
                ApplyRecoilCorrections,
                ApplyUnclusteredMetShift,
                MetPt_Run3,
                MetPhi_Run3,
                MetPt_norec,
                MetPhi_norec,
            ],
        )
        MetCorrections_v12 = ProducerGroup(
            subproducers=[
                METTypeI_v12,
                PropagateLeptonsToMet,
                ApplyRecoilCorrections,
                ApplyUnclusteredMetShift,
                MetPt_Run3,
                MetPhi_Run3,
                MetPt_norec,
                MetPhi_norec,
            ],
        )
        PFMetCorrections = ProducerGroup(
            subproducers=[
                PropagateJetsToPFMet,
                PropagateLeptonsToPFMet,
                ApplyRecoilCorrectionsPFMet,
                PFMetPt,
                PFMetPhi,
            ],
        )

        MetCorrections_Run2 = ProducerGroup(
            subproducers=[
                PropagateJetsToMet,
                PropagateLeptonsToMet,
                ApplyRecoilCorrections_Run2,
                MetPt,
                MetPhi,
            ],
        )
        PFMetCorrections_Run2 = ProducerGroup(
            subproducers=[
                PropagateJetsToPFMet,
                PropagateLeptonsToPFMet,
                ApplyRecoilCorrectionsPFMet_Run2,
                PFMetPt,
                PFMetPhi,
            ],
        )

    class MetCorrectionsSwitch(SwitchProducer):
        run2 = MetCorrections_Run2
        class run3:
            v12 = MetCorrections_v12
            v14 = MetCorrections_v12
            v15 = MetCorrections

    class PFMetCorrectionsSwitch(SwitchProducer):
        run2 = PFMetCorrections_Run2
        run3 = PFMetCorrections

class MetBasicsSwitch(SwitchProducer):
    run2 = MetBasics_v12
    class run3:
        v12 = MetBasics_v12
        v14 = MetBasics  # PFMET and PuppiMET covariance as in v15
        v15 = MetBasics
