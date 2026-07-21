#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\meven.ricchier\Desktop\mot_spoke_v6.8.FLU\persistent\Jython_log\Project_PyFlux_Log_26.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Wed Jul 15 11:38:25 CEST 2026 loadProject('C:/Users/meven.ricchier/Desktop/mot_spoke_v6.8.FLU')

Scenario(name='COUPLE_FCT_COURANT_1')

startMacroTransaction()

Scenario['COUPLE_FCT_COURANT_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                            intervals=[IntervalStepNumber(minValue=0.0,
                                                                                          maxValue=0.02,
                                                                                          stepNumber=101)]))

Scenario['COUPLE_FCT_COURANT_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['CURRENT'],
                                                            intervals=[IntervalStepValue(minValue=0.0,
                                                                                         maxValue=5.65,
                                                                                         stepValue=2.825)]))

Scenario['COUPLE_FCT_COURANT_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                          value=-24.0))

Scenario['COUPLE_FCT_COURANT_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                          value=600.0))

endMacroTransaction()

Scenario['COUPLE_FCT_COURANT_1'].printConfiguration(mode=-1)

Scenario['COUPLE_FCT_COURANT'].delete()
result = Scenario['COUPLE_FCT_COURANT_1'].clone(name='COUPLE_FCT_COURANT_2')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT_2'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                               intervals=[IntervalStepValue(minValue=8.475,
                                                                                            maxValue=11.3,
                                                                                            stepValue=2.825)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT_1'].solve(projectName='C:/Users/meven.ricchier/Desktop/mot_spoke_v6.8.FLU')

Scenario['COUPLE_FCT_COURANT_2'].solve(projectName='C:/Users/meven.ricchier/Desktop/mot_spoke_v6.8.FLU')

saveProject()

#! Wed Jul 15 13:58:54 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_5',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=8.475,
                                                                                 limitMax=11.3),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT_1'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-24.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

Curve3d['EVOLUTIVECURVE3D_5'].visible=0

EvolutiveCurve3D(name='EvolutiveCurve3D_6',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve3d['EVOLUTIVECURVE3D_6'].visible=0

FaceAutomatic[ALL].setVisible()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['STATOR_IRON'],
                            RegionFace['ROTOR_IRON']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=-3.0'])

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\induction_sans_courant_spoke_v6.8.png',width=2000,height=1600)
lastInstance = GroupRegionFace(name='GROUPSPATIAL_2',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2'],
                            RegionFace['STATOR_IRON'],
                            RegionFace['ROTOR_IRON']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1'],
                            Groupspatial['GROUPSPATIAL_2']])

saveProject()

saveProject()

lastInstance = GroupRegionFace(name='GROUPSPATIAL_3',
                regionface=[RegionFace['NON_MAG_MAT']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_3',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1'],
                            Groupspatial['GROUPSPATIAL_2'],
                            Groupspatial['GROUPSPATIAL_3']])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\induction_sans_courant_spoke_v6.8.png',width=2000,height=1600)
selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

Scenario['TENSION_INDUITE_MOUVEMENT'].deleteAllResults()

Scenario['TENSION_INDUITE_MOUVEMENT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

saveProject()

EvolutiveCurve2D(name='EvolutiveCurve2D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

Curve2d['EVOLUTIVECURVE2D_3'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

Curve2d['EVOLUTIVECURVE2D_4'].visible=0

saveProject()

