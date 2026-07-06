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

#! Sun Jul 05 15:25:22 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

saveProjectAs('mot_ref_ferrites_thickmag_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['ROTOR_DIA'].expression='39'


ParameterGeom['MAGNET_THICK'].expression='10'


ParameterGeom['ROTOR_DIA'].expression='45'


ParameterGeom['ROTOR_DIA'].expression='47'


ParameterGeom['ROTOR_DIA'].expression='50'


result = PointPropagated[306].computePointDistance(point=[Point[53]])

Line[ALL].setVisible()

ParameterGeom['ROTOR_DIA'].expression='51'


saveProject()

FaceAutomatic[92,93,65,66,67,12,57,56,11,6,83,55,10,54,9,53,5,64,82,2,19,63,18,72,71,69,14,59,15,60,70,16,61,17,62,13,58,68,94].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites_thickmag\vue_moteur.png',width=1000,height=1000)
saveProject()

startMacroTransaction()
Scenario['853RPM_28_25A_OMEGABASE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                               intervals=[IntervalStepNumber(minValue=0.0,
                                                                                             maxValue=0.0145454,
                                                                                             stepNumber=51)])
Scenario['853RPM_28_25A_OMEGABASE'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                              value=825.0)
endMacroTransaction()

startMacroTransaction()
Scenario['853RPM_28_25A_OMEGABASE'].name='825RPM_28_25A_OMEGABASE'
endMacroTransaction()

meshDomain()

Scenario['825RPM_28_25A_OMEGABASE'].solve(projectName='mot_ref_ferrites_thickmag_v1.FLU')

displayIsovalues()

saveProject()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_5']])

lastInstance = IsovalueSpatialGroup(name='fdgds',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

displayIsovalues()

displayIsolines()

displayIsovalues()

displayArrows()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

displayArrows()

selectCurrentStep(activeScenario=Scenario['825RPM_28_25A_OMEGABASE'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-4.0',
                                  'SPEED=825.0',
                                  'TIME=0.001745448'])

selectCurrentStep(activeScenario=Scenario['825RPM_28_25A_OMEGABASE'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-4.0',
                                  'SPEED=825.0',
                                  'TIME=8.72724E-4'])

displayArrows()

displayArrows()

displayIsolines()

displayIsovalues()

displayArrows()

displayIsolines()

displayArrows()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['825RPM_28_25A_OMEGABASE'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-4.0',
                                  'SPEED=825.0',
                                  'TIME=0.00436362'])

selectCurrentStep(activeScenario=Scenario['825RPM_28_25A_OMEGABASE'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-4.0',
                                  'SPEED=825.0',
                                  'TIME=0.004654528'])

selectCurrentStep(activeScenario=Scenario['825RPM_28_25A_OMEGABASE'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-4.0',
                                  'SPEED=825.0',
                                  'TIME=0.003199988'])

displayIsolines()

displayIsolines()

displayArrows()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

displayIsovalues()

displayIsovalues()

displayIsolines()

displayArrows()

displayIsovalues()

saveProject()

result = Scenario['825RPM_28_25A_OMEGABASE'].clone(name='825RPM_0A_OMEGABASE')

startMacroTransaction()
Scenario['825RPM_0A_OMEGABASE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=0.0)
endMacroTransaction()

Scenario['825RPM_0A_OMEGABASE'].solve(projectName='mot_ref_ferrites_thickmag_v1.FLU')

displayIsolines()

saveProject()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

result = Scenario['825RPM_0A_OMEGABASE'].clone(name='100RPM_0A')

startMacroTransaction()
Scenario['100RPM_0A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                               maxValue=0.12,
                                                                               stepNumber=51)])
Scenario['100RPM_0A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=0.0)
Scenario['100RPM_0A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                value=100.0)
endMacroTransaction()

startMacroTransaction()
Scenario['100RPM_0A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=0.0)
endMacroTransaction()

Scenario['100RPM_0A'].solve(projectName='mot_ref_ferrites_thickmag_v1.FLU')

