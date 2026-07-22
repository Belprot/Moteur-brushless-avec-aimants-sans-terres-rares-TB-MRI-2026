#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

meshDomain()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

startMacroTransaction()
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=0.0)
Scenario['TENSION_INDUITE_MOUVEMENT'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                  value=0.0)
endMacroTransaction()

Scenario['TENSION_INDUITE_MOUVEMENT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

saveProject()

closeProject()

exit()
