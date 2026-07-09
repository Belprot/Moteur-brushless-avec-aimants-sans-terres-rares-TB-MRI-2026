#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_MOT_DEFLUX_B.FLU\persistent\Jython_log\Project_PyFlux_Log_11.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_B.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=13.5


saveProject()

Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_B.FLU')

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_7']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX_2000RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.006,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesMin=0.0,
          isovaluesMax=0.5,
          isovaluesLimitActive=1,
          isolinesLimitActive=0,
          arrowDensity=0,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_1'].buildPictures()

displayIsolines()

displayIsovalues()

displayIsolines()

displayArrows()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=0.00144'])

VariationParameter['POS_INI'].referenceValue=-22.5


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_B.FLU')

displayIsovalues()

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=3.6E-4'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=-18.0


Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_B.FLU')

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_4']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=-19.0


Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_B.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=-21.0


Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_B.FLU')

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

displayArrows()

displayIsovalues()

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX_2000RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=2.4E-4,
          width=800,
          height=600,
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrows='4_ARROWS_NO_INFINITE',
          arrowDensity=10,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_1'].buildMovie()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=6.0E-4'])

displayIsovalues()

displayArrows()

displayIsovalues()

displayArrows()

displayArrows()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=0.0'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=1.2E-4'])

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_C.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=13.5


Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_C.FLU')

displayIsovalues()

displayIsovalues()

displayArrows()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=0.0'])

displayArrows()

displayIsovalues()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

saveProject()

#! Sun Jun 21 23:27:44 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_C.FLU')

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_A.FLU')

#! Thu Jul 02 16:04:30 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_A.FLU')

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=28.25))
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-20.0,
                                                                                           maxValue=0.0,
                                                                                           stepValue=1.0)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_A.FLU')

saveProject()

