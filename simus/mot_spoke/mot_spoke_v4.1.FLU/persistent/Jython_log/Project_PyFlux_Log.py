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

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v4.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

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

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayArrows()

displayIsolines()

displayIsolines()

displayIsovalues()

displayArrows()

displayIsovalues()

displayIsovalues()

displayIsolines()

saveProjectAs('mot_spoke_v4.1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

Point[365].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+2',
                '-BETA_DEG/2',
                '0']


Point[366].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+2',
                'BETA_DEG/2',
                '0']


ParameterGeom['MAG_THIC_B'].expression='3.5'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v4.1.FLU')

displayIsovalues()

displayIsovalues()

displayArrows()

displayIsovalues()

displayArrows()

DeleteAllResults(deletePostprocessingResults='yes')

Point[366].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))-1.5',
                'BETA_DEG/2',
                '0']


PointCoordinates[365].delete()
Point[365].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))-1.5',
                '-BETA_DEG/2',
                '0']


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v4.1.FLU')

displayIsovalues()

displayArrows()

displayIsovalues()

displayIsovalues()

displayArrows()

saveProject()

