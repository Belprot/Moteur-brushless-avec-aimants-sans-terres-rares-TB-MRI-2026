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

#! Wed Jun 24 12:01:46 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_A.FLU')

Scenario['TEST_DEFLUX_1000RPM','TEST_DEFLUX_1500RPM','TEST_DEFLUX_2000RPM'].delete()
saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['ROTOR_DIA'].expression='63'


ParameterGeom['MAGNET_THICK'].expression='4'


saveProject()

saveProject()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-23.0,
                                                                                           maxValue=15.0,
                                                                                           stepValue=1.0)])
endMacroTransaction()

checkMesh()

meshFaces()

saveProject()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_A.FLU')

result = Scenario['BALAYAGE_ANGLE_INIT'].clone(name='BALAYAGE_ANGLE_INIT_v2')

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT_V2'].addPilot(pilot=MultiValues(parameter=VariationParameter['CURRENT'],
                                                              intervals=[IntervalStepValue(minValue=5.65,
                                                                                           maxValue=28.25,
                                                                                           stepValue=5.65)]))
endMacroTransaction()

saveProject()

Scenario['BALAYAGE_ANGLE_INIT_V2'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_A.FLU')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-23.0,
                                                                                 limitMax=15.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT_V2'],
                  parameterValue=['POS_INI=15.0',
                                  'CURRENT=22.6',
                                  'TIME=0.006'])

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT_V2'],
                  parameterValue=['POS_INI=15.0',
                                  'CURRENT=16.95',
                                  'TIME=0.006'])

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-23.0,
                                                                                 limitMax=15.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=16.95),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT_V2'],
                  parameterValue=['POS_INI=15.0',
                                  'CURRENT=5.65',
                                  'TIME=0.006'])

Curve3d['EVOLUTIVECURVE3D_2'].visible=0

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

EvolutiveCurve3D(name='EvolutiveCurve3D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-23.0,
                                                                                 limitMax=15.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve3d['EVOLUTIVECURVE3D_3'].visible=0

EvolutiveCurve3D(name='EvolutiveCurve3D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-23.0,
                                                                                 limitMax=15.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=11.3),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

EvolutiveCurve3D(name='EvolutiveCurve3D_5',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-23.0,
                                                                                 limitMax=15.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=16.95),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

EvolutiveCurve3D(name='EvolutiveCurve3D_6',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-23.0,
                                                                                 limitMax=15.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=22.6),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

Curve3d['EVOLUTIVECURVE3D_4'].visible=0

Curve3d['EVOLUTIVECURVE3D_5'].visible=0

Curve3d['EVOLUTIVECURVE3D_6'].visible=0

saveProject()

