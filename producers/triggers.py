from ..quantities import output as q
from ..quantities import nanoAODv15 as nanoAOD
from code_generation.helpers import defaults
from code_generation.producer import ExtendedVectorProducer as EVP

TrigObj_collection = [
    nanoAOD.TrigObj_pt,
    nanoAOD.TrigObj_eta,
    nanoAOD.TrigObj_phi,
    nanoAOD.TrigObj_id,
    nanoAOD.TrigObj_filterBits,
]

####################
# Set of producers used for trigger flags
####################
with defaults(output="flagname"):
    with defaults(
        call='''trigger::experimental::ObjectFlag(
            {df},
            {output},
            {input_vec},
            "{hlt_path}",
            {vec_open}{ptcut}{vec_close},
            {vec_open}{etacut}{vec_close},
            {vec_open}{trigger_particle_id}{vec_close},
            {vec_open}{vec_open}{filterbit}{vec_close}{vec_close},
            {max_deltaR_triggermatch})''',
    ):
        with defaults(input=[q.p4_1] + TrigObj_collection):
            MTGenerateSingleMuonTriggerFlags = EVP(scopes=["mt"], vec_config="singlemuon_trigger")
            MuMuGenerateSingleMuonTriggerFlags = EVP(scopes=["mm"], vec_config="singlemuon_trigger")
            # ---
            ETGenerateSingleElectronTriggerFlags = EVP(scopes=["et"], vec_config="singleelectron_trigger")
            EMGenerateSingleElectronTriggerFlags = EVP(scopes=["em"], vec_config="singleelectron_trigger")
            ElElGenerateSingleElectronTriggerFlags = EVP(scopes=["ee"], vec_config="singleelectron_trigger")
        with defaults(input=[q.p4_2] + TrigObj_collection):
            EMGenerateSingleMuonTriggerFlags = EVP(scopes=["em"], vec_config="singlemuon_trigger")
    with defaults(
        call='''trigger::experimental::ObjectFlag(
            {df},
            {output},
            {input_vec},
            "{hlt_path}",
            {vec_open}{p1_ptcut}, {p2_ptcut}{vec_close},
            {vec_open}{p1_etacut}, {p2_etacut}{vec_close},
            {vec_open}{p1_trigger_particle_id}, {p2_trigger_particle_id}{vec_close},
            {vec_open}{vec_open}{p1_filterbit}{vec_close}, {vec_open}{p2_filterbit}{vec_close}{vec_close},
            {max_deltaR_triggermatch})''',
    ):
        with defaults(input=[q.p4_1, q.p4_2] + TrigObj_collection):
            EMGenerateCrossTriggerFlags = EVP(scopes=["em"], vec_config="elmu_cross_trigger")
            ETGenerateCrossTriggerFlags = EVP(scopes=["et"], vec_config="eltau_cross_trigger")
            MTGenerateCrossTriggerFlags = EVP(scopes=["mt"], vec_config="mutau_cross_trigger")
            MuMuGenerateDoubleMuonTriggerFlags = EVP(scopes=["mm"], vec_config="doublemuon_trigger")
            ElElGenerateDoubleMuonTriggerFlags = EVP(scopes=["ee"], vec_config="doubleelectron_trigger")
    with defaults(
        call='''trigger::experimental::ObjectFlag(
            {df},
            {output},
            {input_vec},
            "{hlt_path}",
            {vec_open}{p1_ptcut}, {p2_ptcut}{vec_close},
            {vec_open}{p1_etacut}, {p2_etacut}{vec_close},
            {vec_open}{p1_trigger_particle_id}, {p2_trigger_particle_id}{vec_close},
            {vec_open}{vec_open}{p1_filterbit}{vec_close}, {vec_open}{p2_filterbit}{vec_close}{vec_close},
            {max_deltaR_triggermatch},
            {vec_open}{p1_l1ptcut}, {p2_l1ptcut}{vec_close})''',
    ):
        with defaults(input=[q.p4_1, q.p4_2] + TrigObj_collection + [nanoAOD.TrigObj_l1pt]):
            TTGenerateDoubleTauTriggerFlags = EVP(scopes=["tt"], vec_config="doubletau_trigger")
    with defaults(
        call='''trigger::experimental::ObjectFlag(
            {df},
            {output},
            {input_vec},
            "{hlt_path}",
            {vec_open}{p1_ptcut}, {p2_ptcut}, {p3_ptcut}{vec_close},
            {vec_open}{p1_etacut}, {p2_etacut}, {p3_etacut}{vec_close},
            {vec_open}{p1_trigger_particle_id}, {p2_trigger_particle_id}, {p3_trigger_particle_id}{vec_close},
            {vec_open}{vec_open}{p1_filterbit}{vec_close}, {vec_open}{p2_filterbit}{vec_close}, {vec_open}{p3_filterbit}{vec_close}{vec_close},
            {max_deltaR_triggermatch})''',
    ):
        with defaults(input=[q.p4_1, q.p4_2, q.jet_p4_1] + TrigObj_collection):
            # DiTau+Jet trigger: two tau legs plus the jet leg, all matched to
            # trigger objects belonging to the same HLT filter
            TTGenerateDoubleTauJetTriggerFlags = EVP(scopes=["tt"], vec_config="doubletau_jet_trigger")
    with defaults(
        call='''trigger::experimental::ObjectFlag(
            {df},
            {output},
            {input_vec},
            "",
            {vec_open}{p1_ptcut}, {p2_ptcut}{vec_close},
            {vec_open}{p1_etacut}, {p2_etacut}{vec_close},
            {vec_open}{p1_trigger_particle_id}, {p2_trigger_particle_id}{vec_close},
            {vec_open}{vec_open}{p1_filterbit}{vec_close}, {vec_open}{p2_filterbit}{vec_close}{vec_close},
            {max_deltaR_triggermatch})''',
    ):
        with defaults(input=[q.p4_1, q.p4_2] + TrigObj_collection):
            MTGenerateCrossTriggerFlagsEmbedding = EVP(scopes=["mt"], vec_config="mutau_cross_trigger_embedding")
            TTGenerateDoubleTauTriggerFlagsEmbedding = EVP(scopes=["tt"], vec_config="doubletau_trigger_embedding")
