#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v3.FLU\persistent\Jython_log\Project_PyFlux_Log_15.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Fri Jul 03 11:38:34 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v3.FLU')

displayIsovalues()

displayIsolines()

displayIsolines()

saveProjectAs('mot_spoke_v4.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_THIC_A'].expression='7'


ParameterGeom['MAG_THIC_A'].expression='10'


ParameterGeom['MAG_THIC_B'].expression='4'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v4.FLU')

VariationParameter['POS_INI'].referenceValue=-24.0


saveProject()

saveProject()

saveProject()

startMacroTransaction()

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['600RPM_5_65A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                     value=-24.0)
endMacroTransaction()

#! Fri Jul 03 12:04:49 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

