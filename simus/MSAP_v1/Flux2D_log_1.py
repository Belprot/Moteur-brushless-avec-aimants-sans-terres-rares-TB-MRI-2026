#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Material['COPPER'].volumicMass='8960'


Material['N35H_MAGNET'].volumicMass='7600'


Material['ST52_ROTOR_IRON'].volumicMass='7850'


saveProject()

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

saveProject()

saveProject()

saveProject()

saveProject()

closeProject()

exit()
