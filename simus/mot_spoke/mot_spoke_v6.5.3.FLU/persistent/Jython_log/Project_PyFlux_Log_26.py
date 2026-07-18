#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.5.3.FLU\persistent\Jython_log\Project_PyFlux_Log_25.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Wed Jul 15 09:29:27 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                        value=-24.0))
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalListValues(minValue=0.0,
                                                                                           maxValue=5.65,
                                                                                           values=[0.0, 2.825, 5.65])])
endMacroTransaction()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].name='COUPLE_FCT_COURANT_1'
endMacroTransaction()

result = Scenario['COUPLE_FCT_COURANT_1'].clone(name='COUPLE_FCT_COURANT_2')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT_2'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                             value=-25.0)
endMacroTransaction()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT_2'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                               intervals=[IntervalListValues(minValue=8.475,
                                                                                             maxValue=11.3,
                                                                                             values=[8.475, 11.3])])
endMacroTransaction()

#! Wed Jul 15 10:06:04 CEST 2026 loadProject('C:/Users/meven.ricchier/Desktop/mot_spoke_v6.5.3.FLU')

Scenario['COUPLE_FCT_COURANT_1'].deleteAllResults()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                          value=600.0))
endMacroTransaction()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT_2'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                          value=600.0))
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT_1'].solve(projectName='C:/Users/meven.ricchier/Desktop/mot_spoke_v6.5.3.FLU')

saveProject()

Scenario['COUPLE_FCT_COURANT_2'].solve(projectName='C:/Users/meven.ricchier/Desktop/mot_spoke_v6.5.3.FLU')

saveProject()

#! Wed Jul 15 13:11:37 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=11.3),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-25.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve2d['EVOLUTIVECURVE2D_3'].visible=0

Curve2d['EVOLUTIVECURVE2D_2'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=8.475),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-25.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve2d['EVOLUTIVECURVE2D_4'].visible=0

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT_1'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-24.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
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

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['STATOR_IRON'],
                            RegionFace['ROTOR_IRON']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT_1'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-24.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=0.0'])

lastInstance = GroupRegionFace(name='GROUPSPATIAL_2',
                regionface=[RegionFace['STATOR_IRON'],
                            RegionFace['ROTOR_IRON'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1'],
                            Groupspatial['GROUPSPATIAL_2']])

lastInstance = GroupRegionFace(name='GROUPSPATIAL_3',
                regionface=[RegionFace['MAGNET_7']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_3',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1'],
                            Groupspatial['GROUPSPATIAL_2'],
                            Groupspatial['GROUPSPATIAL_3']])

saveProject()

#! Thu Jul 16 15:31:24 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

Scenario(name='INDUCTION_A_OMEGA_B_IREF')

startMacroTransaction()

Scenario['INDUCTION_A_OMEGA_B_IREF'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                                intervals=[IntervalStepNumber(minValue=0.0,
                                                                                              maxValue=1.0E-4,
                                                                                              stepNumber=10)]))

Scenario['INDUCTION_A_OMEGA_B_IREF'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                              value=5.65))

Scenario['INDUCTION_A_OMEGA_B_IREF'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                              value=-26.8))

Scenario['INDUCTION_A_OMEGA_B_IREF'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                              value=632.0))

endMacroTransaction()

Scenario['INDUCTION_A_OMEGA_B_IREF'].printConfiguration(mode=-1)

Scenario['INDUCTION_A_OMEGA_B_IREF'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProject()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=11.3))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                         value=-24.0))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=2000.0))
Scenario['TEST_DEFLUX_2000RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.001,
                                                                                         stepNumber=10)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                            value=-38.0)
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

lastInstance = GroupRegionFace(name='Groupspatial_4',
                regionface=[RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_MAGNET_1'],
                            Groupspatial['GROUPSPATIAL_4']])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\induc_aimants_0A_600rpm.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['INDUCTION_A_OMEGA_B_IREF'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-26.8',
                                  'SPEED=632.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\induc_aimants_5.65A_632rpm.png',width=1500,height=1500)
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-38.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\induc_aimants_11.3A_2000rpm.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT_2'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-25.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

saveProject()

