#! Flux2D 25.0
#! Fri Jul 03 08:59:32 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

deleteMesh()

ParameterGeom['MAG_THIC_A'].expression='5'


ParameterGeom['MAG_THIC_A'].expression='5.5'


ParameterGeom['MAG_THIC_B'].expression='5.5'


ParameterGeom['MAG_LEN'].expression='24'


ParameterGeom['MAG_LEN'].expression='24.5'


ParameterGeom['ROT_TIP_DEP'].expression='1.5'


ParameterGeom['ROT_TIP_GAP'].expression='3'


meshDomain()

deleteMesh()

Face[65].meshGenerator=MeshGenerator['MAPPED']


Face[65].meshGenerator=None


FaceAutomatic[78,77,76,75,65,83,82,81,80,79].assignMeshGenerator(meshGenerator=MeshGenerator['AUTOMATIC'])

meshFaces()

saveProject()

saveProject()

startMacroTransaction()
Scenario['600RPM_5_65A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                    intervals=[IntervalStepNumber(minValue=0.0,
                                                                                  maxValue=0.01,
                                                                                  stepNumber=11)])
Scenario['600RPM_5_65A'].name='600RPM_5_65A : 0.02s pour 600rpm periode complete'
endMacroTransaction()

Scenario['600RPM_5_65A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

displayIsovalues()

displayArrows()

displayIsovalues()

displayArrows()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayArrows()

displayArrows()

saveProject()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-36.0,
                                                                                           maxValue=36.0,
                                                                                           stepValue=3.0)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

Scenario['BALAYAGE_ANGLE_INIT'].deleteAllResults()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=5.65)
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

saveProject()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

saveProject()

saveProject()

#! Fri Jul 03 10:21:25 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=36.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

result = Scenario['BALAYAGE_ANGLE_INIT'].clone(name='BALAYAGE_ANGLE_INIT_PRECIS')

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                                value=600.0))
Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                                     intervals=[IntervalStepValue(minValue=-36.0,
                                                                                                  maxValue=-6.0,
                                                                                                  stepValue=1.0)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].deleteAllResults()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=1.0E-4,
                                                                                                stepNumber=2)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=-6.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

#! Fri Jul 03 11:30:30 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_LEN'].expression='20'


ParameterGeom['MAG_THIC_A'].expression='7.5'


ParameterGeom['MAG_THIC_A'].expression='9'


ParameterGeom['MAG_THIC_A'].expression='10'


ParameterGeom['MAG_THIC_B'].expression='10'


ParameterGeom['MAG_THIC_B'].expression='9'


ParameterGeom['MAG_THIC_A'].expression='9'


saveProject()

saveProject()

