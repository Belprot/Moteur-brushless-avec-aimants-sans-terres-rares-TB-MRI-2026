#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_ref_ferrites\mot_ref_ferrites_thickmag_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_13.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Sun Jul 05 23:08:45 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_v1.FLU')

selectCurrentStep(activeScenario=Scenario['825RPM_0A_OMEGABASE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-4.0',
                                  'SPEED=825.0',
                                  'TIME=0.0'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

saveProject()

saveProject()

saveProject()

#! Mon Jul 06 11:07:21 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_v1.FLU')

saveProjectAs('mot_ref_ferrites_thickmag_9mm_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['ROTOR_DIA'].expression='49'


ParameterGeom['MAGNET_THICK'].expression='9'


ParameterGeom['ROTOR_DIA'].expression='53'


saveProject()

meshDomain()

saveProject()

startMacroTransaction()
Scenario['825RPM_0A_OMEGABASE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.02,
                                                                                         stepNumber=51)])
Scenario['825RPM_0A_OMEGABASE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=0.0)
Scenario['825RPM_0A_OMEGABASE'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                          value=600.0)
endMacroTransaction()

startMacroTransaction()
Scenario['825RPM_0A_OMEGABASE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=0.0)
endMacroTransaction()

saveProject()

startMacroTransaction()
Scenario['825RPM_0A_OMEGABASE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=0.0)
Scenario['825RPM_0A_OMEGABASE'].name='600RPM_0A_OMEGABASE : Tension inuite de mouv.'
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_0A_OMEGABASE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=0.0)
endMacroTransaction()

Scenario['600RPM_0A_OMEGABASE'].solve(projectName='mot_ref_ferrites_thickmag_9mm_v1.FLU')

saveProject()

displayIsovalues()

lastInstance = GroupRegionFace(name='MAG',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

saveProject()

startMacroTransaction()
Scenario['825RPM_28_25A_OMEGABASE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                               intervals=[IntervalStepNumber(minValue=0.0,
                                                                                             maxValue=0.014527845,
                                                                                             stepNumber=51)])
Scenario['825RPM_28_25A_OMEGABASE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                value=5.65)
Scenario['825RPM_28_25A_OMEGABASE'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                              value=826.0)
Scenario['825RPM_28_25A_OMEGABASE'].name='826RPM_5_65A_OMEGABASE'
endMacroTransaction()

saveProject()

Scenario['826RPM_5_65A_OMEGABASE'].solve(projectName='mot_ref_ferrites_thickmag_9mm_v1.FLU')

saveProject()

Scenario['DEFLUX_2000RPM_28_25A'].solve(projectName='mot_ref_ferrites_thickmag_9mm_v1.FLU')

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=2.4E-4'])

displayArrows()

displayArrows()

saveProject()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites_thickmag\induction_aimants_9mm_deflux_2000rpm_28_25A.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['826RPM_5_65A_OMEGABASE'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-4.0',
                                  'SPEED=826.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites_thickmag\induction_aimants_9mm_826rpm_5_65A.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['600RPM_0A_OMEGABASE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-4.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites_thickmag\induction_aimants_9mm_600rpm_0A.png',width=1000,height=1000)
saveProject()

#! Mon Jul 06 13:55:08 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

selectCurrentStep(activeScenario=Scenario['826RPM_5_65A_OMEGABASE'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-4.0',
                                  'SPEED=826.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['600RPM_0A_OMEGABASE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-4.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

saveProject()

selectCurrentStep(activeScenario=Scenario['826RPM_5_65A_OMEGABASE'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-4.0',
                                  'SPEED=826.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

displayArrows()

displayIsolines()

displayArrows()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

displayArrows()

displayArrows()

displayIsovalues()

displayArrows()

displayIsovalues()

displayArrows()

displayIsovalues()

displayArrows()

displayIsovalues()

displayIsovalues()

displayArrows()

displayIsolines()

lastInstance = IsolineSpatialGroup(name='ISOLIN_1',
                    formula='An',
                    forceVisibility='yes',
                    smoothValues='yes',
                    group=[Groupspatial['MAG']])

displayIsolines()

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_1',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='B')

lastInstance = ArrowSpatialGroup(name='ARROWS_2',
                  forceVisibility='yes',
                  group=[Groupspatial['1_DOMAIN']],
                  formula='B')

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['826RPM_5_65A_OMEGABASE'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-4.0',
                                  'SPEED=826.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['826RPM_5_65A_OMEGABASE'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-4.0',
                                  'SPEED=826.0',
                                  'TIME=0.0020338983'])

saveProject()

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

displayIsovalues()

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.00156'])

displayIsovalues()

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.00588'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=1.2E-4'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

saveProject()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites_thickmag\demag_induction_inverse.png',width=1000,height=350)
printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites_thickmag\demag_induction_inverse.png',width=1500,height=450)
lastInstance = ArrowSpatialGroup(name='ARROWS_3',
                  forceVisibility='yes',
                  group=[Groupspatial['1_DOMAIN']],
                  formula='B*X')

displayArrows()

displayArrows()

displayArrows()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_3',
                     formula='B*X',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_4',
                  forceVisibility='yes',
                  group=[Groupspatial['1_DOMAIN']],
                  formula='B')

saveProject()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='B*Y',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_5',
                     formula='B*Y',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_6',
                     formula='B*X',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_7',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_8',
                     formula='Comp(2,B)',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_9',
                     formula='Comp(2,B)',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_5',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='Comp(2,B)')

lastInstance = ArrowSpatialGroup(name='ARROWS_6',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='Comp(1,B)')

lastInstance = ArrowSpatialGroup(name='ARROWS_7',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='Comp(2,B)')

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_8',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='Comp(3,B)')

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_9',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='B')

ArrowSpatialGroup['1_ARROWS_DOMAIN','2_ARROWS_NO_VACUUM','3_ARROWS_VACUUM','4_ARROWS_NO_INFINITE','ARROWS_1','ARROWS_2','ARROWS_3','ARROWS_4','ARROWS_5','ARROWS_6','ARROWS_7','ARROWS_8'].delete()
IsovalueSpatialGroup['1_ISOVAL_DOMAIN','2_ISOVAL_NO_VACUUM','3_ISOVAL_VACUUM','4_ISOVAL_NO_INFINITE','ISOVAL_1','ISOVAL_2','ISOVAL_3','ISOVAL_4','ISOVAL_5','ISOVAL_6','ISOVAL_7','ISOVAL_8'].delete()
lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='Comp(2,B)',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

displayIsolines()

displayIsolines()

displayBrMagnetIsovaluesOnMagnet()

displayBrMagnetArrowsOnMagnet()

displayArrowsOnMagnet()

deleteGraphics()

displayArrows()

displayArrows()

displayArrows()

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_1',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='Comp(3,B)')

displayArrows()

displayIsovalues()

lastInstance = ArrowSpatialGroup(name='ARROWS_2',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='B')

