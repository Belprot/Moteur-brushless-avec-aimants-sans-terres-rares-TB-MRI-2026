#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_ref\..\mot_ref_ferrites\mot_ref_ferrites_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_12.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('../mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['PERIODE_ET_DEMI'].delete()
Scenario['ONDULATION_COUPLE_IREF_32_5DEG'].delete()
Scenario['ONDULATION_COUPLE','COURANT_MAX'].delete()
startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=2000.0))
endMacroTransaction()

saveProject()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='../mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='0.44',
                                                                mur='1.354')

Material['N35H_MAGNET'].name='FB6N_MAGNET'

endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='../mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-20.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Scenario(name='DEFLUX_2000RPM_28_25A')

startMacroTransaction()

Scenario['DEFLUX_2000RPM_28_25A'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                             intervals=[IntervalStepNumber(minValue=0.0,
                                                                                           maxValue=0.006,
                                                                                           stepNumber=51)]))

Scenario['DEFLUX_2000RPM_28_25A'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                           value=28.25))

Scenario['DEFLUX_2000RPM_28_25A'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                           value=-19.5))

Scenario['DEFLUX_2000RPM_28_25A'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                           value=2000.0))

endMacroTransaction()

Scenario['DEFLUX_2000RPM_28_25A'].printConfiguration(mode=-1)

Scenario['DEFLUX_2000RPM_28_25A'].solve(projectName='../mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

saveProject()

displayIsovalues()

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

saveProject()

saveProject()

#! Sat Jul 04 17:19:01 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

Scenario(name='853RPM_28_25A_OMEGABASE')

startMacroTransaction()

Scenario['853RPM_28_25A_OMEGABASE'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                               intervals=[IntervalStepNumber(minValue=0.0,
                                                                                             maxValue=0.014068,
                                                                                             stepNumber=51)]))

Scenario['853RPM_28_25A_OMEGABASE'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                             value=28.25))

Scenario['853RPM_28_25A_OMEGABASE'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                             value=-4.0))

Scenario['853RPM_28_25A_OMEGABASE'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                             value=853.0))

endMacroTransaction()

Scenario['853RPM_28_25A_OMEGABASE'].printConfiguration(mode=-1)

Scenario['853RPM_28_25A_OMEGABASE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites\induction_aimants_28_25A_853RPM.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites\induction_aimants_28_25A_2000RPM_deflux.png',width=1000,height=1000)
saveProject()

#! Sat Jul 04 19:23:38 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

selectCurrentStep(activeScenario=Scenario['853RPM_28_25A_OMEGABASE'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-4.0',
                                  'SPEED=853.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

saveProject()

#! Mon Jul 06 13:55:48 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

result = Scenario['853RPM_28_25A_OMEGABASE'].clone(name='600RPM_0A')

startMacroTransaction()
Scenario['600RPM_0A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                               maxValue=0.02,
                                                                               stepNumber=51)])
Scenario['600RPM_0A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=0.0)
Scenario['600RPM_0A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                  value=0.0)
Scenario['600RPM_0A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                value=600.0)
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_0A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=0.0)
Scenario['600RPM_0A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                  value=0.0)
endMacroTransaction()

saveProject()

Scenario['600RPM_0A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

saveProject()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites\induction_aimants_0A_600RPM.png',width=1000,height=1000)
result = Scenario['853RPM_28_25A_OMEGABASE'].clone(name='853RPM_5_65_OMEGABASE')

startMacroTransaction()
Scenario['853RPM_5_65_OMEGABASE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                              value=5.65)
endMacroTransaction()

Scenario['853RPM_5_65_OMEGABASE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

saveProject()

selectCurrentStep(activeScenario=Scenario['600RPM_0A'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['853RPM_5_65_OMEGABASE'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-4.0',
                                  'SPEED=853.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['853RPM_5_65_OMEGABASE'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-4.0',
                                  'SPEED=853.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites\induction_aimants_5_65A_853RPM.png',width=1000,height=1000)
saveProject()

